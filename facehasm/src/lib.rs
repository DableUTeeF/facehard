use wasm_bindgen::prelude::*;
use serde_json::{json, Value, Map};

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
    let result =  vec![
        types::DragTable::parse_const(ballistics::drag_table::DRAG_KD2),
    ];
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}

#[wasm_bindgen]
pub fn get_projectiles()-> Result<JsValue, JsError>{
    let result = projectile::props::ALL_PROJS.map(types::ProjectileProps::to_dto).to_vec();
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
pub fn run_preset(armr: JsValue, proj: JsValue, )-> Result<JsValue, JsError>{
    let mut facehard = facehard80::FaceHard80::default();
    let armr_props: Result<String, JsError> = serde_wasm_bindgen::from_value(armr).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_props: Result<String, JsError> = serde_wasm_bindgen::from_value(proj).map_err(|e| JsError::new(&format!("serialize: {e}")));
    let proj_des = proj_props?;
    let x = (&mut facehard).run_preset(
        // types::Armor::new(armor::props::BRWWIICA, 26.5, 1.),
        types::Armor::new(armor::props::get_armor_prop(armr_props?.as_str()), 26.5, 1.),
        types::Projectile::new(projectile::props::get_proj_props(proj_des.as_str()), 15., 1910., None),
        1.2,
        2342.,
    );
    println!("FaceHard80: BRWWIICA and BPR_9 \n {} ft/s", x);
    serde_wasm_bindgen::to_value(&facehard80::FaceHard80::to_dto(facehard)).map_err(|e| JsError::new(&format!("serialize: {e}")))
}

#[wasm_bindgen]
pub fn calc_pen_ranges(
    armr: JsValue,
    proj: JsValue,
    ta: JsValue,
    d: JsValue,
    wt: JsValue,
    vi: JsValue,
)-> Result<JsValue, JsError> {

}
