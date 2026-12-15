use wasm_bindgen::prelude::*;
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
    let result =  vec![
        types::DragTable::parse_const(ballistics::drag_table::DRAG_KD2),
    ];
    serde_wasm_bindgen::to_value(&result).map_err(|e| JsError::new(&format!("serialize: {e}")))
}


