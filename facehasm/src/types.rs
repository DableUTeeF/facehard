use serde::{Deserialize, Serialize};
use wasm_bindgen::prelude::wasm_bindgen;
use crate::dto;

#[derive(Copy, Clone,)]
pub struct ArmorProps {
    /*
    '* PARAMETERS FOR SELECTED ARMOR TYPE: *
''CARTWL'  --IF = '1', BRITTLE PLATE ALWAYS THROWS LARGE DISK ('CARTWHEEL' OR 'BACK SPALL') FROM BACK; IF = '2', HAPPENS ONLY AT HIGH OBLIQUITY
''CMPND'   --COMPOUND (STEEL-FACED WROUGHT IRON) ARMOR (FACE TOO SOFT TO SHATR MOST STEEL PROJ)
''SOFTSHAT'--EXTRA-TOUGH ARMOR THAT, IF = '1', ALWAYS SHATRS SOFT-CAPPED PROJ (MOST POST-WWI KC-TYPE ARMOR) OR, IF = '2', SAME, BUT FOR ALL WEAKER SOFT-CAPPED PROJ ('CARDONALD' < 2)
''THKTHN'  --FLAG FOR BOUNDARY OF THICK- & THIN-PLATE CALCULATIONS ('1'=LOW 0.35-CAL VALUE/DUCTILE ARMOR; '0'=HIGH 0.5-CAL VALUE/BRITTLE ARMOR)
''THNCHL'  --VERY THIN FACE LAYER W/REDUCED BREAKAGE ABILITY (ALL BETHLEHEM THIN CHILL & THICKER HARVEY PLATES)
''Q'       --PLATE'S RELATIVE STEEL QUALITY BASED ON U.S. NAVY WWII ARMOR STEELS AS 1.00 STANDARD (LARGER=BETTER)
''QDAM'    --PLATE'S RELATIVE PROJ DAMAGE ABILITY (ONLY RARELY DIFFERENT FROM 'Q')
''UB'      --AVERAGE FRACTIONAL THICKNESS OF PLATE'S UNHARDENED BACK LAYER (THINNER MEANS MORE SCALING EFFECTS) (65% USED BY ORIGINAL KRUPP KC)
'              ('UB' FOR GRUSON, HARVEY, & ITALIAN TERNI CEMENTED ARMORS VARIES -- SET BY SUBRTN 'FACECALC')

'NOTE: NON-CEMENTED MNC & VH HAD EXTRA-HIGH 55% CARBON CONTENT TO RAISE THICK DECREMENTAL FACE TO MAXIMUM HARDNESS AT & JUST BEHIND SURFACE (CIRCA-490-525 BRINELL)

' ** PASSED PARAMETER "ARMOR" = GLOBAL "ARMR" SELECTION VALUE **
     */
    pub harveyize: bool,
    pub q_fn: fn(f64) -> f64,
    pub cartwl: i32,
    pub cmpnd: bool,  // compound
    pub softshat: i32,
    pub thkthn: i32,
    pub thnchl_fn: fn(f64) -> bool,
    pub ub_fn: fn(f64) -> f64,
    pub qdam_const: (f64, f64),
    pub description: &'static str,
    pub nation: &'static str,
}

impl Default for ArmorProps {
    fn default() -> Self {
        Self{
            harveyize: false,
            q_fn: |_| 0.,
            cartwl: 0,
            cmpnd: false,
            softshat: 0,
            thkthn: 0,
            thnchl_fn: |_| false,
            ub_fn: |_| 0.,
            qdam_const: (1., 0.),
            description: "",
            nation: "",
        }
    }
}

impl ArmorProps {
    pub const fn new(
        harveyize: bool,
        q_fn: fn(f64) -> f64,
        cartwl: i32,
        cmpnd: bool,
        softshat: i32,
        thkthn: i32,
        thnchl_fn: fn(f64) -> bool,
        ub_fn: fn(f64) -> f64,
        qdam_const: (f64, f64),
        description: &'static str,
        nation: &'static str,
    ) -> Self {
        Self {
            harveyize,
            q_fn,
            cartwl,
            cmpnd,
            softshat,
            thkthn,
            thnchl_fn,
            ub_fn,
            qdam_const,
            description,
            nation,
        }
    }
    pub fn from_dto(dt: dto::ArmorProps) -> Self {
        Self {
            harveyize: dt.harveyize,
            cartwl: dt.cartwl,
            cmpnd: dt.cmpnd,
            softshat: dt.softshat,
            thkthn: dt.thkthn,
            ..Default::default()
        }
    }
    pub fn to_dto(self) -> dto::ArmorProps{
        dto::ArmorProps {
            harveyize: self.harveyize,
            cartwl: self.cartwl,
            cmpnd: self.cmpnd,
            softshat: self.softshat,
            thkthn: self.thkthn,
            description: self.description.to_string(),
            nation: self.nation.to_string(),
        }
    }
}

#[derive(Default, Copy, Clone)]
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
    pub description: &'static str,
    pub nation: &'static str,
}
impl PartialEq for ProjectileProps {
    fn eq(&self, other: &Self) -> bool {
        self.plim==other.plim &&
        self.pdam==other.pdam &&
        self.shatres==other.shatres &&
        self.apcap==other.apcap &&
        self.critagl==other.critagl &&
        self.nsdamagl==other.nsdamagl &&
        self.bend==other.bend &&
        self.cardonald==other.cardonald &&
        self.ltcase==other.ltcase &&
        self.ald==other.ald &&
        self.bld==other.bld &&
        self.cld==other.cld &&
        self.aed==other.aed &&
        self.bed==other.bed &&
        self.ced==other.ced &&
        self.braak==other.braak &&
        self.braik==other.braik &&
        self.caphd==other.caphd
    }
}

// impl Default for ProjectileProps {
//     fn default() -> Self {
//         Self::new(
//             1.0, 1.0, 0, 0, 0.0, 0.0, 0, 0, 0,
//             0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0, 0,
//             ""
//         )
//     }
// }
impl ProjectileProps {
    pub fn from_dto(dt: dto::ProjectileProps) -> Self {
        Self {
            plim:dt.plim,
            pdam:dt.pdam,
            shatres:dt.shatres,
            apcap:dt.apcap,
            critagl:dt.critagl,
            nsdamagl:dt.nsdamagl,
            bend:dt.bend,
            cardonald:dt.cardonald,
            ltcase:dt.ltcase,
            ald:dt.ald,
            bld:dt.bld,
            cld:dt.cld,
            aed:dt.aed,
            bed:dt.bed,
            ced:dt.ced,
            braak:dt.braak,
            braik:dt.braik,
            caphd:dt.caphd,
            description: "",
            nation: "",
        }
    }
    pub fn to_dto(self) -> dto::ProjectileProps{
        dto::ProjectileProps{
            plim:self.plim,
            pdam:self.pdam,
            shatres:self.shatres,
            apcap:self.apcap,
            critagl:self.critagl,
            nsdamagl:self.nsdamagl,
            bend:self.bend,
            cardonald:self.cardonald,
            ltcase:self.ltcase,
            ald:self.ald,
            bld:self.bld,
            cld:self.cld,
            aed:self.aed,
            bed:self.bed,
            ced:self.ced,
            braak:self.braak,
            braik:self.braik,
            caphd:self.caphd,
            description:self.description.to_string(),
            nation:self.nation.to_string(),
        }
    }
    pub const fn new(
        plim:f64,
        pdam:f64,
        shatres:i32,
        apcap:i32,
        critagl:f64,
        nsdamagl:f64,
        bend:i32,
        cardonald:i32,
        ltcase:i32,
        ald:f64,
        bld:f64,
        cld:f64,
        aed:f64,
        bed:f64,
        ced:f64,
        braak:i32,
        caphd:i32,
        description: &'static str,
        nation: &'static str,
    ) -> Self {
        Self {
            plim,
            pdam,
            shatres,
            apcap,
            critagl,
            nsdamagl,
            bend,
            cardonald,
            ltcase,
            ald,
            bld,
            cld,
            aed,
            bed,
            ced,
            braak,
            braik:braak,
            caphd,
            description,
            nation,
        }
    }
    pub const fn evolve(
        self,
        plim: Option<f64>,
        pdam: Option<f64>,
        shatres: Option<i32>,
        apcap: Option<i32>,
        critagl: Option<f64>,
        nsdamagl: Option<f64>,
        bend: Option<i32>,
        cardonald: Option<i32>,
        ltcase: Option<i32>,
        ald: Option<f64>,
        bld: Option<f64>,
        cld: Option<f64>,
        aed: Option<f64>,
        bed: Option<f64>,
        ced: Option<f64>,
        braak: Option<i32>,
        braik: Option<i32>,
        caphd: Option<i32>,
        description: Option<&'static str>,
        nation: Option<&'static str>,
    ) -> Self {
        Self {
            plim: match plim {
                Some(v) => v,
                None => self.plim,
            },
            pdam: match pdam {
                Some(v) => v,
                None => self.pdam,
            },
            shatres: match shatres {
                Some(v) => v,
                None => self.shatres,
            },
            apcap: match apcap {
                Some(v) => v,
                None => self.apcap,
            },
            critagl: match critagl {
                Some(v) => v,
                None => self.critagl,
            },
            nsdamagl: match nsdamagl {
                Some(v) => v,
                None => self.nsdamagl,
            },
            bend: match bend {
                Some(v) => v,
                None => self.bend,
            },
            cardonald: match cardonald {
                Some(v) => v,
                None => self.cardonald,
            },
            ltcase: match ltcase {
                Some(v) => v,
                None => self.ltcase,
            },
            ald: match ald {
                Some(v) => v,
                None => self.ald,
            },
            bld: match bld {
                Some(v) => v,
                None => self.bld,
            },
            cld: match cld {
                Some(v) => v,
                None => self.cld,
            },
            aed: match aed {
                Some(v) => v,
                None => self.aed,
            },
            bed: match bed {
                Some(v) => v,
                None => self.bed,
            },
            ced: match ced {
                Some(v) => v,
                None => self.ced,
            },
            braak: match braak {
                Some(v) => v,
                None => self.braak,
            },
            braik: match braik {
                Some(v) => v,
                None => self.braik,
            },
            caphd: match caphd {
                Some(v) => v,
                None => self.caphd,
            },
            description: match description {
                Some(v) => v,
                None => self.description,
            },
            nation: match nation {
                Some(v) => v,
                None => self.nation,
            },
        }
    }
}

#[derive(Default, Copy, Clone, )]
pub struct Armor {
    pub props: ArmorProps,
    pub ta: f64,
    pub tp: f64,
    pub td: f64,
    pub q: f64,
    pub ub: f64,
    pub qdam: f64,
    pub thnchl: bool,
    pub tpcal: f64,
    pub teff: f64,
    pub thin: f64,
    pub truthin: f64,
    pub softqpmax: f64,
    pub bkeff: f64,
}

impl Armor{
    pub fn new(
        props: ArmorProps,
        ta: f64,
        d: f64,
    ) -> Self {
        // todo: FaceHard80/FH80MAIN.BAS:292
        let q = (props.q_fn)(ta);
        let tp = ta * q;
        let tpcal = tp / d;
        let qdam = (q * props.qdam_const.0) + props.qdam_const.1;
        let mut thin = 0.55;
        if props.thkthn == 1 {
            thin = 0.35;
        } else if props.thkthn == 2 {
            thin = 0.45;
        }
        let truthin = thin - 0.1;
        Self{
            ta,
            tp,
            q,
            ub: (props.ub_fn)(ta),
            qdam,
            thnchl: (props.thnchl_fn)(ta),
            tpcal,
            td: ta * qdam,
            teff: tpcal,  // todo: FaceHard80/FH80MAIN.BAS:434
            thin,
            truthin,
            softqpmax: if ta > 8.0 { 0.95 } else {1.},
            props,
            ..Self::default()
        }
    }
    pub fn from_dto(dt: dto::Armor) -> Self {
        Self {
            props: ArmorProps::from_dto(dt.props),
            ta: dt.ta,
            q: dt.q,
            ub: dt.ub,
            qdam: dt.qdam,
            thnchl: dt.thnchl,
            tpcal: dt.tpcal,
            td: dt.td,
            teff: dt.teff,
            thin: dt.thin,
            truthin: dt.truthin,
            softqpmax: dt.softqpmax,
            ..Default::default()
        }
    }
    pub fn to_dto(self) -> dto::Armor{
        dto::Armor {
            props: ArmorProps::to_dto(self.props),
            ta: self.ta,
            q: self.q,
            ub: self.ub,
            qdam: self.qdam,
            thnchl: self.thnchl,
            tpcal: self.tpcal,
            td: self.td,
            teff: self.teff,
            thin: self.thin,
            truthin: self.truthin,
            softqpmax: self.softqpmax,
        }
    }
}

#[derive(Default, Copy, Clone)]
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
    pub drag_profile: &'static str,
    pub description: &'static str,
    pub ship: &'static str,
    pub nation: &'static str,
}
impl Projectile{
    pub fn new(
        props: ProjectileProps,
        d: f64,
        wt: f64,
        wb: Option<f64>,
    ) -> Self {
        // todo: FaceHard80/FH80MAIN.BAS:434
        Self {
            hard: props.apcap,
            caphdrmv: false,
            caphdloss: 0.,
            wt,
            wb: wb.unwrap_or(wt*0.95),
            wtsave: wt,
            wbsave: wb.unwrap_or(wt*0.95),
            wchwt: 0.,
            wwt: 0.,
            props,
            d,
            den: (wt / (d * d * d)).powf(0.2),
            drag_profile: "GAVRE",
            ..Self::default()
        }
    }
    pub fn from_dto(dt: dto::Projectile) -> Self {
        Self{
            props: ProjectileProps::from_dto(dt.props),
            d:dt.d,
            hard:dt.hard,
            caphdrmv:dt.caphdrmv,
            caphdloss:dt.caphdloss,
            wt:dt.wt,
            wb:dt.wb,
            wtsave:dt.wtsave,
            wbsave:dt.wbsave,
            wchwt:dt.wchwt,
            wwt:dt.wwt,
            wrmv:dt.wrmv,
            bend:dt.bend,
            den:dt.den,
            lcmod:dt.lcmod,
            shatmult:dt.shatmult,
            ndap:dt.ndap,
            muzzle_velocity:dt.muzzle_velocity,
            form_factor:dt.form_factor,
            description: "",
            drag_profile: "",
            ship: "",
            nation: "",
        }
    }
    pub fn to_dto(self) -> dto::Projectile {
        dto::Projectile{
            props: ProjectileProps::to_dto(self.props),
            d:self.d,
            hard:self.hard,
            caphdrmv:self.caphdrmv,
            caphdloss:self.caphdloss,
            wt:self.wt,
            wb:self.wb,
            wtsave:self.wtsave,
            wbsave:self.wbsave,
            wchwt:self.wchwt,
            wwt:self.wwt,
            wrmv:self.wrmv,
            bend:self.bend,
            den:self.den,
            lcmod:self.lcmod,
            shatmult:self.shatmult,
            ndap:self.ndap,
            muzzle_velocity:self.muzzle_velocity,
            form_factor:self.form_factor,
            drag_profile:self.drag_profile.to_string(),
            description:self.description.to_string(),
            ship:self.ship.to_string(),
            nation:self.nation.to_string(),
        }
    }
}

pub struct DragTableConst {
    pub name: &'static str,
    pub data: &'static[[f64;2]],
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Copy, Deserialize, Serialize )]
pub struct Vec2D {
    pub m: f64,
    pub k: f64,
}

#[wasm_bindgen(getter_with_clone)]
#[derive(Default, Clone, Deserialize, Serialize )]
pub struct DragTable {
    pub name: String,
    pub data: Vec<Vec2D>,
}

impl DragTable {
    pub fn parse_const(dt_const: DragTableConst) -> Self {
        let mut data: Vec<Vec2D> = vec![];
        for i in 0..=dt_const.data.len() - 1 {
            data.push(Vec2D { m: dt_const.data[i][0], k: dt_const.data[i][1] })
        }
        Self {
            name: dt_const.name.to_string(),
            data
        }
    }

    pub fn get_kd(self, mach: f64) -> f64 {
        if self.data.len() == 0 {
            return 0.0;
        }
        if mach <= self.data[0].m {
            return self.data[0].k;
        }
        if mach >= self.data.last().unwrap().m {
            return self.data.last().unwrap().k;
        }

        // Linear interpolation
        for i in 0..=self.data.len() - 1 {
            let m1k1 = self.data[i];
            let m2k2 = self.data[i + 1];
            if m1k1.m <= mach && mach <= m2k2.m {
                return m1k1.k + (mach - m1k1.m) * (m2k2.k - m1k1.k) / (m2k2.m - m1k1.m);
            }
        }
        self.data.last().unwrap().k
    }
}
