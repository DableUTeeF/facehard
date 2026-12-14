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
        }
    }
}

#[derive(Default)]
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
    pub caphd:i32,
    pub description: &'static str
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
        description: &'static str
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
            caphd,
            description,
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
        caphd: Option<i32>,
        description: Option<&'static str>,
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
            caphd: match caphd {
                Some(v) => v,
                None => self.caphd,
            },
            description: match description {
                Some(v) => v,
                None => self.description,
            },
        }
    }
}

#[derive(Default)]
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
    pub thkthin: f64,
    pub thin: f64,
    pub truthin: f64,
    pub softqpmax: f64,
}

impl Armor{
    pub fn new(
        props: ArmorProps,
        ta: f64,
        d: f64,
    ) -> Self {
        // todo: FaceHard80/FH80MAIN.BAS:434
        let q = (props.q_fn)(ta);
        let tpcal = ta * q / d;
        let qdam = (q * props.qdam_const.0) + props.qdam_const.1;
        let mut thkthin = 0.55;
        if props.thkthn == 1 {
            thkthin = 0.35;
        } else if props.thkthn == 2 {
            thkthin = 0.45;
        }

        Self{
            ta,
            q,
            ub: (props.ub_fn)(ta),
            qdam,
            thnchl: (props.thnchl_fn)(ta),
            tpcal,
            td: ta * qdam,
            teff: tpcal,  // todo: FaceHard80/FH80MAIN.BAS:434
            thkthin,
            thin: thkthin,
            truthin: thkthin - 0.1,
            softqpmax: if ta > 8.0 { 0.95 } else {1.},
            props,
            ..Self::default()
        }
    }
}

#[derive(Default)]
pub struct Projectile {
    pub props: ProjectileProps,
    pub d: f64,
    pub hard: i32,
    pub caphdrmv: i32,
    pub caphdloss: f64,
    pub wt: f64,
    pub wb: f64,
    pub wtsave: f64,
    pub wbsave: f64,
    pub wchwt: f64,
    pub wwt: f64,

}
impl Projectile{
    pub fn new(
        props: ProjectileProps,
        d: f64,
        wt: f64,
        wb: Option<f64>,
    ) -> Self {
        // todo: FaceHard80/FH80MAIN.BAS:292
        Self {
            hard: props.apcap,
            caphdrmv: 0,
            caphdloss: 0.,
            wt,
            wb: wb.unwrap_or(wt*0.95),
            wtsave: wt,
            wbsave: wb.unwrap_or(wt*0.95),
            wchwt: 0.,
            wwt: 0.,
            props,
            d,
            ..Self::default()
        }
    }
}

#[derive(Default, Clone)]
pub struct DragTable {
    pub name: &'static str,
    pub data: &'static[[f64;2]],
}
impl DragTable {
    pub fn get_kd(self, mach: f64) -> f64 {
        if self.data.len() == 0 {
            return 0.0;
        }
        if mach <= self.data[0][0] {
            return self.data[0][1];
        }
        if mach >= self.data.last().unwrap()[0] {
            return self.data.last().unwrap()[1];
        }

        // Linear interpolation
        for i in 0..=self.data.len() - 1 {
            let m1k1 = self.data[i];
            let m2k2 = self.data[i + 1];
            if m1k1[0] <= mach && mach <= m2k2[0] {
                return m1k1[1] + (mach - m1k1[0]) * (m2k2[1] - m1k1[1]) / (m2k2[0] - m1k1[0]);
            }
        }
        self.data.last().unwrap()[1]
    }
}
