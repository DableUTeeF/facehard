from dataclasses import dataclass, field
from typing import List, Tuple, Dict
import math

@dataclass
class DragTable:
    name: str
    data: List[Tuple[float, float]]  # (Mach, Kd)

    def get_kd(self, mach: float) -> float:
        if not self.data:
            return 0.0
        if mach <= self.data[0][0]:
            return self.data[0][1]
        if mach >= self.data[-1][0]:
            return self.data[-1][1]
        
        # Linear interpolation
        for i in range(len(self.data) - 1):
            m1, k1 = self.data[i]
            m2, k2 = self.data[i+1]
            if m1 <= mach <= m2:
                return k1 + (mach - m1) * (k2 - k1) / (m2 - m1)
        return self.data[-1][1]

@dataclass
class BallisticEnvironment:
    air_density_factor: float = 1.0  # AD
    initial_altitude: float = 0.0    # AO
    density_function_type: int = 1   # PV: 1=US Pre-1945, 2=British, 3=ICAO
    
    def get_density_ratio(self, altitude_m: float) -> float:
        """Returns density ratio (LL) at given altitude."""
        if self.density_function_type == 1:
            # US Pre-1945: LL = 10 ^ (-.000045 * Y)
            return 10**(-0.000045 * altitude_m)
        elif self.density_function_type == 2:
            # British: LL = .1 ^ (.141 * (Y / 3048))
            return 0.1**(0.141 * (altitude_m / 3048.0))
        elif self.density_function_type == 3:
            # ICAO: LL = Z4*Y^4 + Z3*Y^3 + Z2*Y^2 + Z1*Y + 1
            z1 = -9.69888125e-5
            z2 = 3.90848966e-9
            z3 = -9.87941429e-14
            z4 = 1.34279408e-18
            return z4 * altitude_m**4 + z3 * altitude_m**3 + z2 * altitude_m**2 + z1 * altitude_m + 1
        return 1.0

@dataclass
class TrajectoryPoint:
    time: float
    range_m: float
    altitude_m: float
    velocity_ms: float
    angle_rad: float

class ExteriorBallistics:
    def __init__(self, drag_table: DragTable, df_base: float = 1.2225):
        self.drag_table = drag_table
        self.df_base = df_base  # DF: Standard density in kg/m^3 (Default 1.2225 for Jurens 2022)
        self.rd = 57.295779513 # RD: Rad/Deg conversion
        
    def run_integration(self, 
                        v0_ms: float, 
                        angle_deg: float, 
                        caliber_mm: float, 
                        mass_kg: float, 
                        form_factor: float,
                        interval_s: float = 0.1,
                        env: BallisticEnvironment = BallisticEnvironment(),
                        projectile_type: str = None) -> List[TrajectoryPoint]:
        
        # Select drag table if type is provided
        current_drag_table = self.drag_table
        if projectile_type:
            from facehard.ballistics_data import get_drag_table
            current_drag_table = get_drag_table(projectile_type)
            
        # Initialization
        vo = v0_ms
        ld = angle_deg / self.rd
        rg = 0.0
        ao = env.initial_altitude
        tt = 0.0
        
        # Ballistic Coefficient (C)
        # C = M / (FF * AD * D^2)
        # D in cm (caliber_mm / 10)
        d_cm = caliber_mm / 10.0
        c = mass_kg / (form_factor * env.air_density_factor * (d_cm**2))
        
        points = [TrajectoryPoint(tt, rg, ao, vo, ld)]
        
        # Integration Loop (simplified version of the BASIC's Runge-Kutta-like approach)
        # We'll follow the Jurens logic closely but with clearer Python structure
        
        step = 0
        while step < 100000:
            step += 1
            
            # Predict state at end of interval
            xo = vo * math.cos(ld)
            yo = vo * math.sin(ld)
            
            # 1ST PREDICTION
            # Retardation
            g = 9.80445 - (0.0000030445 * ao)
            cs = 344.0 - (0.004 * ao) # Speed of sound
            
            mach = vo / cs
            kd = current_drag_table.get_kd(mach)
            
            # Retardation
            # The standard drag formula used in Jurens BASIC and 2022 research.
            # a = kd * (df_base / 10000.0) * v^2 / (c / density_ratio)
            ro = kd * (self.df_base / 10000.0) * (vo**2)
            density_ratio = env.get_density_ratio(ao)
            eo = ro / (c / density_ratio)
            
            ho = eo * math.cos(ld)
            jo = eo * math.sin(ld) + g
            
            # Predict state at end of interval
            x1 = xo - (ho * interval_s)
            y1 = yo - (jo * interval_s)
            v1 = math.sqrt(x1**2 + y1**2)
            l1 = math.atan2(y1, x1)
            
            # 2ND PREDICTION (using mean conditions)
            m_vel_y = (yo + y1) / 2.0
            est_alt = (m_vel_y * interval_s) + ao
            
            density_ratio_1 = env.get_density_ratio(est_alt)
            mach_1 = v1 / cs # Simplified: sound speed at start alt
            kd_1 = current_drag_table.get_kd(mach_1)
            
            r1 = kd_1 * (self.df_base / 10000.0) * (v1**2)
            e1 = r1 / (c / density_ratio_1)
            
            h1 = e1 * math.cos(l1)
            j1 = e1 * math.sin(l1) + g
            
            # Mean retardation
            h2 = (ho + h1) / 2.0
            j2 = (jo + j1) / 2.0
            
            x2 = xo - (h2 * interval_s)
            y2 = yo - (j2 * interval_s)
            v2 = math.sqrt(x2**2 + y2**2)
            l2 = math.atan2(y2, x2)
            
            # 3RD PREDICTION
            m_vel_y_2 = (yo + y2) / 2.0
            est_alt_2 = (m_vel_y_2 * interval_s) + ao
            
            density_ratio_2 = env.get_density_ratio(est_alt_2)
            mach_2 = v2 / cs
            kd_2 = current_drag_table.get_kd(mach_2)
            
            r2 = kd_2 * (self.df_base / 10000.0) * (v2**2)
            e2 = r2 / (c / density_ratio_2)
            
            h3 = e2 * math.cos(l2)
            j3 = e2 * math.sin(l2) + g
            
            h4 = (ho + h3) / 2.0
            j4 = (jo + j3) / 2.0
            
            x3 = xo - (h4 * interval_s)
            y3 = yo - (j4 * interval_s)
            v3 = math.sqrt(x3**2 + y3**2)
            l3 = math.atan2(y3, x3)
            
            # Final state update for this step
            m_vel_y_final = (yo + y3) / 2.0
            m_vel_x_final = (xo + x3) / 2.0
            
            fh = m_vel_x_final * interval_s
            fv = m_vel_y_final * interval_s
            
            tt += interval_s
            rg += fh
            ao += fv
            vo = v3
            ld = l3
            
            points.append(TrajectoryPoint(tt, rg, ao, vo, ld))
            
            # Stop if we hit ground
            if ao < 0:
                break
                
        return points

if __name__ == "__main__":
    from facehard.ballistics_data import get_drag_table
    
    # 1. Setup Environment
    env = BallisticEnvironment(density_function_type=2, air_density_factor=1.0)
    
    # 2. Setup Engine (Default to KD2)
    eb = ExteriorBallistics(get_drag_table("KD2"))
    
    # 3. Japanese 46cm (Yamato) Example
    print("--- Japanese 46cm (Yamato) ---")
    v0_jp = 784.08
    angle_jp = 5.3
    d_jp = 460.0
    m_jp = 1460.0
    ff_jp = 1.02  # i=1.02 relative to Projectile Type 2
    
    results_jp = eb.run_integration(v0_jp, angle_jp, d_jp, m_jp, ff_jp, projectile_type="KD2", env=env)
    last_jp = results_jp[-1]
    print(f"Range: {last_jp.range_m / 1000:.2f} km")
    print(f"Striking Velocity: {last_jp.velocity_ms:.2f} m/s")
    print(f"Angle of Fall: {-last_jp.angle_rad * 57.2958:.2f} degrees\n")
    
    # 4. US 16" Mk 7 (Iowa) Example
    print("--- US 16\" Mk 7 (Iowa) ---")
    v0_us = 762.0  # ~2500 fps
    angle_us = 5.0
    d_us = 406.4
    m_us = 1224.7
    ff_us = 1.0    # i=1.0 relative to Projectile Type 8
    
    # We can specify projectile_type="KD8" directly in the call
    results_us = eb.run_integration(v0_us, angle_us, d_us, m_us, ff_us, projectile_type="KD8", env=env)
    last_us = results_us[-1]
    print(f"Range: {last_us.range_m / 1000:.2f} km")
    print(f"Striking Velocity: {last_us.velocity_ms:.2f} m/s")
    print(f"Angle of Fall: {-last_us.angle_rad * 57.2958:.2f} degrees")
