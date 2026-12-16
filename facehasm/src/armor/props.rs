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
    "DEFAULT",
    "",
);
pub const AVE1898: ArmorProps = ArmorProps{
    q_fn: |_| 0.787,
    cartwl : 2,
    description: "'22-ALL OTHER KC 1898-1910 (IMPROVED ORIGINAL Ni-Cr KRUPP KC a/A AS USED BY MOST OTHER NATIONS--INCLUDES US BNC & PRE-1911 CKC)",
    ..DEFAULT
};
pub const AVE1911: ArmorProps = ArmorProps{
    description: "'23-ALL OTHER KC 1911-1921 (NOTICABLY IMPROVED KRUPP KC a/A, WITH SOME IMPROVED TOUGHNESS, BUT STILL NO 'SOFTSHAT=1' CAPABILITY)",
    q_fn: |_| 0.787,
    ..DEFAULT
};
pub const AVE1922: ArmorProps = ArmorProps{
    description: "'24-ALL OTHER KC 1922-1930 (FURTHER IMPROVED KC a/A; BUT STILL NO 'SOFTSHAT=1' CAPABILITY, TO MY KNOWLEDGE)",
    q_fn: |_| 0.787,
    ..DEFAULT
};
pub const AVE1930: ArmorProps = ArmorProps{
    description: "'25-MOST WWII DEFAULTS USED HERE. ALL OTHER POST-1930 KC (VERY IMPROVED NON-GERMAN KC a/A) (ALL ASSUMED TO BE 'SOFTSHAT=1' PLATES)  FRENCH WWII KC ARMOR MATCHES.",
    softshat:1,
    thkthn: 1,
    ..DEFAULT
};

pub const GRUSON: ArmorProps = ArmorProps{
    description: "'1-GRUSON CHILLED CAST IRON DOMES (VARIABLE FACE THICKNESS)",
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
    description: "'2-COMPOUND (67-75% WROUGHT IRON W/CIRCA 450 BRINELL STEEL FACE)",
    q_fn : |_| 0.575,
    qdam_const: (0., 0.45),
    ub_fn : |_| 70.,
    cmpnd: true,
    ..DEFAULT
};

pub const HARVEY_MS: ArmorProps = ArmorProps{
    description: "'3-HARVEY MILD STEEL (1-1.5-INCH HIGH-CARBON 600-700 BRINELL 'CEMENTED' FACE -- USING 1.25-INCH FACE HERE -- REST OF PLATE SOFT)",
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
    description: "'4-HARVEY NI-STEEL (STRONGER STEEL; SAME FACE)",
    q_fn : |ta| {
        0.724 * 0.982 * (qvelhmult(ta).powf(1. / 1.21))
    },
    ..HARVEY_MS
};
pub const KCAA1892: ArmorProps = ArmorProps{
    description: "'5-GERMAN 1892 KC a/A (ORIGINAL 35%-FACE KRUPP KC USING Ni-ONLY STEEL <9\" THICK ON A FEW SHIPS)",
    q_fn: |_| 0.632,
    ..DEFAULT
};
pub const KCAA1894: ArmorProps = ArmorProps{
    description: "'6-GERMAN 1894 KC a/A (ORIGINAL 35%-FACE KRUPP KC USING HOMOGENEOUS TEST PLATE #420 (\"Q420\") Cr-Ni STEEL; 1st MODERN ARMOR STEEL)",
    q_fn: |_| 0.712,
    ..DEFAULT
};
pub const KCAA1906: ArmorProps = ArmorProps{
    description: "'7-IMPROVED 1906 DREADNOUGHT-TYPE GERMAN KC a/A (TOUGH BACK LAYER, BUT TEMPERED FACE STILL TOO BRITTLE FOR BEST RESULTS) (OSTFRIESLAND PLATES)",
    q_fn: |_| 0.828,
    ..DEFAULT
};
pub const KCAA1911: ArmorProps = ArmorProps{
    description: "'8-POST-1910 THIN PLATE QUALITY IMPROVED MARKEDLY (BADEN PLATES)",
    q_fn: |ta|  if ta < 8.11 {0.877} else { 0.828 },
    ..DEFAULT
};
pub const KCNA1: ArmorProps = ArmorProps{
    description: "'9-GERMAN KC n/A (IMPROVED 1928 VERSION KRUPP KC FOR 'POCKET BATTLESHIP' TURRETS) (MEDIUM--41%--FACE THICKNESS & HIGHEST FACE HARDNESS)",
    q_fn: |_| 0.9,
    ub_fn : |_| 59.,
    thkthn : 1,
    ..DEFAULT
};
pub const KCNA2: ArmorProps = ArmorProps{
    description: "'10-GERMAN KC n/A (FINAL FURTHER-IMPROVED THICK-PLATE VERSION OF GERMAN KC n/A FOR SCHARNHORST & BISMARCK CL.) (NOW HAS 'SOFTSHAT=1' CAPABILITY)",
    q_fn: |_| 0.96,
    softshat : 1,
    ..KCNA1
};
pub const AHKC: ArmorProps = ArmorProps{
    description: "'11-1898-1918 AUSTRO-HUNGARIAN WITKOWITZ KC (IT ASSUMES 1911 SKODA 30.5-CM APC = KRUPP 30.5-CM L/3.4 APC) (BEST WWI FH ARMOR--FIRST WITH 'SOFTSHAT=1' CAPABILITY)",
    q_fn: |_| 0.947,
    ..AVE1930
};
pub const BRWWIKC: ArmorProps = ArmorProps{
    description: "'12-BRITISH WWI AVERAGE KC",
    q_fn: |_| 0.85,
    softshat : 2,
    thkthn : 2,
    ..DEFAULT
};
pub const BR1922KC: ArmorProps = ArmorProps{
    description: "'13-BRITISH AVERAGE KC USED IN HMS NELSON & RODNEY (IMPROVED WWI KC)",
    q_fn: |_| 0.9,
    ..BRWWIKC
};
pub const BRWWIICA: ArmorProps = ArmorProps{
    description: "'14-BRITISH WWII CA (THINNEST 25-30% FACE KC-TYPE ARMOR MADE AFTER 1930)",
    q_fn: |_| 0.928,
    ub_fn : |_| 70.,
    softshat : 1,
    thkthn : 1,
    ..DEFAULT
};
pub const TERNI: ArmorProps = ArmorProps{
    description: "'15-ITALIAN POST-1930 TERNI CEMENTED (VARIABLE FACE THICKNESS = BEST THICK KC-TYPE & NEAR-BEST THIN KC-TYPE)",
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
    description: "'16-JAP VICKERS HARDENED (BEST MASS-PRODUCED NON-CEMENTED FH ARMOR, BUT THE ONLY POST-1930 FH ARMOR THAT WASN'T 'SOFTSHAT=1'--KEPT 1910 BRITISH VICKERS KC (\"VC\") RECIPE)",
    q_fn: |_| 0.839,
    ..DEFAULT
};
pub const MNC: ArmorProps = ArmorProps{
    description: "'17-MIDVALE NON-CEMENTED (HEAVIEST--82%--FACE: 50% OF PLATE @ 490-BRINELL & 32% TRANSITION--FIRST US 'SOFTSHAT=1' CAPABILITY)",
    q_fn: |_| 0.881,
    ub_fn : |_| 18.,
    softshat : 1,
    cartwl : 1,
    ..DEFAULT
};
pub const BTC: ArmorProps = ArmorProps{
    description: "'18-BETHLEHEM THIN CHILL (KC-TYPE, BUT THINNEST CIRCA-15-20% FACE EVER USED)",
    q_fn: |_| 0.889,
    ub_fn : |_| 85.,
    qdam_const : (0., 0.85),
    thnchl_fn : |_| true,
    ..DEFAULT
};
pub const WWICLA: ArmorProps = ArmorProps{
    description: "'19-MOST WWI DEFAULTS USED HERE. AVERAGE OF ALL OTHER U.S. CLASS 'A' 1911-1930 (MOSTLY CARNEGIE KC ('CKC'; IMPROVED KRUPP KC a/A))",
    q_fn: |_| 0.889,
    ..DEFAULT
};
pub const WWIICLA: ArmorProps = ArmorProps{
    description: "'20-ORIGINAL U.S. WWII CLASS 'A' (THICKEST--55%--FACE FOR WWII FH ARMOR. BEST THIN PLATES, BUT FACE TOO THICK IN THICK PLATES)('SOFTSHAT=1' CAPABILITY)",
    ub_fn : |_| 45.,
    ..AVE1930
};
pub const WWIICLA2: ArmorProps = ArmorProps{
    description: "'21-IMPROVED U.S. WWII CLASS 'A' STARTING IN 1944 (MOST 6-TAPERED-TO-4\" TO 8\" PLATES)",
    q_fn: |_| 1.025,
    ..WWIICLA
};

pub fn get_armor_prop(name: &str) -> ArmorProps {
    match name {
        "DEFAULT" => DEFAULT,
        "AVE1898" => AVE1898,
        "AVE1911" => AVE1911,
        "AVE1922" => AVE1922,
        "AVE1930" => AVE1930,
        "GRUSON" => GRUSON,
        "COMPOUND" => COMPOUND,
        "HARVEY_MS" => HARVEY_MS,
        "HARVEY_NI" => HARVEY_NI,
        "KCAA1892" => KCAA1892,
        "KCAA1894" => KCAA1894,
        "KCAA1906" => KCAA1906,
        "KCAA1911" => KCAA1911,
        "KCNA1" => KCNA1,
        "KCNA2" => KCNA2,
        "AHKC" => AHKC,
        "BRWWIKC" => BRWWIKC,
        "BR1922KC" => BR1922KC,
        "BRWWIICA" => BRWWIICA,
        "TERNI" => TERNI,
        "VH" => VH,
        "MNC" => MNC,
        "BTC" => BTC,
        "WWICLA" => WWICLA,
        "WWIICLA" => WWIICLA,
        "WWIICLA2" => WWIICLA2,
        _ => DEFAULT,
    }
}

pub fn get_prop_names() -> [String;26]{
    [
        "DEFAULT".to_string(),
        "AVE1898".to_string(),
        "AVE1911".to_string(),
        "AVE1922".to_string(),
        "AVE1930".to_string(),
        "GRUSON".to_string(),
        "COMPOUND".to_string(),
        "HARVEY_MS".to_string(),
        "HARVEY_NI".to_string(),
        "KCAA1892".to_string(),
        "KCAA1894".to_string(),
        "KCAA1906".to_string(),
        "KCAA1911".to_string(),
        "KCNA1".to_string(),
        "KCNA2".to_string(),
        "AHKC".to_string(),
        "BRWWIKC".to_string(),
        "BR1922KC".to_string(),
        "BRWWIICA".to_string(),
        "TERNI".to_string(),
        "VH".to_string(),
        "MNC".to_string(),
        "BTC".to_string(),
        "WWICLA".to_string(),
        "WWIICLA".to_string(),
        "WWIICLA2".to_string(),
    ]
}
