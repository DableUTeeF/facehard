use crate::constants::RAD_TO_DEG;
use crate::types::DragTable;
use wasm_bindgen::prelude::*;

pub mod drag_table;

#[wasm_bindgen]
#[derive(Clone)]
pub struct BallisticEnvironment{
    pub air_density_factor: f64,
    pub initial_altitude: f64,
    pub density_function_type: i32,
}
impl Default for BallisticEnvironment {
    fn default() -> Self {
        Self{
            air_density_factor: 1.,
            initial_altitude: 0.,
            density_function_type: 1,
        }
    }
}
impl BallisticEnvironment {
    pub fn get_density_ratio(self, altitude_m: f64) -> f64{
        if self.density_function_type == 1 {

            return 10.0f64.powf(-0.000045 * altitude_m)
        }
        else if self.density_function_type == 2
        {
            // British: LL = .1 ^ (.141 * (Y / 3048))
            return 0.1f64.powf(0.141 * (altitude_m / 3048.0))
        }
        else if self.density_function_type == 3 {
            // ICAO: LL = Z4*Y^4 + Z3*Y^3 + Z2*Y^2 + Z1*Y + 1
            return 1.34279408e-18 * altitude_m.powi(4) + -9.87941429e-14 * altitude_m.powi(3) + 3.90848966e-9 * altitude_m * altitude_m + -9.69888125e-5 * altitude_m + 1.
        }
        1.
    }
}

#[wasm_bindgen]
#[derive(Default, Clone)]
pub struct TrajectoryPoint{
    pub tt: f64,  // time: float
    pub rg: f64,  // range_m: float
    pub ao: f64,  // altitude_m: float
    pub vo: f64,  // velocity_ms: float
    pub ld: f64,  // angle_rad: float
}

#[wasm_bindgen]
pub struct ExteriorBallistics{
    pub df_base: f64,
}
impl ExteriorBallistics {
    pub fn run_integration(
        self,
        v0_ms: f64,
        angle_deg: f64,
        caliber_mm: f64,
        mass_kg: f64,
        form_factor: f64,
        interval_s: f64,
        drag_table: DragTable,
        env: BallisticEnvironment,
        to_imperial: bool,
    ) -> Vec<TrajectoryPoint> {
        // Initialization
        let mut vo = v0_ms;
        let mut ld = angle_deg / RAD_TO_DEG;
        let mut rg = 0.0;
        let mut ao = env.initial_altitude;
        let mut tt = 0.0;
        if to_imperial{
            vo /= 3.28084;
            ao /= 3.28084;
        }

        // Ballistic Coefficient (C)
        // C = M / (FF * AD * D^2)
        // D in cm (caliber_mm / 10)
        let d_cm = caliber_mm / 10.0;
        let c = mass_kg / (form_factor * env.air_density_factor * d_cm * d_cm);

        let mut points: Vec<TrajectoryPoint> = (&[TrajectoryPoint{ tt, rg, ao, vo, ld }]).to_vec();
        let mut step = 0;
        loop {
            step += 1;
            if step >= 100000{
                break;
            }

            // Predict state at end of interval
            let xo = vo * ld.cos();
            let yo = vo * ld.sin();

            // 1ST PREDICTION
            // Retardation
            let g = 9.80445 - (0.0000030445 * ao);
            let cs = 344.0 - (0.004 * ao); // Speed of sound

            let mach = vo / cs;
            let kd = drag_table.clone().get_kd(mach);

            // Retardation
            // The standard drag formula used in Jurens BASIC and 2022 research.
            // a = kd * (df_base / 10000.0) * v^2 / (c / density_ratio)
            let ro = kd * (self.df_base / 10000.0) * (vo*vo);
            let density_ratio = env.clone().get_density_ratio(ao);
            let eo = ro / (c / density_ratio);

            let ho = eo * ld.cos();
            let jo = eo * ld.sin() + g;

            // Predict state at end of interval
            let x1 = xo - (ho * interval_s);
            let y1 = yo - (jo * interval_s);
            let v1 = (x1*x1 + y1*y1).sqrt();
            let l1 = y1.atan2(x1);

            // 2ND PREDICTION (using mean conditions)
            let m_vel_y = (yo + y1) / 2.0;
            let est_alt = (m_vel_y * interval_s) + ao;

            let density_ratio_1 = env.clone().get_density_ratio(est_alt);
            let mach_1 = v1 / cs; // Simplified: sound speed at start alt
            let kd_1 = drag_table.clone().get_kd(mach_1);

            let r1 = kd_1 * (self.df_base / 10000.0) * (v1*v1);
            let e1 = r1 / (c / density_ratio_1);

            let h1 = e1 * l1.cos();
            let j1 = e1 * l1.sin() + g;

            // Mean retardation
            let h2 = (ho + h1) / 2.0;
            let j2 = (jo + j1) / 2.0;

            let x2 = xo - (h2 * interval_s);
            let y2 = yo - (j2 * interval_s);
            let v2 = (x2*x2 + y2*y2).sqrt();
            let l2 = y2.atan2(x2);

            // 3RD PREDICTION
            let m_vel_y_2 = (yo + y2) / 2.0;
            let est_alt_2 = (m_vel_y_2 * interval_s) + ao;

            let density_ratio_2 = env.clone().get_density_ratio(est_alt_2);
            let mach_2 = v2 / cs;
            let kd_2 = drag_table.clone().get_kd(mach_2);

            let r2 = kd_2 * (self.df_base / 10000.0) * (v2*v2);
            let e2 = r2 / (c / density_ratio_2);

            let h3 = e2 * l2.cos();
            let j3 = e2 * l2.sin() + g;

            let h4 = (ho + h3) / 2.0;
            let j4 = (jo + j3) / 2.0;

            let x3 = xo - (h4 * interval_s);
            let y3 = yo - (j4 * interval_s);
            let v3 = (x3*x3 + y3*y3).sqrt();
            let l3 = y3.atan2( x3);

            // Final state update for this step
            let m_vel_y_final = (yo + y3) / 2.0;
            let m_vel_x_final = (xo + x3) / 2.0;

            let fh = m_vel_x_final * interval_s;
            let fv = m_vel_y_final * interval_s;

            tt += interval_s;
            rg += fh;
            ao += fv;
            vo = v3;
            ld = l3;
            points.push(TrajectoryPoint{tt, rg, ao, vo, ld});
            if ao < 0.{
                break
            }
        }
        if to_imperial {
            // 3.28084
            let mut pts: Vec<TrajectoryPoint> = vec![];
            for p in points.clone(){
                pts.push(
                    TrajectoryPoint{
                        tt: p.tt,
                        rg: p.rg * 3.28084,
                        ao: p.ao * 3.28084,
                        vo: p.vo * 3.28084,
                        ld: p.ld,
                    }
                )
            }
            return pts
        }
        points
    }
}