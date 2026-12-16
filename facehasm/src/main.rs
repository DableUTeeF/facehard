use facehasm::armor::props::{BRWWIICA, KCAA1911};
use facehasm::ballistics::{BallisticEnvironment, ExteriorBallistics};
use facehasm::ballistics::drag_table::DRAG_KD2;
use facehasm::calc_pen_ranges;
use facehasm::constants::RAD_TO_DEG;
use facehasm::facehard80::FaceHard80;
use facehasm::projectile::props::br::BPR_9;
use facehasm::types::{Armor, DragTable, Projectile};
use serde_json::{json, Value, Map};
use wasm_bindgen::{JsError, JsValue};

fn main() {
    let mut facehard = FaceHard80::default();
    let x = (&mut facehard).run_preset(
        Armor::new(KCAA1911, 22.5625, 1.),
        Projectile::new(BPR_9, 15., 1910., None),
        15.51057503506434,
        2395.3583174052505,
    );
    println!("FaceHard80: BRWWIICA and BPR_9 \n {} {}", x, facehard.vebl);

    let env = BallisticEnvironment {
        air_density_factor: 1.,
        density_function_type: 2,
        ..BallisticEnvironment::default()
    };
    let eb = ExteriorBallistics { df_base: 1.2225 };
    println!("--- Japanese 46cm (Yamato) ---");
    let v0_jp = 784.08;
    let angle_jp = 5.3;
    let d_jp = 460.0;
    let m_jp = 1460.0;
    let ff_jp = 1.02;  // i=1.02 relative to Projectile Type 2

    let results_jp = eb.run_integration(
        v0_jp, angle_jp, d_jp, m_jp, ff_jp, 0.1, DragTable::parse_const(DRAG_KD2), env);
    let last_jp = results_jp.last().unwrap();
    println!("Range: {} km", last_jp.rg / 1000.);
    println!("Striking Velocity: {} m/s", last_jp.vo);
    println!("Angle of Fall: {} degrees\n", -last_jp.ld * RAD_TO_DEG);

}
