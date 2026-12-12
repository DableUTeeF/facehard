### FaceHard80 Ballistic Limit Equation

The Navy Ballistic Limit (NBL), referred to as `VLMT` in the original source code, is calculated using the following empirical formula for a non-shattered projectile.

#### 1. Navy Ballistic Limit (NBL)

The limit velocity $V_{L}$ (or `VLMT`) is derived from the penetration constant $C_{pen}$:

$$V_{L} = \left( \frac{T_{eff} \cdot M}{C_{pen} \cdot P_{NL} \cdot P_{mod}} \right)^{1.21}$$

Where:
- $T_{eff}$: Total effective thickness of the armor plate ($T \cdot Q$).
- $M$: Obliquity multiplier (interpolated from lookup tables based on angle $\theta$).
- $P_{NL}$: Effective projectile penetration limit factor (adjusted for cap head loss and quality bonuses).
- $P_{mod}$: Projectile quality modifier (calculated based on $T/D$ ratio and obliquity).
- $C_{pen}$: Penetration constant.

#### 2. Penetration Constant ($C_{pen}$)

$$C_{pen} = 1.9822 \times 10^{-6} \cdot D \cdot S_{c} \cdot \left( \frac{W}{D^3} \right)^{0.2}$$

Where:
- $D$: Projectile diameter (caliber).
- $S_{c}$: Scaling factor (based on $D$ and armor face hardness).
- $W$: Projectile striking weight.

#### 3. Effective Ballistic Limit (EBL)

The Effective Ballistic Limit ($V_{EBL}$) accounts for projectile damage resistance:

$$V_{EBL} = \left( \frac{T_{eff} \cdot M}{C_{pen} \cdot P_{NI} \cdot P_{dmg\_mod}} \right)^{1.21}$$

Where:
- $P_{NI}$: Damage resistance quality of the projectile (often same as $P_{NL}$).
- $P_{dmg\_mod}$: Damage quality modifier (calculated similarly to $P_{mod}$ but using $A_{ed}, B_{ed}, C_{ed}$ constants).

Note: $V_{EBL}$ is always $\ge V_{L}$. If calculated lower, it is set to $V_{L}$.

#### 4. Projectile Quality Modifiers

The modifiers $P_{mod}$ and $P_{dmg\_mod}$ are calculated as:

$$P_{mod} = 1 + C_{ld} \cdot \theta' - A_{ld} \cdot \left( \frac{T_{eff}}{D} \right) \cdot (\theta')^{B_{ld}}$$

Where:
- $\theta'$: The "Obliquity Prime", defined as $\max(0, \theta - NS_{dam\_agl})$ and capped at 60°.
- $A_{ld}, B_{ld}, C_{ld}$: Empirical constants for penetration.
- $A_{ed}, B_{ed}, C_{ed}$: Empirical constants for damage (used for $P_{dmg\_mod}$).

#### 5. Shatter Ballistic Limit (SBL)

If the projectile shatters upon impact, the limit velocity $V_{S}$ (`VLSHAT`) is calculated using the shatter obliquity multiplier $M_{shat}$:

$$V_{S} = \frac{1}{1 - VDF} \cdot \left( \frac{T_{eff} \cdot M_{shat} \cdot SHAT_{mult}}{C_{pen} \cdot P_{NL\_shat}} \right)^{1.21}$$

Where:
- $M_{shat}$: Obliquity multiplier for shattered projectiles.
- $VDF$: Velocity Decrease Factor (based on armor type and obliquity).
- $SHAT_{mult}$: Additional shatter multiplier for thin plates or specific armor types.
- $P_{NL\_shat}$: Shattered projectile penetration factor (usually 1.0).

---

### Exterior Ballistics (Jurens Code)

The exterior ballistics engine (based on W. Jurens' 1983/1984 research) calculates the striking conditions ($V_s$ and angle of fall) at a given range through numerical integration of the equations of motion.

#### 1. Equations of Motion

The projectile's state is updated over small time intervals $\Delta t$ using a 4th-order Runge-Kutta-like integration:

$$\Delta V_x = - R_h \cdot \Delta t$$
$$\Delta V_y = - (R_v + g) \cdot \Delta t$$

Where:
- $R_h, R_v$: Horizontal and vertical components of air retardation.
- $g$: Acceleration due to gravity (adjusted for altitude $y$): $g = 9.80445 - 3.0445 \times 10^{-6} \cdot y$.

#### 2. Air Retardation ($R$)

The retardation $R$ (deceleration) is calculated as:

$$R = \frac{K_D \cdot \rho_{ratio} \cdot V^2}{C_{scaled}}$$

Where:
- $K_D$: Drag coefficient (interpolated from tables like GAVRE, KD2, etc., based on Mach number, corresponding to specific **Projectile Types**).
- $\rho_{ratio}$: Air density ratio at altitude $y$ relative to standard sea level ($1.2225 \, \text{kg/m}^3$).
- $C_{scaled}$: Scaled Ballistic Coefficient, where $C_{scaled} = C \cdot \text{divisor}$.
    - $C = \frac{M}{i \cdot d^2}$ (M in kg, d in cm).
    - $\text{divisor}$: Historical scaling factor (typically $4000$) used to align numerical drag tables with physical observations.
    - $M$: Projectile mass (kg)
    - $d$: Projectile caliber (cm)
    - $i$: **Form Factor**, a dimensionless scalar representing the aerodynamic efficiency of the projectile relative to the reference drag table ($i = C_{d\_actual} / C_{d\_ref}$).
        - $i \approx 1.0$: Matches the reference projectile assigned to the weapon in the research report (e.g., Projectile Type 2 for the Yamato).
        - **Historical Baseline**: Historically, $i=1$ was defined relative to **Projectile Type 1** (a 2-CRH tangent-ogive shape). However, in modern research (like Jurens 2022), $i$ is relative to the *best-fit* reference **Projectile Type** (Type 1, 2, 7, or 8).
        - $i$: Typically ranges from **0.9 to 1.1** when an appropriate reference function is chosen.
        - Geometric approx: $i \approx \frac{2}{n} \sqrt{\frac{4n-1}{n}}$, where $n$ is the ogive radius in calibers (CRH).

#### 3. Air Density Models

The engine supports three historical density models:
1. **US Pre-1945**: $\rho_{ratio} = 10^{-0.000045 \cdot y}$
2. **British Standard**: $\rho_{ratio} = 0.1^{0.141 \cdot (y / 3048)}$
3. **ICAO Standard**: Polynomial approximation for the standard atmosphere.
