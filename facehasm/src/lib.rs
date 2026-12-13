pub mod facehard80;
pub mod constants;
pub mod calculations;

use wasm_bindgen::prelude::*;

#[wasm_bindgen]
pub struct BallisticResult {
    pub range_m: f64,
    pub velocity_ms: f64,
    pub angle_rad: f64,
}

#[wasm_bindgen]
pub fn run_simulation(v0: f64, angle_deg: f64) -> BallisticResult {
    // Placeholder for the complex mathematical model
    let angle_rad = angle_deg.to_radians();
    
    BallisticResult {
        range_m: (v0.powi(2) * (2.0 * angle_rad).sin()) / 9.81,
        velocity_ms: v0, // Simplified
        angle_rad: -angle_rad,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_simulation_basic() {
        let result = run_simulation(800.0, 45.0);
        // Basic range check for 45 degrees
        assert!(result.range_m > 0.0);
    }
}
