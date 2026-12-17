use std::cmp::PartialEq;
use crate::calculations::{calc_m_mshat, calc_sc, calc_vdf, damage_logic, deflection_logic, modify_vdf, plug_calc, post_impact_calc, promod_calc, shatter_logic, shtrmult_select};
use crate::constants::{DEG_TO_RAD, VDFBRK, M, MS, VXP};
use crate::dto;
use crate::projectile::props::jp::{JPR_4, JPR_5, JPR_6};
use crate::projectile::props::us::UPR_20;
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
            vrat: -1.,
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
            caprmv:dt.caprmv,
            shatprt:dt.shatprt,
            skipshtr:dt.skipshtr,
            curv:dt.curv,
            vnplug:dt.vnplug,
            vdplug:dt.vdplug,
            hf:dt.hf,
            vschkflg:dt.vschkflg,
            bkeff:dt.bkeff,
            vrat:dt.vrat,
            vratmin:dt.vratmin,
            sncsmax:dt.sncsmax,
            ob45calc:dt.ob45calc,
            vratvel:dt.vratvel,
            obrk:dt.obrk,
            shtrsflg:dt.shtrsflg,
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
            caprmv:self.caprmv,
            shatprt:self.shatprt,
            skipshtr:self.skipshtr,
            curv:self.curv,
            vnplug:self.vnplug,
            vdplug:self.vdplug,
            hf:self.hf,
            vschkflg:self.vschkflg,
            bkeff:self.bkeff,
            vrat:self.vrat,
            vratmin:self.vratmin,
            sncsmax:self.sncsmax,
            ob45calc:self.ob45calc,
            vratvel:self.vratvel,
            obrk:self.obrk,
            shtrsflg:self.shtrsflg,
        }
    }

    pub fn set_armor(&mut self, armr: Armor) {
        self.armr = armr;
    }
    pub fn set_projectile(&mut self, proj: Projectile) {
        self.proj = proj;
    }

    fn calc_ap_cap(&mut self) {
        if self.proj.props.apcap > 0 && self.proj.props.caphd != 1 && self.proj.wt > self.proj.wb && self.caprmv {
            self.proj.wt = self.proj.wb;
        }
        if self.proj.props.caphd > 0 {
            if self.proj.caphdrmv {
                if self.proj.props.caphd == 1 {
                    self.proj.wt = self.proj.wb;
                } else {
                    self.proj.wt -= self.proj.wchwt;
                }
            }
        } else {
            if self.proj.props.apcap <= 0 && self.proj.wt > self.proj.wb && self.caprmv {
                self.proj.wt = self.proj.wb;
                self.proj.hard = 0;
            }
            if self.proj.wt > self.proj.wb {
                let wdiff = self.proj.wt - self.proj.wb;
                if self.proj.wrmv {
                    if self.proj.wwt > wdiff || (self.proj.props.apcap != 0 && self.proj.wwt == wdiff) {
                        self.proj.wwt = 0.0;
                    }
                    self.proj.wt -= self.proj.wwt;
                }
            }
        }
        // CAPGONE:
        // LOSS OF AP CAP ASSUMES LOSS OF ALL PROJ NOSE COVERINGS
        if self.proj.wt == self.proj.wb {
            // WHEN UNCAPPED TYPE 91 AP PROJ LOSES ITS CAP HEAD, SWITCH TO
            // PRE-WWI UNCAPPED AP & COMMON PROJ PARAMETERS (DEFAULT #3)
            if self.proj.props.caphd == 1 && [JPR_4,JPR_5,JPR_6,].contains(&self.proj.props ) {
                self.proj.props.shatres = 1;
                self.proj.props.apcap = 0;
                self.proj.props.nsdamagl = 5.;
                self.proj.props.plim = 0.795;
                self.proj.props.pdam = 0.7;
                self.proj.props.ald = 0.000143;
                self.proj.props.bld = 2.249;
                self.proj.props.cld = 0.00267;
                self.proj.props.critagl = 0.;
                self.proj.props.braak = 2;
                self.proj.props.ltcase = 0;
                self.proj.props.aed = 0.000247;
                self.proj.props.bed = 2.129;
                self.proj.props.ced = 0.00172;
                self.proj.props.bend = 0;
                self.proj.props.cardonald = 0;
            }
            self.proj.hard = 0;
        } else {
            self.proj.hard = self.proj.props.apcap;
        }
        // Cap head loss logic for capped Jap Type 88/91/1 proj FH80MAIN.BAS lines 442+
        if self.proj.props.caphd == 2 && self.proj.caphdrmv {
            self.proj.caphdloss = 0.045;
            if self.ob >= 45.0 {
                self.proj.caphdloss *= (2.0 * (self.ob - 45.0) * DEG_TO_RAD)
                    .cos()
                    .powi(2);
            }
        } else {
            self.proj.caphdloss = 0.0;
        }
        self.proj.props.braik = self.proj.props.braak;
    }

    fn shatter_logic(&mut self) {
        self.shat = 0;
        self.shatprt = 0;
        self.cart = self.armr.props.cartwl;
        self.nsshat = 0;
        self.tothnflg = 0;
        if (self.armr.td / self.proj.d) / self.obrad.cos() < 0.25 {
            self.tothnflg = 1;
        }
        if (self.proj.props.shatres != 2 || (self.proj.props.shatres == 2 && self.proj.hard == 1 && self.ob < 20.0)) && self.tothnflg == 1 {
            if self.armr.props.cmpnd {
                self.skipshtr = 2;
            } else {
                self.skipshtr = 1;
                self.shatprt = 1;
            }
        } else if self.proj.props.shatres != 2 && self.armr.props.harveyize {
            if self.proj.props.braik < 2 || self.proj.bend == 2 {
                self.skipshtr = 1;
                self.shatprt = 2;
            }
        } else if self.armr.props.cmpnd {
            self.skipshtr = 2;
            if self.proj.props.shatres == 2 {
                if self.proj.hard == 0 {
                    self.shat = 1;
                    self.cart = 0;
                    // ALWAYS SHATR
                    self.skipshtr = 1;
                }
            } else {
                self.skipshtr = 1;
                // NOT IRON PROJ, SO SKIP ALL SHATR LOGIC
                self.shatprt = 3;
            }
        }
        if self.skipshtr == 1 {
            self.skipshtr = 0;
            self.ironproj();
            return;
        }
        if self.skipshtr == 2 {
            self.skipshtr = 0;
            self.castironcmpnd();
            return;
        }
        let toothick = if (self.armr.ta / self.proj.d) >= 0.67 { 1 } else { 0 };
        if [0, -1].contains(&self.proj.hard) {
            self.shat = 1;
        } else if self.proj.hard == 1 {
            if self.ob > 20.0 || self.armr.props.softshat == 1 {
                self.shat = 1;
            }
        } else if self.proj.hard == 3 {
            if self.armr.props.softshat == 1 && toothick == 1 && self.ob > 30.0 {
                self.shat = 1;
            }
        } else if self.proj.props.caphd == 1 && self.proj.hard == 2 {
            self.shat = 1;
        }
        if self.shat == 1 {
            if self.proj.hard == 1
                && ((self.armr.props.softshat == 2 && self.proj.props.cardonald < 2) || self.armr.props.softshat == 1)
                && self.ob <= 20.0
            {
                self.nsshat = 1;
            } else if self.proj.hard == -1 && self.armr.props.softshat == 0 && self.ob <= 20.0 {
                self.nsshat = 4;
            }
        }

        self.castironcmpnd();
        self.ironproj();

        if self.shat == 1 {
            self.cart = 0;
        }
    }
    fn castironcmpnd(&mut self) {
        if self.shat == 1 && self.nsshat == 0 {
            if self.proj.props.nsdamagl > 0. && self.ob <= 15.0 {
                let nsvalue = self.proj.props.nsdamagl / 20.0;
                let minshvel = 1.0 + (nsvalue.sqrt() * 1170.0 * self.obrad.cos());

                if self.vs < minshvel {
                    self.nsshat = 2;
                }
            }
        }
    }

    fn ironproj(&mut self) {
        if self.shat == 1 {
            self.cart = 0;
        } else {
            self.cart = self.armr.props.cartwl;
        }

        self.hf = if self.shat == 0 && self.ob > 70.0 {
            1
        } else {
            0
        };
    }
    fn cal_cbl(&mut self) {
        self.sc = calc_sc(self.armr.ub, self.proj.d, self.armr.props.harveyize);
        self.proj.den = (self.proj.wt / self.proj.d.powi(3)).powf(0.2);
        let mut pplus = 0.0;
        let mut plm = 0.0;
        let mut pdm = 0.0;
        if self.armr.props.cmpnd {
            if self.proj.props.shatres == 2 {
                pplus = 0.0;
            } else if self.proj.props.braik == 2 || self.proj.bend == 2 {
                pplus = 0.1;
            } else {
                pplus = 0.2;
            }
        } else if self.armr.thnchl {
            if self.proj.props.shatres == 2 || self.proj.props.braik == 2 || self.proj.bend == 2 {
                pplus = 0.0;
            } else {
                pplus = 0.1;
            }
        }
        if self.proj.props.plim > 1.0 && self.proj.props.apcap != self.proj.hard {
            plm = 1.0;
        } else {
            plm = self.proj.props.plim - self.proj.caphdloss;
        }
        if plm < 1.0 {
            plm += pplus;
            let maxplm = if self.proj.hard.abs() == 1 {
                self.armr.softqpmax
            } else {
                1.0
            };
            if plm > maxplm {
                plm = maxplm;
            }
        }
        if self.proj.props.plim > 1.0 && self.proj.props.apcap != self.proj.hard {
            pdm = self.proj.props.pdam * (1.0 - (self.proj.props.plim - 1.0) / self.proj.props.plim);
        } else {
            pdm = self.proj.props.pdam - self.proj.caphdloss;
        }
        if pdm > 0.0 && pdm < 1.0 {
            pdm += pplus;
        }
        if self.proj.props == UPR_20 && pplus == 0.0 {
            let damchk = (self.armr.td / self.proj.d) * self.ob;
            if damchk > 32.175 {
                plm = 0.94;
                pdm = 0.94;
                self.proj.props.critagl = 25.;
                self.proj.props.nsdamagl = 25.;
            }
        }

        self.pnl = plm;

        self.penconst = 1.9822e-06 * self.proj.d * self.sc * self.proj.den;

        if self.proj.props.critagl <= 0. {
            self.crtapr = 0.0;
        } else {
            self.crtapr = self.proj.props.critagl;
        }

        if self.proj.props.critagl > 0. && self.armr.props.cmpnd && self.proj.props.shatres < 2 {
            self.crtapr = self.proj.props.critagl + 10.;
        }

        if self.proj.props.critagl > 0. && self.armr.thnchl {
            if self.proj.props.braik != 2 && self.proj.props.shatres != 2 {
                self.crtapr = self.proj.props.critagl + 5.;
            }
        }

        if self.proj.bend == 1 {
            self.obcrit = self.proj.props.critagl.abs();

            if (self.armr.props.softshat == 0 || self.cart > 0) && !self.armr.thnchl {
                self.obcrit += if self.armr.props.cmpnd { 12. } else { 6. };
            }
        } else {
            self.obcrit = -1.0;
        }

        self.set_ob_mult();
        self.proj_q_mods();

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

        self.pni = pdm;

        if self.pni < 0.0 || self.pni > self.pnl {
            self.pni = self.pnl;
        }

        if self.proj.props.ltcase > 0 || self.proj.props.braik > 0 {
            self.pnlshat = self.pnl;

            if self.proj.props.ltcase == 2 {
                self.pnlshat *= 1.0 - self.proj.lcmod;
            }

            if self.proj.props.apcap.abs() == 1 && self.proj.wt != self.proj.wb {
                self.pshmax = self.armr.softqpmax;
            } else {
                self.pshmax = 1.0;
            }

            if self.pnlshat < 0.095 {
                self.pnlshat = 0.095;
            }

            if self.pnlshat > self.pshmax {
                self.pnlshat = self.pshmax;
            }
        } else {
            self.pnlshat = 1.0;
            self.pshmax = 1.0;
        }

        if self.proj.bend == 1 && self.pnlshat < 1.0 {
            if self.ob >= 30.0 {
                self.pnlshat = self.pshmax;
            } else if self.ob > 15.0 && self.ob < 30.0 {
                self.pnlshat += (self.pshmax - self.pnlshat) * (self.ob - 15.0) / 15.0;
            }
        }

        if self.shat == 1 {
            self.pni = self.pnlshat;
        }

        self.vlnd = (self.armr.teff * self.mo / (self.penconst * self.pnlpr)).powf(VXP).floor();

        self.calc_vdf();
        self.shtr_mult_select();

        if self.ob <= 45.0 {
            self.shatvdf = 1.0 / (1.0 - self.vdfstd);
        } else {
            self.shatvdf = 1.0
                / (1.0
                - (self.vdfstd
                * (2.0 * (self.ob - 45.0) * DEG_TO_RAD).cos().powi(8)));
        }

        self.vhshatmax = (self.armr.teff * self.proj.shatmult * self.mshat / (self.penconst * 1.0)).powf(VXP).floor();

        self.vlshatmax = (self.shatvdf * self.vhshatmax).floor();

        self.vhshat = (self.armr.teff * self.proj.shatmult * self.mshat / (self.penconst * self.pnlshat)).powf(VXP).floor();

        if (self.vhshat - self.vhshatmax).abs() <= 1.0 {
            self.vhshat = self.vhshatmax;
        }

        self.vlshat = (self.shatvdf * self.vhshat).floor();

        self.vltru = (self.armr.teff * self.mo / (self.penconst * self.pnl * self.polmod))
            .powf(VXP);

        self.vltruwk = self.vltru;
        self.swapflg = 0;

        if self.proj.props.plim < 0.85 {
            self.vltruwk = (self.mshat / self.mo).powf(VXP) * self.vltru;

            if (self.armr.props.softshat != 1 && !self.armr.props.cmpnd && !self.armr.thnchl)
                || (self.armr.props.cmpnd && pplus < 0.2)
                || (self.armr.thnchl && pplus < 0.1)
            {
                self.swapflg = 1;
            }
        }
        self.vltru = self.vltru.floor();
        if (self.vltru - self.vlnd).abs() <= 1.0 {
            self.vltru = self.vlnd;
        }
        self.modify_vdf();
        if self.pnl == self.pni && self.proj.props.critagl != 0. {
            self.vitru = -1.0;
        } else {
            self.vitru = (self.armr.teff * self.mo
                / (self.penconst * self.pni * self.poimod))
                .powf(VXP);
            self.vitru = self.vitru.floor();
            if self.vitru < self.vltru {
                self.vitru = self.vltru;
            }
        }

        self.vscrit = self.vhshat / (1.0 - 0.83 * self.vdfstd);
        self.vscrit = self.vscrit.floor();
    }
    fn modify_vdf(&mut self) {
        self.vdfusedpr = self.vdfused;
        self.shatvdfpr = self.vdfused;

        if self.armr.props.harveyize {
            // HARVEYIZED STEEL ARMOR
            let vdfthin = if self.armr.ta >= 8.0 {
                0.01
            } else {
                -0.023 * self.armr.ta + 0.184
            };

            self.vhtru = (1.0 - (self.vdfbrk + vdfthin)) * self.vltru;
            self.vhnd = (1.0 - (self.vdfbrk + vdfthin)) * self.vlnd;
            self.vhshat = ((1.0 - (self.vdfbrk + vdfthin)) * self.vlshat).floor();
            self.vhshatmax =
                ((1.0 - (self.vdfbrk + vdfthin)) * self.vlshatmax).floor();

            self.vdfusedpr = self.vdfbrk + vdfthin;

            if (self.vdfbrk + vdfthin) < self.shatvdf {
                self.shatvdfpr = self.vdfbrk + vdfthin;
            }
        } else {
            // ALL NON-HARVEY ARMOR
            if self.vdfbnd == 0.0 && (self.proj.props.braik == 0 || self.proj.props.ltcase == 2) {
                self.vhtru = (1.0 - self.vdfstd) * self.vltru;
                self.vhnd = (1.0 - self.vdfstd) * self.vlnd;
            } else if self.vdfbnd > 0.0 {
                if self.armr.ub > 45.0
                    && self.armr.ub < 70.0
                    && self.cart == 0
                    && self.armr.props.softshat == 1
                {
                    let vdf = (self.vdfstd + self.vdfbnd) / 2.0;
                    self.vhtru = (1.0 - vdf) * self.vltru;
                    self.vhnd = (1.0 - vdf) * self.vlnd;
                    self.vdfusedpr = vdf;
                } else {
                    self.vhtru = (1.0 - self.vdfbnd) * self.vltru;
                    self.vhnd = (1.0 - self.vdfbnd) * self.vlnd;
                    self.vdfusedpr = self.vdfbnd;
                }
            } else {
                // WEAK-BODIED PROJECTILES
                self.vhtru = (1.0 - self.vdfbrk) * self.vltru;
                self.vhnd = (1.0 - self.vdfbrk) * self.vlnd;
                self.vhshat = ((1.0 - self.vdfbrk) * self.vlshat).floor();
                self.vhshatmax =
                    ((1.0 - self.vdfbrk) * self.vlshatmax).floor();

                self.vdfusedpr = self.vdfbrk;

                if self.vdfbrk < self.shatvdf {
                    self.shatvdfpr = self.vdfbrk;
                }
            }
        }

        // WEAK PROJECTILE: HBL ALWAYS USES SHATTER OB CURVE
        if self.proj.props.plim < 0.85 {
            self.vhtru *= self.vltruwk / self.vltru;

            if self.swapflg == 1 {
                self.vltru = self.vltruwk.floor();
            }
        }

        self.vhtru = self.vhtru.floor();
        self.vhnd = self.vhnd.floor();
    }

    fn shtr_mult_select(&mut self) {
        if self.armr.props.harveyize {
            if self.armr.ta >= 8.0 {
                self.proj.shatmult = 1.0;
            } else {
                self.proj.shatmult = 1.25 - 0.03125 * self.armr.ta;
            }
        } else if self.armr.props.softshat == 2
            && self.proj.hard.abs() == 1
            && self.nsshat == 1
            && self.ob <= 20.0
        {
            self.proj.shatmult = 1.2;
        } else if self.armr.props.softshat == 1
            && self.proj.hard < 3
            && self.proj.bend == 0
            && ([0, 2].contains(&self.nsshat) || self.ob > 20.0)
        {
            self.proj.shatmult = 1.4;
        } else {
            self.proj.shatmult = 1.3;
        }

        // WORST CASE FOR REGULAR SHATTER CALCULATION
        if self.proj.props.plim / self.proj.shatmult < 0.607 {
            self.proj.shatmult = self.proj.props.plim / 0.607;
        }

        if self.proj.shatmult < 1.0 {
            self.proj.shatmult = 1.0;
        }
    }
    fn calc_vdf(&mut self) {
        if self.armr.props.thkthn > 0 || (self.proj.props.braik > 0 && self.proj.props.ltcase == 2 && self.proj.hard.abs() == 1) {
            self.vdfstd = crate::constants::VDFSTDWW2;
        } else if self.armr.props.harveyize {
            self.vdfstd = crate::constants::VDFHARVEY;
        } else {
            self.vdfstd = crate::constants::VDFSTDWW1;
        }

        self.vdfused = self.vdfstd;
        self.vdfbnd = 0.0;

        if self.proj.bend == 1 && self.proj.props.cardonald == 0 {
            let mut obvdf = self.ob;

            if self.ob < 22.5 {
                obvdf = 22.5;
            }
            if self.ob > 45.0 {
                obvdf = 45.0;
            }

            let vdfval = std::f64::consts::FRAC_PI_2 * (2.0 * ((obvdf - 22.5) / 22.5) + 1.0);

            let dif1 = 0.08;
            let dif2 = 0.01;

            self.vdfbnd = (self.vdfused / (dif1 + dif2))
                * (dif1 * (1.0 - vdfval.sin()) / 2.0 + dif2);
        }
    }

    fn proj_q_mods(&mut self) {
        let mut lcdam = 0.0;
        let tcal = self.armr.td / self.proj.d;

        if self.proj.props.ltcase == 2 && tcal > 0.67 {
            lcdam = 0.5;
        }

        let oprimel = self.ob.min(60.0);
        let oprimed = self.ob.min(60.0);

        // BENDING/COMPRESSION/BREAKAGE DAMAGE EFFECTS ON HBL & NBL
        self.proj.lcmod = lcdam * (tcal - 0.67);

        self.polmod = 1.0 + self.proj.props.ced * oprimel
            - self.proj.props.ald * tcal * oprimel.powf(self.proj.props.bld)
            - self.proj.lcmod;

        if self.polmod > 1.0 {
            self.polmod = 1.0;
        }
        if self.polmod < 0.1 {
            self.polmod = 0.1;
        }

        if self.proj.props.aed < 0.0 {
            // AED = -1 MEANS POIMOD FORMULA NOT USED BY THIS PROJ TYPE
            self.poimod = self.polmod;
        } else {
            // BENDING/COMPRESSION/BREAKAGE DAMAGE EFFECTS ON EFFECTIVE LIMIT
            self.poimod = 1.0 + self.proj.props.ced * oprimed
                - self.proj.props.aed * tcal * oprimed.powf(self.proj.props.bed)
                - self.proj.lcmod;

            if self.poimod > 1.0 {
                self.poimod = 1.0;
            } else if self.poimod < 0.095 {
                self.poimod = 0.095;
            }
        }
    }

    fn set_ob_mult(&mut self) {
        let idx = (self.ob / 5.0) as usize;
        let frac = (self.ob - 5.0 * idx as f64) / 5.0;

        let interpolate = |table: &[f64]| -> f64 {
            if self.ob < 70.0 {
                let mut point5 = 0.5;
                if idx > 11 {
                    point5 = 0.0
                }
                let val = table[idx as usize] + frac * (table[(idx + 1) as usize] - table[idx as usize]) + point5 * frac * (frac - 1.) *
                    (table[(idx + 2) as usize] - 2. * table[(idx + 1) as usize] + table[idx as usize]);
                val
            } else if (self.ob - 70.).abs() < 0.0001 {
                8.0
            } else {
                100.0
            }
        };

        self.mo = interpolate(M.as_slice());
        self.mshat = interpolate(MS.as_slice());

        if self.ob > 70.0 {
            self.mo = 100.0;
            self.mshat = 100.0;
        }
    }
    fn bl_pl_exit(&mut self) {
        self.penflg = 2;
        self.vrat = 0.0;
        self.ob45 = 0.0;
        self.vhdam = 0.0;
        self.vldam = 0.0;
        self.crvflag = 0;

        if self.curv && self.ob > 45.0 && self.proj.props.shatres < 2 {
            self.crvflag = 1;
        }

        let mut exmin = 15.0;
        if self.ob <= 15.0 {
            exmin = self.ob;
        }

        self.vscheck = 0.;

        if self.shat == 1 && self.proj.hard != 2 && self.vs >= self.vhshat {
            exmin = 0.0;
        }

        let mut maxdfdeg = self.ob - exmin;
        if maxdfdeg > 45.0 {
            maxdfdeg = 45.0;
        }

        let maxdf = maxdfdeg / 57.29578;
        self.sncsmax = maxdf.sin() * maxdf.cos();

        if self.shat == 0 || (self.shat == 1 && self.proj.hard == 2) {
            if self.shat == 1 {
                self.vlmt = self.vlshat;
                self.vldam = self.vlshat;
                self.vhol = self.vhtru;
                self.vhdam = self.vhtru;
                if self.vhol >= self.vhshat {
                    self.vhol = self.vhshat;
                    self.vhdam = self.vhshat;
                }
            } else {
                self.vlmt = self.vltru;
                self.vldam = self.vltru;
                self.vhol = self.vhtru;
                self.vhdam = self.vhtru;

                if self.proj.bend == 1 && self.proj.props.cardonald == 0 && self.ob >= self.obcrit {
                    self.vscheck = 9999.;
                } else if self.proj.props.cardonald == 1 && self.ob >= self.obcrit {
                    self.vscheck = self.vscrit;
                } else if self.proj.bend == 1 && self.ob < self.obcrit {
                    self.vscheck = 0.;
                } else {
                    self.vscheck = -1.;
                }

                if self.vltru == self.vlnd {
                    self.vlmt = self.vlnd;
                    self.vldam = self.vlnd;
                    self.vhol = self.vhnd;
                    self.vhdam = self.vhnd;
                } else {
                    self.vschkflg = 0;

                    if self.vscheck == -1.
                        && self.vltru > self.vlnd
                        && self.vitru >= 0.0
                        && self.vs >= self.vitru
                    {
                        self.vschkflg = 1;
                    }

                    if self.vscheck > 0. && self.vs >= self.vscheck as f64 {
                        self.vschkflg = 2;
                    }

                    if self.vscheck == 0. {
                        self.vschkflg = 3;
                    }

                    if self.vschkflg != 0 {
                        self.vldam = self.vlnd;
                        self.vhdam = self.vhnd;
                    }
                }

                if self.ob <= 45.0 && self.proj.bend == 0 {
                    if ((self.vltru == self.vlnd) || (self.vschkflg != 0 && self.vlshat == self.vlshatmax))
                        && self.vlmt >= self.vlshat
                    {
                        self.vlmt = self.vlshatmax;
                        self.vldam = self.vlshatmax;
                        self.vhol = self.vhshatmax;
                        self.vhdam = self.vhshatmax;
                    } else if (self.vschkflg != 0) && self.vlmt >= self.vlshat {
                        self.vlmt = self.vlshat;
                        self.vldam = self.vlshatmax;
                        self.vhol = self.vhshat;
                        self.vhdam = self.vhshatmax;
                    } else if self.vlmt >= self.vlshat {
                        self.vlmt = self.vlshat;
                        self.vldam = self.vlshat;
                        self.vhol = self.vhshat;
                        self.vhdam = self.vhshat;
                    } else if self.vhol >= self.vhshat {
                        let xdam;
                        if self.vhdam < self.vhol {
                            if self.vhdam > self.vhshatmax {
                                self.vhdam = self.vhshatmax;
                                xdam = 1;
                            } else {
                                xdam = 2;
                            }
                        } else {
                            xdam = 0;
                        }
                        if (self.vltru == self.vlnd) ||
                            ((self.vschkflg != 0) && self.vlshat == self.vlshatmax)
                        {
                            self.vhol = self.vhshatmax;

                            if xdam == 2 {

                            } else {
                                self.vhdam = self.vhshatmax;
                            }
                        } else if self.vschkflg != 0 {
                            self.vhol = self.vhshat;

                            if xdam < 2 {
                                self.vhdam = self.vhshatmax;
                            }
                        }
                    }
                } else {
                    if self.vhol >= self.vhshat {
                        let xdam;

                        if self.vhdam < self.vhol {
                            if self.vhdam > self.vhshatmax {
                                self.vhdam = self.vhshatmax;
                                xdam = 1;
                            } else {
                                xdam = 2;
                            }
                        } else {
                            xdam = 0;
                        }

                        if self.vltru == self.vlnd ||
                            ((self.vschkflg != 0) && self.vlshat == self.vlshatmax)
                        {
                            self.vhol = self.vhshatmax;

                            if xdam == 2 {
                            } else {
                                self.vhdam = self.vhshatmax;
                            }
                        } else if (self.vschkflg != 0) {
                            self.vhol = self.vhshat;
                            if xdam < 2 {
                                self.vhdam = self.vhshatmax;
                            }
                        } else {
                            self.vhol = self.vhshat;
                            self.vhdam = self.vhshat;
                        }
                    }
                }
            }
        } else {
            self.vlmt = self.vlshat;
            self.vldam = self.vlshat;
            self.vhol = self.vhshat;
            self.vhdam = self.vhshat;
            if self.vs >= self.vhol && self.vs < self.vlmt {
                self.penflg = 1;
            }
        }
        self.vratmin = self.vlmt;
        if self.shat == 1 && self.proj.hard != 2 && self.vs >= self.vhshat {
            self.vratmin = self.vhol;
        }
        if self.vs < self.vhol {
            self.vrat = -1.0;
            self.penflg = 0;
            self.ex = -1.0;
            self.exrad = -1.0;
            self.obdf = -1.0;

            if (self.ob - exmin) > 45.0 {
                self.ob45 = ((self.ob - exmin) - 45.0) / 45.0;
            } else {
                self.ob45 = 0.0;
            }
            return;
        }
        if self.shat == 0 || (self.shat == 1 && self.proj.hard == 2) {
            if self.vs >= self.vhol && self.vs < self.vlmt {
                self.penflg = 1;
                self.ex = exmin * (self.vs - self.vhol) / (self.vlmt - self.vhol);

                if (self.ob - exmin) > 45.0 {
                    self.ob45 = ((self.ob - exmin) - 45.0) / 45.0;
                } else {
                    self.ob45 = 0.0;
                }

                self.ex_finish();
            }
        } else {
            if self.vs >= self.vhshat && self.vs < self.vlshat {
                self.penflg = 1;
            }
        }

        if self.shat == 1 || self.ob > 15.0 {
            if self.ob <= 0.005 {
                self.ex = 0.0;
            } else {
                self.vratvel = self.vs;
                let tmpobdf = self.deflection(exmin);
                self.ob45 = self.ob45calc;
                self.ex = self.ob - tmpobdf;

                if self.shat == 1 {
                    self.vratvel = self.vlshat;
                    self.deflection(exmin);
                }
            }
        } else {
            self.ex = self.ob;
        }

        self.ex_finish();
    }
    fn deflection(&mut self, exmin: f64) -> f64 {
        self.vrat = self.vratvel / self.vratmin;
        let tmpv = self.vrat.powi(2) - 1.0;
        let tmpvel = self.vrat.powi(2) + self.vrat * tmpv.sqrt();
        let tmpdf1 = self.sncsmax / tmpvel;
        let tmpdf2 = 1.0 - 4.0 * tmpdf1.powi(2);

        let mut tmpobdf;

        if self.ob <= 15.0 && self.shat == 1 && self.proj.hard == 2 {
            tmpobdf = 0.0;
        } else {
            let tanobdf = (1.0 - tmpdf2.sqrt()) / (2.0 * tmpdf1);
            tmpobdf = tanobdf.atan() * 57.29578;
        }

        if self.ob - exmin > 45.0 {
            self.ob45calc = ((self.ob - exmin) - 45.0) / 45.0;
        } else {
            self.ob45calc = 0.0;
        }

        tmpobdf *= 1.0 + self.ob45calc;
        tmpobdf
    }

    fn ex_finish(&mut self) {
        self.exrad = self.ex / 57.29578;
        self.obdf = self.ob - self.ex;
    }

    fn damage_calc(&mut self) {
        self.nsbrk = 0;
        self.brk = 0;
        self.bdydm = 0;
        self.crvrl = 0;

        self.obrk = if self.armr.props.cmpnd { 50.0 } else { 40.0 };

        if self.penflg == 1 && self.crvflag == 1 {
            self.crvrl = 1;
        }

        if self.shat == 1 {
            self.shatrdam();
        } else {
            self.nosedam();

            if self.penflg < 2 {
                self.nosebroke();
            } else if self.ob - self.ex > self.proj.ndap {
                self.nsbrk = 3;
            } else if (self.armr.props.harveyize) && self.proj.bend == 2 {
                self.nsbrk = 8;
            }
        }

        if self.vitru == -1.0 {
            self.docrtgood();
            self.bendlogic();
        } else if self.vs < self.vitru && self.brk == 0 && self.penflg == 2 {
            self.brk = 3;
        }

        if self.penflg < 2 && self.brk == 0 {
            self.shtrsflg = false;

            if self.proj.props.shatres == 2 || (self.proj.props.shatres < 2 && self.penflg == 0) {
                self.shtrsflg = true;
            }

            if self.proj.props.braik > 0 && (!self.armr.props.cmpnd || (self.armr.props.cmpnd && self.shtrsflg)) {
                self.brk = 5;
            } else if self.ob > self.obrk && (self.penflg == 0 || self.proj.props.shatres > 0) {
                self.brk = 6;
            } else if self.vitru > self.vlmt {
                self.brk = 3;
            }
        }

        if self.nsshat == 2 {
            self.brk = 0;
        } else if self.crvrl == 1 && self.proj.props.braik == 0 {
            self.brk = 0;
            self.nsshat = 3;
        } else if (self.nsshat == 1 || self.nsshat == 4) && self.vs >= self.vlmt {
            self.brk = 0;
        }

        if self.brk > 0 {
            if self.proj.props.shatres == 2 {
                if self.nsbrk == 0 {
                    self.nsbrk = 1;
                }
                self.bdydm = 2;
            } else if self.bdydm == 0 {
                self.bdydm = 1;
            }
        }
    }

    fn bendlogic(&mut self) {
        if self.proj.bend == 1 && self.shat == 0 {
            if self.ob >= self.obcrit {
                if self.proj.props.cardonald == 1 {
                    if self.vs >= self.vscrit {
                        self.brk = 0;
                    } else {
                        self.brk = 7;
                    }
                } else {
                    self.brk = 8;
                }
            } else if (self.proj.props.braik == 0 && self.penflg < 2) || self.penflg == 2 {
                self.brk = 0;
            } else {
                self.brk = 9;
            }
        }
    }
    fn docrtgood(&mut self) {
        let mut crtgd = 0;
        if self.nsbrk > 0 || self.penflg == 2 {
            if !(self.crtapr <= 0.0
                || (self.crtapr > 0.0 && (self.ob - self.ex) >= self.crtapr)
                || (self.shat == 1 && self.proj.hard != 2))
            {
                crtgd = 1;
                self.vhdam = self.vhnd;
                self.vldam = self.vlnd;
                if self.vhdam > self.vhshatmax {
                    self.vhdam = self.vhshatmax;
                }
                if self.shat == 1 {
                    self.vldam = self.vlshatmax;
                }
            }
        } else {
            crtgd = 1;
        }
        if self.penflg > 0 && crtgd == 0 {
            self.brk = 4;
        }
    }

    fn nosebroke(&mut self) {
        if self.nsbrk == 0 {
            if self.proj.props.braik > 0 {
                if (self.armr.props.harveyize) && self.proj.bend == 2 {
                    self.nsbrk = 8;
                } else {
                    self.nsbrk = 1;
                }
            }

            if self.nsbrk != 1 {
                if self.proj.hard == -1 && self.proj.props.shatres == 1 && !self.armr.props.cmpnd && !self.armr.props.harveyize
                {
                    self.nsbrk = 4;
                } else if self.proj.hard.abs() == 1 && self.armr.props.softshat == 1 {
                    self.nsbrk = 5;
                } else if self.proj.hard.abs() == 1 && self.armr.props.softshat == 2 && self.proj.props.cardonald < 2 {
                    self.nsbrk = 5;
                } else if self.penflg == 0 && self.ob >= self.proj.ndap {
                    self.nsbrk = 3;
                } else if self.penflg == 1 && (self.ob - self.ex) > self.proj.ndap {
                    self.nsbrk = 3;
                } else if self.proj.hard > 1 && self.penflg == 0
                    && self.vlmt > self.vlnd && self.proj.props.cardonald == 0
                {
                    self.nsbrk = 6;
                } else if self.ob > 45.0 {
                    self.nsbrk = 7;
                }
            }
        }
    }

    fn nosedam(&mut self) {
        self.proj.ndap = self.proj.props.nsdamagl;

        if self.armr.props.cmpnd {
            self.proj.ndap += 10.0;
        } else if self.armr.props.harveyize {
            if self.armr.ta >= 8.0 {
                self.proj.ndap += 10.0;
            } else if self.armr.thnchl {
                self.proj.ndap += 5.0 + 5.0 * ((self.armr.ta - 5.0) / 3.0);
            }
        } else if self.armr.thnchl {
            self.proj.ndap += 5.0;
        }

        if self.armr.props.softshat == 1 {
            self.proj.ndap -= 10.0;
        } else if self.armr.props.softshat == 2 {
            self.proj.ndap -= 5.0;
        }

        if self.proj.ndap < 5.0 && self.proj.props.nsdamagl > 0.0 {
            self.proj.ndap = 5.0;
        }

        if self.proj.ndap < 0.0 {
            self.proj.ndap = 0.0;
        }
    }

    fn shatrdam(&mut self) {
        if (self.crvrl == 1 && self.proj.props.braik == 0)
            || (self.penflg == 2 && self.nsshat > 0 && self.nsshat != 2)
            || self.nsshat == 2
        {
            self.nsbrk = 2;
            self.brk = 0;
            self.bdydm = 0;
        } else if self.penflg < 2 && self.nsshat > 0 {
            self.nsbrk = 2;
            self.brk = 2;
            self.bdydm = 2;
        } else {
            self.nsbrk = 2;
            self.brk = 1;
            self.bdydm = 2;
        }
    }

    fn plug_wts(&mut self) {
        let plugmult = if self.shat == 1 {
            1.5
        } else if self.cart == 1 {
            2.0
        } else if self.cart == 2 {
            (1.0 / self.obrad.cos()).min(2.0)
        } else {
            1.0
        };

        let rndplugwt = 0.011 * self.armr.ta
            * (self.armr.ta.powi(2)
            + 4.5 * self.proj.d * self.armr.ta
            + 20.25 * self.proj.d.powi(2))
            * plugmult;

        self.normplugwt = rndplugwt;

        if self.ob >= 45.0 {
            self.normplugwt /= (2.0 * (self.obrad - std::f64::consts::FRAC_PI_4)).cos();
        }

        self.deltaplugwt = rndplugwt * ((1.0 / self.exrad.cos()) - 1.0);

        if self.vs < self.vlmt
            && ((self.shat == 1 && self.ob >= 45.0) || self.shat == 0)
        {
            self.deltaplugwt = 0.0;
        }

        if self.armr.tpcal < self.armr.thin
            && self.vs >= self.vlshat
            && self.vltru > self.vlshat
        {
            let mut npwtpr = self.normplugwt / self.obrad.cos();

            if self.armr.thin > self.armr.tpcal && self.armr.tpcal > self.armr.truthin {
                npwtpr = (npwtpr + self.normplugwt) / 2.0;
            }

            self.normplugwt = (2.0 * self.normplugwt).max(npwtpr);
        }

        self.totplugwt = self.normplugwt + self.deltaplugwt;
    }

    fn finalresults(&mut self) {
        if self.vs < self.vhol {
            self.pentp = 0;

            if self.bkeff <= 0 && self.cart > 0 {
                self.pentp = 1;
            }

            self.totplugwt = 0.0;
            self.normplugwt = 0.0;
            self.deltaplugwt = 0.0;

            self.vr = -1.0;
            self.vnplug = -1.;
            self.vdplug = -1.0;
            self.ex = -1.0;
            self.exrad = -1.0;
            self.obdf = -1.0;
            self.hf = -1;
            self.vrpr = -1.0;

            return;
        }

        let ketotal = 0.5 * self.proj.wb * self.vs.powi(2);
        let kepunch = 0.5 * self.proj.wb * self.vhdam.powi(2);
        let ke1 = ketotal - kepunch;
        let v1 = (ke1 / (0.5 * self.proj.wb)).sqrt();

        self.vnplug = (self.proj.wb / (self.proj.wb + self.normplugwt)).sqrt()
            * v1 * self.obrad.cos();

        let vspr = self.vnplug / self.obrad.cos();
        let kevspr = 0.5 * self.proj.wb * vspr.powi(2);

        let keobmnsex = kevspr
            * (self.obrad.sin().powi(2) - self.exrad.sin().powi(2));

        let ke2 = kevspr - keobmnsex;
        if ke2 < 0.0{
            let obrad = self.obrad;
            let exrad = self.exrad;
            let ob = self.ob;
            assert!(ke2 >= 0.0, "Negative KE after deflection {kevspr} {keobmnsex} {obrad} {exrad} {ob}");
        }

        let v2 = (ke2 / (0.5 * self.proj.wb)).sqrt();

        let bfract = if self.brk > 0 {
            0.5
        } else if self.nsbrk > 0 {
            0.667
        } else {
            1.0
        };

        self.vrshatns = v2
            * (self.proj.wb
            / (self.proj.wb + (1.0 - bfract) * self.deltaplugwt))
            .sqrt();

        self.vrpr = -1.0;

        if self.vs < self.vlmt {
            self.vrpr = -1.0;
        } else {
            let vdfcalc = if self.shat == 1 {
                self.shatvdfpr
            } else {
                self.vdfusedpr
            };

            let mut topvel = (1.0 / (1.0 - vdfcalc)) * self.vhdam;

            if self.vldam < topvel {
                topvel = self.vldam;
            }

            let kenbl = 0.5 * self.proj.wb * topvel.powi(2);
            let ke1nbl = kenbl - kepunch;
            let v1nbl = (ke1nbl / (0.5 * self.proj.wb)).sqrt();

            let vnplugnbl = (self.proj.wb / (self.proj.wb + self.normplugwt)).sqrt()
                * v1nbl * self.obrad.cos();

            let vnblpr = vnplugnbl / self.obrad.cos();
            let kenblpr = 0.5 * self.proj.wb * vnblpr.powi(2);

            let kenome = 0.5 * self.proj.wb * vnblpr.powi(2)
                * (self.obrad.sin().powi(2) - self.exrad.sin().powi(2));

            let ke2nbl = kenblpr - kenome;
            let v2nbl = (ke2nbl / (0.5 * self.proj.wb)).sqrt();

            self.vrpr = ((self.proj.wb / (self.proj.wb + bfract * self.deltaplugwt))
                * (v2.powi(2) - v2nbl.powi(2)))
                .sqrt();
        }
        self.penvrvplgcalc();
    }

    fn roundplug(&mut self) {
        self.vnplug = self.vnplug.floor();
        self.vdplug = self.vdplug.floor();
        self.vr = self.vr.floor();
    }

    fn penvrvplgcalc(&mut self) {
        if self.hf == 1 || self.vs < self.vlmt {
            if self.ob < 45.0 {
                if self.shat == 0
                    || (self.shat == 1
                    && self.proj.hard == 2
                    && self.vs < self.vhshat
                    && self.vhol < self.vhshat)
                {
                    if self.brk == 0 {
                        self.ltlprojpen();
                    } else {
                        self.pentp = 5;
                        self.vr = -1.0;
                        self.vdplug = self.vrshatns;
                        self.roundplug();
                    }
                } else {
                    if self.brk == 0 {
                        self.ltlprojpen();
                    } else {
                        self.pentp = 5;
                        self.vr = -1.0;
                        self.vdplug = self.vrshatns;
                        self.roundplug();
                    }
                }
            } else {
                if self.brk > 0 {
                    self.pentp = 4;
                    self.vdplug = self.vrshatns;
                    self.vr = -1.0;
                    self.roundplug();
                } else {
                    self.ltlprojpen();
                }
            }
        } else {
            self.pentp = 6;

            if self.shat == 1 {
                self.vr = self.vrpr;
                self.vdplug = self.vrshatns;

                if self.vdplug < self.vr {
                    self.vdplug = self.vr;
                }
            } else {
                if self.ob < 45.0 || (self.ob >= 45.0 && self.bdydm == 0) {
                    self.vr = self.vrpr;
                    self.vdplug = self.vr;
                } else {
                    self.vr = self.vrpr;
                    self.vdplug = self.vrshatns;

                    if self.vdplug < self.vr {
                        self.vdplug = self.vr;
                    }
                }
            }
        }
    }

    fn ltlprojpen(&mut self) {
        self.vr = -1.0;
        self.totplugwt = self.normplugwt;
        self.deltaplugwt = 0.0;

        if self.nsbrk > 0 {
            self.pentp = 3;

            if self.ob >= 45.0 {
                self.vdplug = -1.0;
            } else {
                self.vdplug = 0.0;
            }
        } else {
            self.pentp = 2;
            self.vdplug = -1.0;
        }

        self.roundplug();
    }

    pub fn calculate(&mut self) -> f64 {
        (&mut *self).calc_ap_cap();
        (&mut *self).shatter_logic();
        (&mut *self).cal_cbl();
        (&mut *self).bl_pl_exit();
        (&mut *self).damage_calc();
        (&mut *self).plug_wts();
        (&mut *self).finalresults();
        self.vlmt
    }

    pub fn run_preset(
        &mut self,
        armr: Armor,
        proj: Projectile,
        ob: f64,
        vs: f64,
        caprmv: bool,
        caphdrmv: bool,
        wchwt: f64,
        wwt: f64,
    ) -> f64{
        *self = FaceHard80::default();
        (&mut *self).set_armor(armr);
        (&mut *self).set_projectile(proj);
        self.ob = ob;
        self.caprmv = caprmv;
        self.proj.caphdrmv = caphdrmv;
        self.obrad = self.ob * DEG_TO_RAD;
        self.proj.wchwt = wchwt;
        self.proj.wwt = wwt;
        self.proj.wb = self.proj.wt - wchwt;
        self.vs = vs;
        (&mut *self).calculate()

    }
}