use crate::types::ArmorProps;

fn qvelhmult(ta: f64) -> f64{
    let tharveymax = ta.min(20.0);
    let qvelhthick = -0.027917 * tharveymax + 1.2525;
    let qvelhthin = (-0.035 * tharveymax + 1.28) * qvelhthick;
    if ta < 8. {qvelhthin} else { qvelhthick }
}
pub const DEFAULT: ArmorProps = ArmorProps::new(
    false,
    |_| 1.,
    0,
    false,
    0,
    0,
    |_| false,
    |_| 65.,
    (1., 1.),
);
pub const AVE1898: ArmorProps = ArmorProps{
    q_fn: |_| 0.787,
    cartwl : 2,
    ..DEFAULT
};
pub const AVE1911: ArmorProps = ArmorProps{
    q_fn: |_| 0.787,
    ..DEFAULT
};
pub const AVE1922: ArmorProps = ArmorProps{
    q_fn: |_| 0.787,
    ..DEFAULT
};
pub const AVE1930: ArmorProps = ArmorProps{
    softshat:1,
    thkthn: 1,
    ..DEFAULT
};

pub const GRUSON: ArmorProps = ArmorProps{
    q_fn : |_| 0.617,
    cartwl : 1,
    ub_fn : |ta| {
        if ta <= 15.75 {
            45.
        } else if ta >= 33.07 {
            67.
        } else{
            45. + 22. * (ta - 15.75) / 17.32
        }
    },
    ..DEFAULT
};

pub const COMPOUND: ArmorProps = ArmorProps{
    q_fn : |_| 0.575,
    qdam_const: (0., 0.45),
    ub_fn : |_| 70.,
    cmpnd: true,
    ..DEFAULT
};

pub const HARVEY_MS: ArmorProps = ArmorProps{
    q_fn : |ta| {
        0.702 * 0.982 * (qvelhmult(ta).powf(1. / 1.21))
    },
    qdam_const : (0.864, 0.),
    ub_fn : |ta| {
        100. * (1. - (1.25 / ta))
    },
    thnchl_fn : |ta| ta > 5.,
    ..DEFAULT
};
pub const HARVEY_NI : ArmorProps = ArmorProps{
    q_fn : |ta| {
        0.724 * 0.982 * (qvelhmult(ta).powf(1. / 1.21))
    },
    ..HARVEY_MS
};
pub const KCAA1892: ArmorProps = ArmorProps{
    q_fn: |_| 0.632,
    ..DEFAULT
};
pub const KCAA1894: ArmorProps = ArmorProps{
    q_fn: |_| 0.712,
    ..DEFAULT
};
pub const KCAA1906: ArmorProps = ArmorProps{
    q_fn: |_| 0.828,
    ..DEFAULT
};
pub const KCAA1911: ArmorProps = ArmorProps{
    q_fn: |ta|  if ta < 8.11 {0.877} else { 0.828 },
    ..DEFAULT
};
pub const KCNA1: ArmorProps = ArmorProps{
    q_fn: |_| 0.9,
    ub_fn : |_| 59.,
    thkthn : 1,
    ..DEFAULT
};
pub const KCNA2: ArmorProps = ArmorProps{
    q_fn: |_| 0.96,
    softshat : 1,
    ..KCNA1
};
pub const AHKC: ArmorProps = ArmorProps{
    q_fn: |_| 0.947,
    ..AVE1930
};
pub const BRWWIKC: ArmorProps = ArmorProps{
    q_fn: |_| 0.85,
    softshat : 2,
    thkthn : 2,
    ..DEFAULT
};
pub const BR1922KC: ArmorProps = ArmorProps{
    q_fn: |_| 0.9,
    ..BRWWIKC
};
pub const BRWWIICA: ArmorProps = ArmorProps{
    q_fn: |_| 0.928,
    ub_fn : |_| 70.,
    softshat : 1,
    thkthn : 1,
    ..DEFAULT
};
pub const TERNI: ArmorProps = ArmorProps{
    q_fn: |_| 0.98,
    ub_fn : |ta| {
        if ta < 6.2205 { 50. }
        else if ta > 10.433 { 70. }
        else {
            let face = 3.1102 + 0.004682 * (ta - 6.2205);
            (100. * (1. - (face / ta))).floor()
        }
    },
    softshat : 1,
    thkthn : 1,
    ..DEFAULT
};
pub const VH: ArmorProps = ArmorProps{
    q_fn: |_| 0.839,
    ..DEFAULT
};
pub const MNC: ArmorProps = ArmorProps{
    q_fn: |_| 0.881,
    ub_fn : |_| 18.,
    softshat : 1,
    cartwl : 1,
    ..DEFAULT
};
pub const BTC: ArmorProps = ArmorProps{
    q_fn: |_| 0.889,
    ub_fn : |_| 85.,
    qdam_const : (0., 0.85),
    thnchl_fn : |_| true,
    ..DEFAULT
};
pub const WWICLA: ArmorProps = ArmorProps{
    q_fn: |_| 0.889,
    ..DEFAULT
};
pub const WWIICLA: ArmorProps = ArmorProps{
    ub_fn : |_| 45.,
    ..AVE1930
};
pub const WWIICLA2: ArmorProps = ArmorProps{
    q_fn: |_| 1.025,
    ..WWIICLA
};
