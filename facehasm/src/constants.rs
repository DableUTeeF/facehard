
//  Obliquity Multipliers (M and MS tables from FH80MAIN.BAS lines 100-101)
pub const M: [f64; 16] = [1.0, 1.045, 1.09, 1.135, 1.18, 1.235, 1.31, 1.4, 1.53, 1.695, 1.9, 2.3, 3.2, 4.9, 8.0, 15.0];

pub const MS: [f64; 18] = [
    1.0, 1.002, 1.0078, 1.0176, 1.0314, 1.0495, 1.0722, 1.0994,
    1.1317, 1.1672, 1.2018, 1.2377, 1.2782, 1.3236, 1.3715, 1.429,
    1.51, 1.6036
];


//  Conversions and Constants
pub const RAD_TO_DEG: f64 = 57.29578;
pub const DEG_TO_RAD: f64 = 0.01745329237161969;
pub const METER_TO_FOOT: f64 = 3.28084;
pub const M_TO_YD: f64 = 0.9144;
pub const MM_TO_INCH: f64 = 0.0393701;
pub const KG_TO_LB: f64 = 2.20462;


//  FH80SBM1.BAS: SUB INITVALHDR
pub const VXP: f64 = 0.8264463;  //  1.0 / 1.21
pub const VDFHARVEY: f64 = 0.13;
pub const VDFSTDWW1: f64 = 0.1256839;
pub const VDFSTDWW2: f64 = 0.09;
pub const VDFBRK: f64 = 0.02;
