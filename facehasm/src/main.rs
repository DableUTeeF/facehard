use std::io::Error;
use facehasm::armor::props::{BRWWIICA, KCAA1911};
use facehasm::ballistics::{drag_table, BallisticEnvironment, ExteriorBallistics, TrajectoryPoint};
use facehasm::ballistics::drag_table::{DRAG_GAVRE, DRAG_KD2};
use facehasm::constants::{KG_TO_LB, METER_TO_FOOT, MM_TO_INCH, M_TO_YD, RAD_TO_DEG};
use facehasm::facehard80::FaceHard80;
use facehasm::projectile::props::br::BPR_9;
use facehasm::types::{Armor, DragTable, Projectile};
use serde_json::{json, Value, Map};
use wasm_bindgen::{JsError, JsValue};
use facehasm::projectile::get_projectiles;
use polars::prelude::*;


fn binary_search(projectile: Projectile, rt: &str, ob: f64, vs: f64) -> f64{
    let (mut low, mut high) = (0.1, 60.);
    let mut pntp: i32 = 0;
    for i in 0..=14 {
        let mid = (low + high) / 2.;
        let target_armor = Armor::new(facehasm::armor::props::KCAA1892, mid, 1.);
        let mut facehard = FaceHard80::default();
        let vlmt = (&mut facehard).run_preset(
            target_armor, projectile, ob, vs, false, false, 0., 0.
        );
        if vlmt < vs && facehard.pentp == 6{
            low = mid;
        } else {
            high = mid;
        }
        pntp = facehard.pentp;
    }
    // console::log_1(&format!("{pntp}").into());
    (low + high) / 2.
}

fn row_validate(row: &Vec<Value>, rt: &str) -> (f64, f64, f64, f64, f64, f64){
    let elvation = &row[0].as_f64().unwrap();
    let range = &row[1].as_f64().unwrap() * 1000.;
    let striking_velocity = &row[2].as_f64().unwrap() * METER_TO_FOOT;
    let striking_angle = &row[3].as_f64().unwrap();
    let belt_penetration = &row[10].as_f64().unwrap() * MM_TO_INCH;
    let projectile = get_projectiles(rt);

    let thk = binary_search(projectile, rt, *striking_angle, striking_velocity);

    let env = BallisticEnvironment {
        air_density_factor: 1.,
        density_function_type: 2,
        ..BallisticEnvironment::default()
    };
    let eb = ExteriorBallistics { df_base: 1.2225 };
    let v0_jp = projectile.muzzle_velocity / METER_TO_FOOT;
    let angle_jp = elvation;
    let d_jp = projectile.d * 25.4;
    let m_jp = projectile.wt / KG_TO_LB;
    let ff_jp = projectile.form_factor;  // i=1.02 relative to Projectile Type 2

    let results_jp = eb.run_integration(
        v0_jp,
        *angle_jp,
        d_jp,
        m_jp,
        ff_jp,
        0.1,
        DragTable::parse_const(drag_table::get_drag_by_name(projectile.drag_profile)),
        env
    );
    let last_jp = results_jp.last().unwrap();

    // println!("{elvation} {range} {striking_velocity} {striking_angle} {belt_penetration} {thk}", )
    // println!(
    //     "{belt_penetration} {range} {striking_velocity}",
    // );
    // println!(
    //     "{thk} {} {}",
    //     last_jp.rg,
    //     last_jp.vo * METER_TO_FOOT,
    // );
    (last_jp.rg, last_jp.vo, range, striking_velocity, belt_penetration, thk)
}

fn validate_table() -> PolarsResult<()>{
    let data = std::fs::read_to_string("/home/palm/PycharmProjects/facehard/naval_gun_range_tables.json").unwrap();
    let data2 = std::fs::read_to_string("/home/palm/PycharmProjects/facehard/naval_gun_list.json").unwrap();
    let rt: Value = serde_json::from_str(&data).unwrap();
    let gl: Value = serde_json::from_str(&data2).unwrap();

    for i in 0..21 {
        let rt_n = &rt[i]["rt"].as_str().unwrap();
        println!("{rt_n}", );
        let mut df = df![
            "range_gt" => Vec::<f64>::new(),
            "range_pd" => Vec::<f64>::new(),
            "vs_gt" => Vec::<f64>::new(),
            "vs_pd" => Vec::<f64>::new(),
            "pen_gt" => Vec::<f64>::new(),
            "pen_pd" => Vec::<f64>::new(),
        ]?;

        let mm = &rt[i]["range_table"].as_array();
        for j in 0..mm.unwrap().len() - 1 {
            let (rg, vo, range, striking_velocity, belt_penetration, thk) = row_validate(
                mm.unwrap()[j]["source_values"].as_array().unwrap(),
                rt_n,
            );
            let row = df![
                "range_gt" => [range],
                "range_pd" => [rg],
                "vs_gt" => [striking_velocity],
                "vs_pd" => [vo * METER_TO_FOOT],
                "pen_gt" => [belt_penetration],
                "pen_pd" => [thk],
            ]?;

            df.vstack_mut(&row)?;

        }
        let mut file = std::fs::File::create(format!("/home/palm/PycharmProjects/facehard/output/rust_validation/{rt_n}.csv"))?;
        CsvWriter::new(&mut file).finish(&mut df)?;
    }
    Ok(())
}

fn main() {
    validate_table();
    // let mut facehard = FaceHard80::default();
    // let x = (&mut facehard).run_preset(
    //     Armor::new(KCAA1911, 22.5625, 1.),
    //     Projectile::new(BPR_9, 15., 1910., None),
    //     15.51057503506434,
    //     2395.3583174052505,
    //     false,
    //     false,
    //     0.,
    //     0.,
    // );
    // println!("FaceHard80: BRWWIICA and BPR_9 \n {} {}", x, facehard.vebl);
    //
    // let env = BallisticEnvironment {
    //     air_density_factor: 1.,
    //     density_function_type: 2,
    //     ..BallisticEnvironment::default()
    // };
    // let eb = ExteriorBallistics { df_base: 1.2225 };
    // let v0_jp = 773.66;
    // let angle_jp = 6.3;
    // let d_jp = 305.0;
    // let m_jp = 470.826;
    // let ff_jp = 0.71;  // i=1.02 relative to Projectile Type 2
    //
    // let results_jp = eb.run_integration(
    //     v0_jp, angle_jp, d_jp, m_jp, ff_jp, 0.1, DragTable::parse_const(DRAG_GAVRE), env);
    // let last_jp = results_jp.last().unwrap();
    // println!("Range: {} km", last_jp.rg / 1000.);
    // println!("Striking Velocity: {} m/s", last_jp.vo);
    // println!("Angle of Fall: {} degrees\n", -last_jp.ld * RAD_TO_DEG);

}
