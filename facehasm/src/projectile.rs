use web_sys::js_sys::Intl::PluralCategory::Many;
use crate::constants::{KG_TO_LB, METER_TO_FOOT};
use crate::types::Projectile;
pub mod props;

pub const DEFAULT_PROJ: Projectile = Projectile{
    props: props::default::DEFAULT_1,
    d: 0.0,
    hard: 0,
    bend: 0,
    caphdrmv: false,
    caphdloss: 0.0,
    wt: 0.0,
    wb: 0.0,
    wtsave: 0.0,
    wbsave: 0.0,
    wchwt: 0.0,
    wwt: 0.0,
    wrmv: false,
    den: 0.0,
    lcmod: 0.0,
    shatmult: 0.0,
    ndap: 0.0,
    description: "",
    ship: "",
    nation: "",
    muzzle_velocity: 0.,
    form_factor: 0.,
    drag_profile: "GAVRE",
};

pub const RT1: Projectile = Projectile{
    props: props::ger::GPR_12,
    ship: "Deutschland",
    nation: "Germany",
    d: 11.1,
    wt: 300.6 * KG_TO_LB,
    muzzle_velocity: 919.1 * METER_TO_FOOT,
    form_factor: 1.0406,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT2: Projectile = Projectile{
    props: props::ger::GPR_14,
    ship: "Scharnhorst",
    nation: "Germany",
    d: 11.1,
    wt: 727.5246,
    muzzle_velocity: 2949.803244,
    form_factor: 0.8634,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT3: Projectile = Projectile{
    props: props::ru::RPR_4,
    ship: "Gangut",
    nation: "Russia",
    d: 12.,
    wt: 1037.935096,
    muzzle_velocity: 2538.385908,
    form_factor: 0.7151,
    drag_profile: "GAVRE",
    ..DEFAULT_PROJ
};

pub const RT4: Projectile = Projectile{
    props: props::fr::FPR_5,
    ship: "Courbet",
    nation: "France",
    d: 12.,
    wt: 944.4592079999999,
    muzzle_velocity: 2590.879348,
    form_factor: 1.0193,
    drag_profile: "GAVRE",
    ..DEFAULT_PROJ
};

pub const RT5: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "Alaska",
    nation: "USA",
    d: 12.,
    wt: 1140.009002,
    muzzle_velocity: 2479.9869559999997,
    form_factor: 1.0428,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT6: Projectile = Projectile{
    props: props::it::IPR_12,
    ship: "Cavour",
    nation: "Italy",
    d: 12.6,
    wt: 1157.4254999999998,
    muzzle_velocity: 2709.3176719999997,
    form_factor: 1.152,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT7: Projectile = Projectile{
    props: props::fr::FPR_7,
    ship: "Dunkerque",
    nation: "France",
    d: 13.,
    wt: 1234.5872,
    muzzle_velocity: 2876.312428,
    form_factor: 0.9685,
    drag_profile: "KD7",
    ..DEFAULT_PROJ
};

pub const RT8: Projectile = Projectile{
    props: props::fr::FPR_5,
    ship: "Bretagne",
    nation: "France",
    d: 13.4,
    wt: 1223.5640999999998,
    muzzle_velocity: 2626.968588,
    form_factor: 1.2393,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT9: Projectile = Projectile{
    props: props::jp::JPR_11,
    ship: "Kongo",
    nation: "Japan",
    d: 14.,
    wt: 1485.0320319999998,
    muzzle_velocity: 2539.698244,
    form_factor: 1.1908,
    drag_profile: "KD2",
    ..DEFAULT_PROJ
};

pub const RT10: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "Nevada",
    nation: "USA",
    d: 14.,
    wt: 1500.023448,
    muzzle_velocity: 2580.052576,
    form_factor: 1.0626,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT11: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "Tennessee",
    nation: "USA",
    d: 14.,
    wt: 1500.023448,
    muzzle_velocity: 2679.462028,
    form_factor: 1.0826,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT12: Projectile = Projectile{
    props: props::br::BPR_16,
    ship: "King George V",
    nation: "England",
    d: 14.,
    wt: 1589.971944,
    muzzle_velocity: 2482.939712,
    form_factor: 0.8925,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT13: Projectile = Projectile{
    props: props::br::BPR_16,
    ship: "Warspite",
    nation: "England",
    d: 15.,
    wt: 1938.081442,
    muzzle_velocity: 2458.005328,
    form_factor: 0.9556,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT14: Projectile = Projectile{
    props: props::it::IPR_12,
    ship: "Littorio",
    nation: "Italy",
    d: 15.,
    wt: 1951.0886999999998,
    muzzle_velocity: 2774.934472,
    form_factor: 0.8727,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT15: Projectile = Projectile{
    props: props::ger::GPR_15,
    ship: "Bismarck",
    nation: "Germany",
    d: 15.,
    wt: 1763.696,
    muzzle_velocity: 2720.144444,
    form_factor: 0.8781,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT16: Projectile = Projectile{
    props: props::fr::FPR_8,
    ship: "Richelieu",
    nation: "France",
    d: 15.,
    wt: 1948.8840799999998,
    muzzle_velocity: 2646.653628,
    form_factor: 0.962,
    drag_profile: "KD7",
    ..DEFAULT_PROJ
};

pub const RT17: Projectile = Projectile{
    props: props::jp::JPR_11,
    ship: "Nagato",
    nation: "Japan",
    d: 16.1,
    wt: 2248.7124,
    muzzle_velocity: 2572.506644,
    form_factor: 1.1558,
    drag_profile: "KD2",
    ..DEFAULT_PROJ
};

pub const RT18: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "Colorado",
    nation: "USA",
    d: 16.,
    wt: 2239.89392,
    muzzle_velocity: 2500.00008,
    form_factor: 1.0016,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT19: Projectile = Projectile{
    props: props::br::BPR_15,
    ship: "Nelson",
    nation: "England",
    d: 16.,
    wt: 2048.0919799999997,
    muzzle_velocity: 2614.173312,
    form_factor: 0.943,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT20: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "South Dakota",
    nation: "USA",
    d: 16.,
    wt: 2699.998114,
    muzzle_velocity: 2279.855716,
    form_factor: 0.9557,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT21: Projectile = Projectile{
    props: props::us::UPR_18,
    ship: "Iowa",
    nation: "USA",
    d: 16.,
    wt: 2699.998114,
    muzzle_velocity: 2479.9869559999997,
    form_factor: 1.0069,
    drag_profile: "KD8",
    ..DEFAULT_PROJ
};

pub const RT22: Projectile = Projectile{
    props: props::jp::JPR_12,
    ship: "Yamato",
    nation: "Japan",
    d: 18.1,
    wt: 3218.7452,
    muzzle_velocity: 2572.506644,
    form_factor: 1.02,
    drag_profile: "KD2",
    ..DEFAULT_PROJ
};

pub const ALL_PROJ: [Projectile; 22] = [
    RT1,
    RT2,
    RT3,
    RT4,
    RT5,
    RT6,
    RT7,
    RT8,
    RT9,
    RT10,
    RT11,
    RT12,
    RT13,
    RT14,
    RT15,
    RT16,
    RT17,
    RT18,
    RT19,
    RT20,
    RT21,
    RT22,
];

pub fn get_projectiles(name: &str) -> Projectile {
    match name {
        "RT1" => RT1,
        "RT2" => RT2,
        "RT3" => RT3,
        "RT4" => RT4,
        "RT5" => RT5,
        "RT6" => RT6,
        "RT7" => RT7,
        "RT8" => RT8,
        "RT9" => RT9,
        "RT10" => RT10,
        "RT11" => RT11,
        "RT12" => RT12,
        "RT13" => RT13,
        "RT14" => RT14,
        "RT15" => RT15,
        "RT16" => RT16,
        "RT17" => RT17,
        "RT18" => RT18,
        "RT19" => RT19,
        "RT20" => RT20,
        "RT21" => RT21,
        "RT22" => RT22,
        _ => RT22,
    }
}

pub fn get_projectiles2(name: i32) -> Projectile {
    match name {
        1 => RT1,
        2 => RT2,
        3 => RT3,
        4 => RT4,
        5 => RT5,
        6 => RT6,
        7 => RT7,
        8 => RT8,
        9 => RT9,
        10 => RT10,
        11 => RT11,
        12 => RT12,
        13 => RT13,
        14 => RT14,
        15 => RT15,
        16 => RT16,
        17 => RT17,
        18 => RT18,
        19 => RT19,
        20 => RT20,
        21 => RT21,
        22 => RT22,
        _ => RT22,
    }
}
