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
