use std::any::Any;
use wasm_bindgen::prelude::*;
use serde_json::{json, Value, Map};
use web_sys::console;
use crate::constants::{KG_TO_LB, METER_TO_FOOT, MM_TO_INCH, RAD_TO_DEG};

pub mod facehard80;
pub mod constants;
pub mod calculations;
pub mod types;
pub mod projectile;
pub mod armor;
pub mod ballistics;
pub mod dto;

#[wasm_bindgen]
pub fn get_drag_tables()-> Result<JsValue, JsError>{
    let result = vec![
        types::DragTable::parse_const(ballistics::drag_table::DRAG_KD2),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_KD8),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_LAV1938),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_LAW1940),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_ARROW),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_SPHERE),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_KD7),
        types::DragTable::parse_const(ballistics::drag_table::DRAG_GAVRE),
    ];
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}

#[wasm_bindgen]
pub fn get_projectile_props()-> Result<JsValue, JsError>{
    let result = projectile::props::ALL_PROJS.map(types::ProjectileProps::to_dto).to_vec();
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}

#[wasm_bindgen]
pub fn get_projectiles()-> Result<JsValue, JsError>{
    let result = projectile::ALL_PROJ.map(types::Projectile::to_dto).to_vec();
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}
// let data: Value = json!({
//     "name": "John",
//     "age": 30,
//     "active": true
// });
#[wasm_bindgen]
pub fn get_armor()-> Result<JsValue, JsError>{
    let armor_names = armor::props::get_prop_names();
    let armor_props = armor_names.clone().map(|name| armor::props::get_armor_prop(name.as_str()).to_dto().description);
    let result: Value = Value::Object(
        armor_names.clone().iter()
            .zip(armor_props.clone().iter())
            .map(|(k, v)| (k.to_string(), json!(v)))
            .collect::<Map<String, Value>>()
    );
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}

#[wasm_bindgen]
pub fn run_preset(armr: JsValue, proj: JsValue, params: JsValue, )-> Result<JsValue, JsError>{
    let mut facehard = facehard80::FaceHard80::default();
    let armr_props: Result<String, JsError> = serde_wasm_bindgen::from_value(armr).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_props: Result<String, JsError> = serde_wasm_bindgen::from_value(proj).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_des = proj_props?;
    let params_cvt: Result<Value, JsError> = serde_wasm_bindgen::from_value(params).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let param_json = params_cvt?;
    let d = param_json["d"].as_f64().unwrap();
    let vs = param_json["vs"].as_f64().unwrap();
    let ta = param_json["ta"].as_f64().unwrap();
    let wt = param_json["wt"].as_f64().unwrap();
    let ob_k = param_json["ob"].as_f64().unwrap();
    let x = (&mut facehard).run_preset(
        // types::Armor::new(armor::props::BRWWIICA, 26.5, 1.),
        types::Armor::new(armor::props::get_armor_prop(armr_props?.as_str()), ta, 1.),
        types::Projectile::new(projectile::props::get_proj_props(proj_des.as_str()), d, wt, None),
        ob_k,
        vs,
        false,
        false,
        0., 0.
    );
    println!("FaceHard80: BRWWIICA and BPR_9 \n {} ft/s", x);
    serde_wasm_bindgen::to_value(&facehard80::FaceHard80::to_dto(facehard)).map_err(|e| JsError::new(&format!("serialize: {e}")))
}


#[wasm_bindgen]
pub fn calc_pen_ranges(
    armr: JsValue,
    proj: JsValue,
    params: JsValue,
)-> Result<JsValue, JsError> {
    /*
        ta: ta | 12,
        d: d | 15,
            wt: wt | 1910,
            vi: vi | 2500,
            ff: ff | 1,
            air_density: air_density ?? 1.2225,
            drag_type: drag_type ?? 8,
     */
    console_error_panic_hook::set_once();

    let armr_props: Result<String, JsError> = serde_wasm_bindgen::from_value(armr).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_props: Result<String, JsError> = serde_wasm_bindgen::from_value(proj).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let params_cvt: Result<Value, JsError> = serde_wasm_bindgen::from_value(params).map_err(|e| JsError::new(&format!("serialize: {e}")));

    let env = ballistics::BallisticEnvironment {
        air_density_factor: 1.,
        density_function_type: 2,
        ..ballistics::BallisticEnvironment::default()
    };
    let param_json = params_cvt?;
    let pentp = param_json["pentp"].as_i64().unwrap() as i32;
    let ta = param_json["ta"].as_f64().unwrap();
    let wwt = param_json["wwt"].as_f64().unwrap();
    let wchwt = param_json["wchwt"].as_f64().unwrap();
    let caprmvflg = param_json["caprmv"].as_i64().unwrap();
    let caprmv = caprmvflg == 1;
    let caphdrmv = caprmvflg == 2;
    let v0 = param_json["vi"].as_f64().unwrap() / METER_TO_FOOT;
    let d = param_json["d"].as_f64().unwrap();
    let d_mm = d / MM_TO_INCH;
    let ob_k = param_json["ob_k"].as_f64().unwrap();
    let ob_apr = param_json["ob_apr"].as_f64().unwrap();
    let wt = param_json["wt"].as_f64().unwrap();
    let wt_kg = wt / KG_TO_LB;
    let ff = param_json["ff"].as_f64().unwrap();  // i=1.02 relative to Projectile Type 2
    let projectile = types::Projectile::new(
        projectile::props::get_proj_props(proj_props?.as_str()),
        d,
        wt,
        None,
    );
    let armor_name = armr_props?;
    let armor_props: types::ArmorProps = armor::props::get_armor_prop(armor_name.as_str());
    // console::log_1(&format!("{} {}", armor_props.description, armor_name.as_str()).into());
    let binary_search = |projectile: types::Projectile, ob: f64, vs: f64| -> f64 {
        let (mut low, mut high) = (0.1, 60.);
/*
    'PENTP=0 NO HOLING OF PLATE: Only impact shock & plate distortion damage behind plate
    'PENTP=1 NO HOLING OF PLATE: Impact shock & plate distortion & thrown splinters cause
    'PENTP=2 PLATE HOLED AND NORMAL PLUG PUNCHED OUT, BUT INTACT PROJECTILE REJECTED
    'PENTP=3 PLATE HOLED AND NORMAL PLUG PUNCHED OUT, BUT DAMAGED PROJECTILE REJECTED
    'PENTP=4 PARTIAL PENETRATION: Broken-up lower body (= 50% body weight) penetrates, but projectile nose ricochets (Major damage behind plate if filler explodes/burns)
    'PENTP=5 PARTIAL PENETRATION: Broken-up nose & upper body (= 50% body weight) penetrate, but projectile lower body rejected (Filler rarely has any effect behind plate)
    'PENTP=6 COMPLETE PENETRATION ACHIEVED: If Exit Angle > 0, Delta Plug pieces ejected
 */
        let mut pntp: i32 = 0;
        for i in 0..=14 {
            let mid = (low + high) / 2.;
            let mut facehard = facehard80::FaceHard80::default();
            let target_armor = types::Armor::new(
                armor_props,
                mid,
                1.,
            );
            let vlmt = (&mut facehard).run_preset(
                target_armor, projectile, ob, vs, caprmv, caphdrmv, wchwt, wwt
            );
            if vlmt <= vs && pentp == 6{
                low = mid;
                pntp = facehard.pentp;
            }
            // else if facehard.vnplug <= vs && facehard.pentp >= pentp && pentp >= 4{
            //     low = mid;
            //     pntp = facehard.pentp;
            // }
            else if facehard.vhol <= vs && facehard.pentp >= pentp{
                low = mid;
                pntp = facehard.pentp;
            } else {
                high = mid;
            }
        }
        // console::log_1(&format!("{pntp}").into());
        if pntp == 0{
            return 0.
        }
        (low + high) / 2.
    };
    let mut output: Vec<dto::RangePenetration> = vec![];
    let drag_table = types::DragTable::parse_const(ballistics::drag_table::get_drag_by_name(param_json["drag_type"].as_str().unwrap()));
    for i in 0..=40{
        let eb = ballistics::ExteriorBallistics { df_base: param_json["air_density"].as_f64().unwrap() };
        let results = eb.run_integration(
            v0,
            i as f64,
            d_mm,
            wt_kg,
            ff,
            0.1,
            drag_table.clone(),
            env.clone(),
        );
        let last = results.last().unwrap();
        let ob_des = -last.ld * RAD_TO_DEG;
        let combined_angle = ((
            ob_des.to_radians().cos()
                * ob_k.to_radians().cos()
                * ob_apr.to_radians().cos())
            - (ob_des.to_radians().sin()
            * ob_k.to_radians().sin()))
            .acos()
            .to_degrees();
        let thk = binary_search(
            projectile,
            combined_angle,
            last.vo * METER_TO_FOOT,
        );
        output.push(dto::RangePenetration{ range: last.rg * METER_TO_FOOT / 3., penetration: thk, vs:  last.vo * METER_TO_FOOT, ob: combined_angle})
    }
    serde_wasm_bindgen::to_value(&output).map_err(|e| JsError::new(&format!("serialize: {e}")))
}


#[wasm_bindgen]
pub fn calc_ob_pen(
    armr: JsValue,
    proj: JsValue,
    params: JsValue,
)-> Result<JsValue, JsError> {
    console_error_panic_hook::set_once();
    let armr_props: Result<String, JsError> = serde_wasm_bindgen::from_value(armr).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_props: Result<String, JsError> = serde_wasm_bindgen::from_value(proj).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let params_cvt: Result<Value, JsError> = serde_wasm_bindgen::from_value(params).map_err(|e| JsError::new(&format!("serialize: {e}")));

    let env = ballistics::BallisticEnvironment {
        air_density_factor: 1.,
        density_function_type: 2,
        ..ballistics::BallisticEnvironment::default()
    };
    let param_json = params_cvt?;
    let ta = param_json["ta"].as_f64().unwrap();
    let wwt = param_json["wwt"].as_f64().unwrap();
    let chwt = param_json["chwt"].as_f64().unwrap();
    let wchwt = wwt + chwt;
    let caprmvflg = param_json["caprmv"].as_i64().unwrap();
    let caprmv = caprmvflg == 1;
    let caphdrmv = caprmvflg == 2;
    let v0 = param_json["vi"].as_f64().unwrap() / METER_TO_FOOT;
    let d = param_json["d"].as_f64().unwrap();
    let d_mm = d / MM_TO_INCH;
    let ob_k = param_json["ob_k"].as_f64().unwrap();
    let ob_apr = param_json["ob_apr"].as_f64().unwrap();
    let wt = param_json["wt"].as_f64().unwrap();
    let wt_kg = wt / KG_TO_LB;
    let ff = param_json["ff"].as_f64().unwrap();  // i=1.02 relative to Projectile Type 2
    let projectile = types::Projectile::new(
        projectile::props::get_proj_props(proj_props?.as_str()),
        d,
        wt,
        None,
    );
    let armor_name = armr_props?;
    let armor_props: types::ArmorProps = armor::props::get_armor_prop(armor_name.as_str());
    let drag_table = types::DragTable::parse_const(ballistics::drag_table::get_drag_by_name(param_json["drag_type"].as_str().unwrap()));
    let mut output: Vec<dto::RangePenetration> = vec![];

    let binary_search = |projectile: types::Projectile, ob1: f64, vs: f64| -> f64 {
        let (mut low, mut high) = (0.1, 60.);
        let mut pntp: i32 = 0;
        for i in 0..=14 {
            let mid:f64 = (low + high) / 2.;
            let mut facehard = facehard80::FaceHard80::default();
            let target_armor = types::Armor::new(
                armor_props,
                ta,
                1.,
            );
            let combined_angle = (mid.to_radians().tan().powi(2) + ob1.to_radians().tan().powi(2)).sqrt().atan().to_degrees();
            let vlmt = (&mut facehard).run_preset(
                target_armor, projectile, combined_angle, vs, caprmv, caphdrmv, wchwt, wwt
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
    };
    for i in 0..=40 {
        let eb = ballistics::ExteriorBallistics { df_base: param_json["air_density"].as_f64().unwrap() };
        let results = eb.run_integration(
            v0,
            (i as f64) / 2.,
            d_mm,
            wt_kg,
            ff,
            0.1,
            drag_table.clone(),
            env.clone(),
        );
        let last = results.last().unwrap();
        let dgr = binary_search(
            projectile,
            -last.ld * RAD_TO_DEG,
            last.vo * METER_TO_FOOT,
        );
        output.push(dto::RangePenetration{ range: last.rg * METER_TO_FOOT / 3., penetration: dgr, vs:  last.vo * METER_TO_FOOT, ob: (dgr.to_radians().tan().powi(2) + (-last.ld * RAD_TO_DEG).to_radians().tan().powi(2)).sqrt().atan().to_degrees()})
    }
    serde_wasm_bindgen::to_value(&output).map_err(|e| JsError::new(&format!("serialize: {e}")))

}