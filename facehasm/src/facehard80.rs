use crate::calculations::{calc_m_mshat, calc_sc, calc_vdf, damage_logic, deflection_logic, modify_vdf, plug_calc, post_impact_calc, promod_calc, shatter_logic, shtrmult_select};
use crate::constants::{DEG_TO_RAD, VDFBRK, M, MS, VXP};
use crate::dto;
use crate::types::{Armor, Projectile};

#[derive(Default)]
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
}

impl FaceHard80 {
    pub fn default() -> Self {
        Self {
            vrpr: -1.0,
            vdfusedpr: 0.1,
            shatvdfpr: 0.2,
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
            mo: 1.0,
            mshat: 1.0,
            ..Default::default()
        }
    }

    pub fn from_dto(dt: dto::FaceHard80) -> Self{
        Self{
            nation: dt.nation,
            proj: Projectile::from_dto(dt.proj),
            armr: Armor::from_dto(dt.armr),
            sc:dt.sc,
            pentp:dt.pentp,
            shat:dt.shat,
            cart:dt.cart,
            vs:dt.vs,
            ob:dt.ob,
            obrad:dt.obrad,
            ex:dt.ex,
            exrad:dt.exrad,
            vlmt:dt.vlmt,
            vlshat:dt.vlshat,
            vltru:dt.vltru,
            vitru:dt.vitru,
            vhtru:dt.vhtru,
            normplugwt:dt.normplugwt,
            deltaplugwt:dt.deltaplugwt,
            totplugwt:dt.totplugwt,
            brk:dt.brk,
            nsbrk:dt.nsbrk,
            bdydm:dt.bdydm,
            vhshat:dt.vhshat,
            penflg:dt.penflg,
            vldam:dt.vldam,
            vhdam:dt.vhdam,
            vhol:dt.vhol,
            vebl:dt.vebl,
            vr:dt.vr,
            vrpr:dt.vrpr,
            vrshatns:dt.vrshatns,
            vdfusedpr:dt.vdfusedpr,
            shatvdfpr:dt.shatvdfpr,
            nsshat:dt.nsshat,
            ob45:dt.ob45,
            vlexrev:dt.vlexrev,
            vhexrev:dt.vhexrev,
            maxdiff:dt.maxdiff,
            tothnflg:dt.tothnflg,
            crvflag:dt.crvflag,
            crvrl:dt.crvrl,
            vnoshatmax:dt.vnoshatmax,
            vdfstd:dt.vdfstd,
            vdfused:dt.vdfused,
            vdfbnd:dt.vdfbnd,
            vdfbrk:dt.vdfbrk,
            vlnd:dt.vlnd,
            vhnd:dt.vhnd,
            vhshatmax:dt.vhshatmax,
            vlshatmax:dt.vlshatmax,
            shatvdf:dt.shatvdf,
            obcrit:dt.obcrit,
            vscrit:dt.vscrit,
            vscheck:dt.vscheck,
            polmod:dt.polmod,
            poimod:dt.poimod,
            penconst:dt.penconst,
            pnl:dt.pnl,
            pni:dt.pni,
            pnlpr:dt.pnlpr,
            pnlshat:dt.pnlshat,
            pshmax:dt.pshmax,
            vltruwk:dt.vltruwk,
            swapflg:dt.swapflg,
            mo:dt.mo,
            mshat:dt.mshat,
            crtapr:dt.crtapr,
            obdf:dt.obdf,
        }
    }
    pub fn to_dto(self) -> dto::FaceHard80{
        dto::FaceHard80{
            nation: self.nation,
            proj: Projectile::to_dto(self.proj),
            armr: Armor::to_dto(self.armr),
            sc:self.sc,
            pentp:self.pentp,
            shat:self.shat,
            cart:self.cart,
            vs:self.vs,
            ob:self.ob,
            obrad:self.obrad,
            ex:self.ex,
            exrad:self.exrad,
            vlmt:self.vlmt,
            vlshat:self.vlshat,
            vltru:self.vltru,
            vitru:self.vitru,
            vhtru:self.vhtru,
            normplugwt:self.normplugwt,
            deltaplugwt:self.deltaplugwt,
            totplugwt:self.totplugwt,
            brk:self.brk,
            nsbrk:self.nsbrk,
            bdydm:self.bdydm,
            vhshat:self.vhshat,
            penflg:self.penflg,
            vldam:self.vldam,
            vhdam:self.vhdam,
            vhol:self.vhol,
            vebl:self.vebl,
            vr:self.vr,
            vrpr:self.vrpr,
            vrshatns:self.vrshatns,
            vdfusedpr:self.vdfusedpr,
            shatvdfpr:self.shatvdfpr,
            nsshat:self.nsshat,
            ob45:self.ob45,
            vlexrev:self.vlexrev,
            vhexrev:self.vhexrev,
            maxdiff:self.maxdiff,
            tothnflg:self.tothnflg,
            crvflag:self.crvflag,
            crvrl:self.crvrl,
            vnoshatmax:self.vnoshatmax,
            vdfstd:self.vdfstd,
            vdfused:self.vdfused,
            vdfbnd:self.vdfbnd,
            vdfbrk:self.vdfbrk,
            vlnd:self.vlnd,
            vhnd:self.vhnd,
            vhshatmax:self.vhshatmax,
            vlshatmax:self.vlshatmax,
            shatvdf:self.shatvdf,
            obcrit:self.obcrit,
            vscrit:self.vscrit,
            vscheck:self.vscheck,
            polmod:self.polmod,
            poimod:self.poimod,
            penconst:self.penconst,
            pnl:self.pnl,
            pni:self.pni,
            pnlpr:self.pnlpr,
            pnlshat:self.pnlshat,
            pshmax:self.pshmax,
            vltruwk:self.vltruwk,
            swapflg:self.swapflg,
            mo:self.mo,
            mshat:self.mshat,
            crtapr:self.crtapr,
            obdf:self.obdf,
        }
    }

    pub fn set_armor(&mut self, armr: Armor) {
        self.armr = armr;
    }
    pub fn set_projectile(&mut self, proj: Projectile) {
        self.proj = proj;
    }

    pub fn calculate(&mut self) -> f64 {
        //  Exact calculation sequence from FH80MAIN.BAS version 8.0
        self.obrad = self.ob * DEG_TO_RAD;
        self.sc = calc_sc(self.armr.ub, self.proj.d, self.armr.props.harveyize);

        // todo FH80MAIN.BAS lines 440+ (Shatter/Deflection Init)

        //  Cap head loss logic for capped Jap Type 88/91/1 proj
        if self.proj.props.caphd == 2 && self.proj.caphdrmv == 1 {
            self.proj.caphdloss = 0.045;
            if self.ob >= 45.0 {
                self.proj.caphdloss = self.proj.caphdloss * (2.0 * (self.ob - 45.0) * DEG_TO_RAD).cos().powi(2);
            }
        } else {
            self.proj.caphdloss = 0.0;
        }
        (self.mo, self.mshat) = calc_m_mshat(self.ob, &M, &MS);

        //  FH80MAIN.BAS lines 500+ (Shatter Determination)
        (self.shat, self.nsshat) = shatter_logic(
            self.proj.hard,
            self.ob,
            self.armr.props.softshat,
            self.armr.ta,
            self.proj.d,
            self.proj.props.caphd,
            self.proj.props.nsdamagl,
            self.vs,
            self.obrad,
            self.proj.props.cardonald,
        );

        if self.shat == 1 {
            self.cart = 0;
        } else {
            self.cart = self.armr.props.cartwl;
        }

        //  FH80MAIN.BAS lines 650+ (Penetration Quality Bonuses)
        let mut pplus = 0.0;
        if self.armr.props.cmpnd {
            if self.proj.props.shatres == 2 {
                pplus = 0.0;
            } else if self.proj.props.braak == 2 {
                pplus = 0.1;
            } else if self.proj.props.bend == 2 {
                pplus = 0.1;
            } else {
                pplus = 0.2;
            }
        } else if self.armr.thnchl {
            if self.proj.props.shatres == 2 {
                pplus = 0.0;
            } else if self.proj.props.braak == 2 {
                pplus = 0.0;
            } else if self.proj.props.bend == 2 {
                pplus = 0.0;
            } else {
                pplus = 0.1;
            }
        }

        self.pnl = self.proj.props.plim - self.proj.caphdloss;
        if self.pnl < 1.0 {
            self.pnl += pplus;
            let maxplm = if self.proj.hard.abs() == 1 { self.armr.softqpmax } else { 1.0 };
            if self.pnl > maxplm {
                self.pnl = maxplm;
            }
        }

        self.pni = self.proj.props.pdam - self.proj.caphdloss;
        if self.pni > 0.0 && self.pni < 1.0 {
            self.pni += pplus;
        }
        if self.pni > self.pnl {
            self.pni = self.pnl;
        } else if self.pni < 0.0 {
            self.pni = self.pnl;
        }

        let den = (self.proj.wt / self.proj.d.powi(3)).powf(0.2);
        self.penconst = 1.9822e-06 * self.proj.d * self.sc * den;

        //  FH80MAIN.BAS line 760+ (OBCRIT / CRTAPR)
        if self.proj.props.critagl <= 0.0 {
            self.crtapr = 0.0;
        } else {
            self.crtapr = self.proj.props.critagl;
        }

        if self.proj.props.critagl > 0.0 && self.armr.props.cmpnd && self.proj.props.shatres < 2 {
            self.crtapr = self.proj.props.critagl + 10.0;
        }
        if self.proj.props.critagl > 0.0 && self.armr.thnchl{
            if self.proj.props.braak != 2 && self.proj.props.shatres != 2 {
                self.crtapr = self.proj.props.critagl + 5.0;
            }
        }

        if self.proj.props.bend == 1 {
            self.obcrit = self.proj.props.critagl.abs();
            if (self.armr.props.softshat == 0 || self.cart > 0) && !self.armr.thnchl {
                self.obcrit += if self.armr.props.cmpnd { 12.0 } else { 6.0 };
            }
        } else {
            self.obcrit = -1.0;
        }

        //  FH80SBM1.BAS: SUB PROJQMODS
        let tcal = self.armr.teff / self.proj.d;
        (self.polmod, self.poimod) = promod_calc(
            self.ob,
            tcal,
            self.proj.props.ltcase,
            self.proj.props.ald,
            self.proj.props.bld,
            self.proj.props.cld,
            self.proj.props.aed,
            self.proj.props.bed,
            self.proj.props.ced,
        );

        //  FH80MAIN.BAS lines 800+ (PNLPR, VITRU)
        if (self.pnl < 1.0 && self.proj.hard > 1) || self.proj.hard == 0 {
            self.pnlpr = 1.0;
        } else if self.proj.hard.abs() == 1 {
            self.pnlpr = self.armr.softqpmax;
        } else {
            self.pnlpr = self.pnl;
        }

        if self.pnl > self.pnlpr {
            self.pnl = self.pnlpr;
        }

        //  NBL and Limits
        self.vlnd = (self.armr.teff * self.mo / (self.penconst * self.pnlpr)).powf(VXP).trunc();
        let vltru = (self.armr.teff * self.mo / (self.penconst * self.pnl * self.polmod)).powf(VXP);
        self.vltruwk = vltru;
        if self.proj.props.plim < 0.85 {
            self.vltruwk = (self.mshat / self.mo).powf(VXP) * vltru;
            if (self.armr.props.softshat != 1 && !self.armr.props.cmpnd && !self.armr.thnchl)
                || (self.armr.props.cmpnd && pplus < 0.2)
                || (self.armr.thnchl && pplus < 0.1)
            {
                self.swapflg = 1;
            }
        }

        self.vltru = vltru.trunc();
        if (self.vltru - self.vlnd).abs() <= 1.0 {
            self.vltru = self.vlnd;
        }

        (self.vdfstd, self.vdfused, self.vdfbnd) = calc_vdf(
            self.armr.props.thkthn,
            self.proj.props.braak,
            self.proj.props.ltcase,
            self.proj.hard,
            self.armr.props.harveyize,
            self.proj.props.bend,
            self.proj.props.cardonald,
            self.ob,
            0.1,
        );

        let shatmult = shtrmult_select(
            self.armr.props.harveyize,
            self.armr.ta,
            self.armr.props.softshat,
            self.proj.hard,
            self.nsshat,
            self.ob,
        );

        if self.ob <= 45.0 {
            self.shatvdf = 1.0 / (1.0 - self.vdfstd);
        } else {
            self.shatvdf = 1.0 / (1.0 - (self.vdfstd * (2.0 * (self.ob - 45.0) * DEG_TO_RAD).cos().powi(8)));
        }

        self.vhshatmax = (self.armr.teff * shatmult * self.mshat / (self.penconst * 1.0)).powf(VXP).trunc();
        self.vlshatmax = (self.shatvdf * self.vhshatmax).trunc();
        self.vhshat = (self.armr.teff * shatmult * self.mshat / (self.penconst * self.pnlshat)).powf(VXP).trunc();
        if (self.vhshat - self.vhshatmax).abs() <= 1.0 {
            self.vhshat = self.vhshatmax;
        }
        self.vlshat = (self.shatvdf * self.vhshat).trunc();

        (self.vhtru, self.vhnd, self.vhshat, self.vhshatmax, self.vdfusedpr, self.shatvdfpr) = modify_vdf(
            self.armr.props.harveyize,
            self.armr.ta,
            VDFBRK,
            self.vdfstd,
            self.vdfbnd,
            self.vdfused,
            self.vltru,
            self.vlnd,
            self.vlshat,
            self.vlshatmax,
            self.shatvdf,
            self.proj.props.plim,
            self.armr.ub,
            self.cart,
            self.armr.props.softshat,
            self.vltruwk,
            self.swapflg,
            self.vhshat,
            self.vhshatmax,
        );

        if self.pnl == self.pni && self.polmod == self.poimod {
            self.vitru = self.vltru;
        } else {
            self.vitru = (self.armr.teff * self.mo / (self.penconst * self.pni * self.poimod)).powf(VXP).trunc();
            if self.vitru < self.vltru {
                self.vitru = self.vltru;
            }
        }

        self.vscrit = (self.vhshat / (1.0 - 0.83 * self.vdfstd)).trunc();

        //  Final Limits Selection for CLI
        self.vlmt = if self.shat == 0 { self.vltru } else { self.vlshat };
        self.vhol = if self.shat == 0 { self.vhtru } else { self.vhshat };
        self.vhdam = self.vhol;
        self.vldam = self.vlmt;
        self.vebl = if self.shat == 0 { self.vitru } else { self.vlmt };

        //  Deflection and Damage
        (self.ex, self.exrad, self.obdf, self.penflg) = deflection_logic(
            self.ob,
            self.vs,
            self.vhol,
            self.vlmt,
            10.0,
            self.shat,
            self.proj.hard,
            self.vhshat,
            self.vlshat,
        );

        (self.nsbrk, self.brk, self.bdydm) = damage_logic(
            self.vs,
            self.vhol,
            self.vlmt,
            self.ob,
            self.armr.props.cmpnd,
            self.shat,
            self.armr.props.softshat,
            self.crvflag,
            self.proj.props.plim,
            self.proj.props.pdam,
            self.proj.props.cardonald,
            self.proj.props.bend,
        );

        (self.normplugwt, self.deltaplugwt, self.totplugwt) = plug_calc(
            self.shat,
            self.cart,
            self.armr.ta,
            self.proj.d,
            self.obrad,
            self.vs,
            self.vlmt,
            self.vlshat,
            self.vltru,
            self.armr.tpcal,
            self.armr.thin,
            self.armr.truthin,
        );

        (_, _, _, _, self.vrshatns, self.vrpr, _, _) = post_impact_calc(
            self.vs,
            self.vhdam,
            self.vldam,
            self.proj.wb,
            self.normplugwt,
            self.deltaplugwt,
            self.obrad,
            self.exrad,
            self.shat,
            self.vdfusedpr,
            self.shatvdfpr,
            self.nsbrk,
            self.brk,
        );

        self.vlmt
    }

    pub fn run_preset(&mut self, armr: Armor, proj: Projectile, ob: f64, vs: f64) -> f64{
        *self = FaceHard80::default();
        (&mut *self).set_armor(armr);
        (&mut *self).set_projectile(proj);
        self.ob = ob;
        self.vs = vs;
        (&mut *self).calculate()

    }
}