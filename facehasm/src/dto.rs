use serde::{Deserialize, Serialize};
use serde_json;
use wasm_bindgen::prelude::*;

pub struct Container {}
impl<'a> Container{
    pub fn parse_armor_props(meta_block: &'a [u8]) -> Result<ArmorProps, String> {
        serde_json::from_slice(meta_block).map_err(|e| format!("wot meta: {e}"))
    }
    pub fn parse_proj_props(meta_block: &'a [u8]) -> Result<ProjectileProps, String> {
        serde_json::from_slice(meta_block).map_err(|e| format!("wot meta: {e}"))
    }
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize )]
pub struct ArmorProps {
    pub harveyize: bool,
    pub cartwl: i32,
    pub cmpnd: bool,  // compound
    pub softshat: i32,
    pub thkthn: i32,
    pub description: String,
    pub nation: String,
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize)]
pub struct ProjectileProps {
    pub plim:f64,
    pub pdam:f64,
    pub shatres:i32,
    pub apcap:i32,
    pub critagl:f64,
    pub nsdamagl:f64,
    pub bend:i32,
    pub cardonald:i32,
    pub ltcase:i32,
    pub ald:f64,
    pub bld:f64,
    pub cld:f64,
    pub aed:f64,
    pub bed:f64,
    pub ced:f64,
    pub braak:i32,
    pub braik:i32,
    pub caphd:i32,
    pub description: String,
    pub nation: String,
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize )]
pub struct Armor {
    pub props: ArmorProps,
    pub ta: f64,
    pub q: f64,
    pub ub: f64,
    pub qdam: f64,
    pub thnchl: bool,
    pub tpcal: f64,
    pub td: f64,
    pub teff: f64,
    pub thin: f64,
    pub truthin: f64,
    pub softqpmax: f64,
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize )]
pub struct Projectile {
    pub props: ProjectileProps,
    pub d: f64,
    pub hard: i32,
    pub bend: i32,
    pub caphdrmv: bool,
    pub caphdloss: f64,
    pub wt: f64,
    pub wb: f64,
    pub wtsave: f64,
    pub wbsave: f64,
    pub wchwt: f64,
    pub wwt: f64,
    pub wrmv: bool,
    pub den: f64,
    pub lcmod: f64,
    pub shatmult: f64,
    pub ndap: f64,
    pub muzzle_velocity: f64,
    pub form_factor: f64,
    pub description: String,
    pub ship: String,
    pub nation: String,
    pub drag_profile: String,
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize )]
pub struct FaceHard80 {
    pub nation: i32,
    pub proj: Projectile,
    pub armr: Armor,
    pub sc: f64,
    pub pentp: i32,
    pub shat: i32,
    pub cart: i32,
    pub vs: f64,
    pub ob: f64,
    pub obrad: f64,
    pub ex: f64,
    pub exrad: f64,
    pub vlmt: f64,
    pub vlshat: f64,
    pub vltru: f64,
    pub vitru: f64,
    pub vhtru: f64,
    pub normplugwt: f64,
    pub deltaplugwt: f64,
    pub totplugwt: f64,
    pub brk: i32,
    pub nsbrk: i32,
    pub bdydm: i32,
    pub vhshat: f64,
    pub penflg: i32,
    pub vldam: f64,
    pub vhdam: f64,
    pub vhol: f64,
    pub vebl: f64,
    pub vr: f64,
    pub vrpr: f64,
    pub vrshatns: f64,
    pub vdfusedpr: f64,
    pub shatvdfpr: f64,
    pub nsshat: i32,
    pub ob45: f64,
    pub vlexrev: f64,
    pub vhexrev: f64,
    pub maxdiff: f64,
    pub tothnflg: i32,
    pub crvflag: i32,
    pub crvrl: i32,
    pub vnoshatmax: f64,
    pub vdfstd: f64,
    pub vdfused: f64,
    pub vdfbnd: f64,
    pub vdfbrk: f64,
    pub vlnd: f64,
    pub vhnd: f64,
    pub vhshatmax: f64,
    pub vlshatmax: f64,
    pub shatvdf: f64,
    pub obcrit: f64,
    pub vscrit: f64,
    pub vscheck: f64,
    pub polmod: f64,
    pub poimod: f64,
    pub penconst: f64,
    pub pnl: f64,
    pub pni: f64,
    pub pnlpr: f64,
    pub pnlshat: f64,
    pub pshmax: f64,
    pub vltruwk: f64,
    pub swapflg: i32,
    pub mo: f64,
    pub mshat: f64,
    pub crtapr: f64,
    pub obdf: f64,
    pub caprmv: bool,
    pub shatprt: i32,
    pub skipshtr: i32,
    pub curv: bool,
    pub vnplug: f64,
    pub vdplug: f64,
    pub hf: i32,
    pub vschkflg: i32,
    pub bkeff: i32,
    pub vrat: f64,
    pub vratmin: f64,
    pub vratvel: f64,
    pub sncsmax: f64,
    pub ob45calc: f64,
    pub obrk: f64,
    pub shtrsflg: bool,
}

#[wasm_bindgen]
#[derive(Default, Copy, Clone, Deserialize, Serialize )]
pub struct RangePenetration{
    pub range: f64,
    pub penetration: f64,
    pub vs: f64,
    pub ob: f64,
}
