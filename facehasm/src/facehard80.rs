use wasm_bindgen::prelude::*;
use crate::calculations::{calc_m_mshat, calc_sc, shatter_logic};
use crate::constants::{DEG_TO_RAD, VDFBRK, M, MS};

#[derive(Default)]
pub struct ArmorProps{
    pub harveyize: bool,
    pub q: f64,
    pub ub: f64,
    pub cartwl: i32,
    pub cmpnd: i32,
    pub softshat: i32,
    pub thkthn: i32,
    pub thnchl: i32,
}

impl ArmorProps {
    pub fn new(harveyize: bool, q: f64, ub: f64, cartwl: i32, cmpnd: i32, softshat: i32, thkthn: i32, thnchl: i32) -> Self{
        Self{
            harveyize,
            q,
            ub,
            cartwl,
            cmpnd,
            softshat,
            thkthn,
            thnchl,
        }
    }
}

#[derive(Default)]
pub struct Armor{
    pub props: ArmorProps
}

//#[wasm_bindgen]
#[derive(Default)]
pub struct FaceHard80 {
    pub nation: i32,
    pub proj: i32,
    pub armr: Armor,
    pub sc: f64,
    pub d: f64,
    pub pentp: i32,
    pub q: f64,
    pub qdam: f64,
    pub ub: f64,  // AVERAGE FRACTIONAL THICKNESS OF PLATE'S UNHARDENED BACK LAYER. In percent so why not use 0.65 or something is beyond me.
    pub cartwl: i32,
    pub cmpnd: i32,
    pub softshat: i32,
    pub thnchl: i32,
    pub ta: f64,
    pub tpcal: f64,
    pub thin: f64,
    pub truthin: f64,
    pub td: f64,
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
    pub normplugwt: f64,
    pub deltaplugwt: f64,
    pub totplugwt: f64,
    pub apcap: i32,
    pub ltcase: i32,
    pub plim: f64,
    pub pdam: f64,
    pub ald: f64,
    pub bld: f64,
    pub cld: f64,
    pub aed: i32,
    pub bed: i32,
    pub ced: i32,
    pub brk: i32,
    pub nsbrk: i32,
    pub bdydm: i32,
    pub bend: i32,
    pub wt: f64,
    pub wb: f64,
    pub vhshat: f64,
    pub penflg: i32,
    pub vldam: f64,
    pub vhdam: f64,
    pub vhol: f64,
    pub vebl: f64,
    pub thkthn: i32,
    pub vr: f64,
    pub vrpr: f64,
    pub vrshatns: f64,
    pub shatres: i32,
    pub critagl: f64,
    pub nsdamagl: f64,
    pub braak: i32,
    pub vdfusedpr: f64,
    pub shatvdfpr: f64,
    pub nsshat: i32,
    pub hard: i32,
    pub ob45: f64,
    pub sncsmax: f64,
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
    pub softqpmax: f64,
    pub vltruwk: f64,
    pub swapflg: i32,
    pub teff: f64,
    pub mo: f64,
    pub mshat: f64,
    pub caphd: f64,
    pub caphdrmv: f64,
    pub caphdloss: f64,
    pub cardonald: i32,
}

impl FaceHard80 {
    pub fn default() -> Self {
        Self {
            q: 1.0,
            qdam: 1.0,
            ub: 65.,
            apcap: 2,
            plim: 1.0,
            pdam: 1.0,
            aed: -1,
            bed: -1,
            ced: -1,
            vrpr: -1.0,
            vdfusedpr: 0.1,
            shatvdfpr: 0.2,
            sncsmax: 0.5,
            maxdiff: 20.0,
            vdfbrk: VDFBRK,
            obcrit: -1.0,
            vscheck: -1.0,
            polmod: 1.0,
            poimod: 1.0,
            pnl: 1.0,
            pni: 1.0,
            pnlpr: 1.0,
            pnlshat: 1.0,
            pshmax: 1.0,
            softqpmax: 1.0,
            mo: 1.0,
            mshat: 1.0,
            ..Default::default()
        }
    }

    pub fn set_armor(&mut self, thickness: f64, hardness: f64, harveyize: bool) {

    }

    pub fn calculate(&mut self){
        self.obrad = self.ob * DEG_TO_RAD;
        self.sc = calc_sc(self.ub, self.d, self.armr.props.harveyize);

        //  FH80MAIN.BAS lines 440+ (Shatter/Deflection Init)
        self.sncsmax = 0.5;  //  Approx for sin(45)*cos(45)

        // Cap head loss logic for capped Jap Type 88/91/1 proj
        if self.caphd == 2.0 && self.caphdrmv == 1.0{
            self.caphdloss = 0.045;
            if self.ob >= 45.0 {
                self.caphdloss = self.caphdloss * (2. * (self.ob - 45.0) * DEG_TO_RAD).cos().powf(2.);
            }
        }
        else {
            self.caphdloss = 0.0
        }
        (self.mo, self.mshat) = calc_m_mshat(self.ob, &M, &MS);

        //  FH80MAIN.BAS lines 500+ (Shatter Determination)
        (self.shat, self.nsshat) = shatter_logic(self.hard, self.ob, self.softshat, self.ta, self.d, self.caphd, self.nsdamagl, self.vs, self.obrad, self.cardonald)

    }
}