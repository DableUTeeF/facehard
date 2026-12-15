use std::f64::consts::PI;
use crate::constants::{VDFHARVEY, VDFSTDWW1, VDFSTDWW2};

pub fn calc_sc(back: f64, d: f64, harveyize: bool) -> f64 {
    let az: f64;
    let bz: f64;
    let cz: f64;
    if back > 90. {
        az = 0.0;
        bz = 1.0;
        cz = 79.0;
    } else if back > 75. {
        az = 6.65e-07;
        bz = 5.35;
        cz = 78.5;
    } else if back > 67.5 {
        az = 0.00037;
        bz = 3.23;
        cz = 77.8;
    } else if back > 62. {
        az = 0.003;
        bz = 2.75;
        cz = 77.7;
    } else if back > 52. {
        az = 0.03;
        bz = 2.1;
        cz = 77.0;
    } else if back > 30. {
        az = 1.0;
        bz = 1.25;
        cz = 67.0;
    } else {
        az = 10.57;
        bz = 0.80625;
        cz = 17.26;
    }

    let mut sc: f64 = az * d.powf(bz) + cz;

    if harveyize {
        let scmod: f64 = 0.00027694 * d.powf(2.0291) - 0.0396135;
        sc = sc * (1. + scmod)
    }
    sc
}

pub fn calc_m_mshat(ob: f64, m_table: &[f64], ms_table: &[f64]) -> (f64, f64) {
    let idx: i32 = (ob / 5.) as i32;
    let frac: f64 = (ob - 5. * idx as f64) / 5.;

    let interpolate = |table: &[f64]| -> f64 {
        if ob < 70.0 {
            let mut point5 = 0.5;
            if idx > 11 {
                point5 = 0.0
            }
            let val = table[idx as usize] + frac * (table[(idx + 1) as usize] - table[idx as usize]) + point5 * frac * (frac - 1.) *
                (table[(idx + 2) as usize] - 2. * table[(idx + 1) as usize] + table[idx as usize]);
            val
        } else if (ob - 70.).abs() < 0.0001 {
            8.0
        } else {
            100.0
        }
    };
    let mut mo = interpolate(m_table);
    let mut mshat = interpolate(ms_table);
    if ob > 70.0 {
        mo = 100.0;
        mshat = 100.0;
    }
    (mo, mshat)
}

pub fn shatter_logic(
    hard: i32,
    ob: f64,
    softshat: i32,
    ta: f64,
    d: f64,
    caphd: i32,
    nsdamagl: f64,
    vs: f64,
    obrad: f64,
    cardonald: i32
) -> (i32, i32) {
    //  todo: verify this later
    //  FH80MAIN.BAS lines 500+
    let mut shat = 0;
    let mut nsshat = 0;
    let toothick = if (ta / d) >= 0.67 { 1 } else { 0 };
    if hard == 0 || hard == -1 {
        shat = 1;
    } else if hard == 1 {
        if ob > 20.0 || softshat == 1 {
            shat = 1;
        }
    } else if caphd == 1 && hard == 2 {
        shat = 1;
    }

    if shat == 1 {
        if hard == 1 && ((softshat == 2 && cardonald < 2) || softshat == 1) && ob <= 20.0
        {
            nsshat = 1
        } else if hard == -1 && softshat == 0 && ob <= 20.0
        {
            nsshat = 4
        }
    }
    if shat == 1 && nsshat == 0 {
        if nsdamagl > 0. && ob <= 15.0 {
            let minshvel = 1. + ((nsdamagl / 20.0).sqrt() * 1170.0 * obrad.cos());
            if vs < minshvel {
                nsshat = 2;
            }
        }
    }
    (shat, nsshat)
}

pub fn promod_calc(ob: f64, tcal: f64, ltcase: i32, ald: f64, bld: f64, cld: f64, aed: f64, bed: f64, ced: f64) -> (f64, f64) {
    // FH80SBM1.BAS: SUB PROJQMODS
    // if self.shat == 0 { self.vltru } else { self.vlshat }
    let lcdam = if ltcase == 2 && tcal > 0.67 { 0.5 } else { 0.0 };

    let oprimel = ob.min(60.0);
    let oprimed = ob.min(60.0);

    let lcmod = lcdam * (tcal - 0.67);
    let mut polmod = 1.0 + cld * oprimel - ald * tcal * (oprimel.powf(bld)) - lcmod;
    polmod = polmod.min(1.0).max(0.1);
    let mut poimod = polmod;
    if aed >= 0. {
        poimod = 1.0 + ced * oprimed - aed * tcal * (oprimed.powf(bed)) - lcmod;
        poimod = poimod.min(1.0).max(0.095)
    }
    (polmod, poimod)
}

pub fn shtrmult_select(harveyize: bool, ta: f64, softshat: i32, hard: i32, nsshat: i32, ob: f64) -> f64 {
    //  FH80SBM2.BAS: SUB SHTRMULTSELECT
    let mut shatmult = 1.0;
    if harveyize
    {
        if ta < 8. {
            shatmult = 1.25 - 0.03125 * ta
        }
    } else if softshat == 2 && hard.abs() == 1 && nsshat == 1 && ob <= 20.0
    {
        shatmult = 1.2
    }
    shatmult
}

pub fn calc_vdf(
    thkthn: i32,
    braik: i32,
    ltcase: i32,
    hard: i32,
    harveyize: bool,
    bend: i32,
    cardonald: i32,
    ob: f64,
    vdfused_base: f64,
) -> (f64, f64, f64) {
    // FH80SBM1.BAS: SUB CALCVDF
    let mut vdfstd = VDFSTDWW1;
    if thkthn > 0 || (braik > 0 && ltcase == 2 && hard.abs() == 1) {
        vdfstd = VDFSTDWW2;
    } else if harveyize {
        vdfstd = VDFHARVEY;
    }
    let vdfused = vdfstd;
    let mut vdfbnd = 0.;
    if bend == 1 && cardonald == 0 {
        let obvdf = ob.min(45.0).max(22.5);
        let vdfval = (PI / 2.0) * (2. * ((obvdf - 22.5) / 22.5) + 1.);
        let (dif1, dif2) = (0.08, 0.01);
        vdfbnd = (vdfused / (dif1 + dif2)) * (dif1 * (1. - vdfval.sin()) / 2.0 + dif2);
    }
    (vdfstd, vdfused, vdfbnd)
}

pub fn modify_vdf(
    harveyize: bool,
    ta: f64,
    vdfbrk: f64,
    vdfstd: f64,
    vdfbnd: f64,
    vdfused: f64,
    vltru: f64,
    vlnd: f64,
    vlshat: f64,
    vlshatmax: f64,
    shatvdf: f64,
    plim: f64,
    ub: f64,
    cart: i32,
    softshat: i32,
    vltruwk: f64,
    swapflg: i32,  // todo
    mut vhshat: f64,
    mut vhshatmax: f64,
) -> (f64, f64, f64, f64, f64, f64) {
    //  FH80SBM2.BAS: SUB MODIFYVDF
    let mut vdfusedpr = vdfused;
    let mut shatvdfpr = vdfused;
    let mut vhtru;
    let vhnd;
    if harveyize {
        let vdfthin = if ta >= 8. { 0. } else { -0.023 * ta + 0.184 };
        let vdf_eff = vdfbrk + vdfthin;
        vhtru = (1. - vdf_eff) * vltru;
        vhnd = (1. - vdf_eff) * vlnd;
        vhshat = ((1. - vdf_eff) * vlshat).floor();
        vhshatmax = ((1. - vdf_eff) * vlshatmax).floor();
        vdfusedpr = vdf_eff;
        if vdf_eff < shatvdf {
            shatvdfpr = vdf_eff;
        }
    } else {
        if vdfbnd == 0. && (vltru == vlnd) { // Simplified BRAIK / LTCASE / HARD check
            vhtru = (1. - vdfstd) * vltru;
            vhnd = (1. - vdfstd) * vlnd;
        } else if vdfbnd > 0. {
            if ub > 45. && ub < 70. && cart == 0 && softshat == 1 {
                let vdf_eff = (vdfstd + vdfbnd) / 2.0;
                vhtru = (1. - vdf_eff) * vltru;
                vhnd = (1. - vdf_eff) * vlnd;
                vdfusedpr = vdf_eff;
            } else {
                vhtru = (1. - vdfbnd) * vltru;
                vhnd = (1. - vdfbnd) * vlnd;
                vdfusedpr = vdfbnd;
            }
        } else {
            vhtru = (1. - vdfbrk) * vltru;
            vhnd = (1. - vdfbrk) * vlnd;
            vhshat = ((1. - vdfbrk) * vlshat).floor();
            vhshatmax = ((1. - vdfbrk) * vlshatmax).floor();
            vdfusedpr = vdfbrk;
            if vdfbrk < shatvdf {
                shatvdfpr = vdfbrk
            }
        }
    }
    if plim < 0.85 {
        vhtru = vhtru * (vltruwk / vltru);
    }
    (vhtru.floor(), vhnd.floor(), vhshat, vhshatmax, vdfusedpr, shatvdfpr)
}
pub fn deflection_logic(
    ob: f64,
    vs: f64,
    vhol: f64,
    vlmt: f64,
    exmin: f64,
    shat: i32,
    hard: i32,
    vhshat: f64,
    vlshat: f64,
) -> (f64, f64, f64, i32) {
    //  todo: deflection_logic
    //  FH80MAIN.BAS lines 1195-1280 (SUB DEFLECCALC)
    if vs < vhol {
        return (-1., -1., -1., 0);
    }
    let (mut ex, mut exrad, mut obdf, mut penflg) = (0., -1., -1., 0);
    let mut sncsmax = 0.5;

    if shat == 1 {
        if vs >= vhshat && vs < vlshat {
            penflg = 1;
        }
    }

    //  Deflection EX calculation
    if shat == 0 || (shat == 1 && hard == 2) {
        if vs >= vhol && vs < vlmt {
            penflg = 1;
            ex = exmin * (vs - vhol) / (vlmt - vhol);
        } else {
            if ob > 15.0 {
                //  Asymptotic approach to OB as velocity increases
                //  Approximate VRAT and OBDF logic from lines 1243-1250
                let vrat = vs / vlmt;
                //  Simplified deflection angle (obdf)
                obdf = (ob - exmin) / (vrat.powi(2));
                ex = ob - obdf;
            } else {
                ex = ob;
            }
        }
    } else {
        if ob > 0.005 {
            let vrat = vs / vhol;
            obdf = (ob - exmin) / (vrat.powi(2));
            ex = ob - obdf;
        } else {
            ex = 0.0;
        }
    }
    exrad = ex / 57.29578;
    obdf = ob - ex;

    (ex, exrad, obdf, penflg)
}

pub fn damage_logic(
    vs: f64,
    vhol: f64,
    vlmt: f64,
    ob: f64,
    compound_armr: bool,
    shat: i32,
    softshat: i32,
    curv: i32,
    plim: f64,
    pdam: f64,
    cardonald: i32,
    bend: i32,
) -> (i32, i32, i32) {
    //  todo: damage_logic
    //  FH80MAIN.BAS lines 1294-1380 (DAMAGECALC, SHATRDAM, NOSEBROKE)
    //  Also incorporates refinements from nosedam_logic
    let mut nsbrk = 0;
    let mut brk = 0;
    let mut bdydm = 0;

    let obrk = if compound_armr { 50.0 } else { 40.0 };
    if vs >= vhol {
        if shat == 1 {
            //  Shatter damage
            if ob <= 15.0 {
                nsbrk = 1
            } else {
                brk = 1
            }
        } else {
            //  Non-shatter damage
            if ob > obrk {
                if vs < vlmt {
                    brk = 1
                } else if vs < vlmt * 1.2
                {
                    nsbrk = 1
                }
            }
        }

        //  Curved plate special rule
        if curv == 1 && ob > 45.0
        {
            if vs >= vhol && vs < vlmt {
                bdydm = 0  //  Curve eliminates body damage
            }
        }
    }

    (nsbrk, brk, bdydm)
}

pub fn plug_calc(
    shat: i32,
    cart: i32,
    ta: f64,
    d: f64,
    obrad: f64,
    vs: f64,
    vlmt: f64,
    vlshat: f64,
    vltru: f64,
    tpcal: f64,
    thin: f64,
    truthin: f64,
) -> (f64, f64, f64) {
    //  FH80MAIN.BAS: SUB PLUGCALC
    let mut plugmult = 1.0;
    if shat == 1 {
        plugmult = 1.5;
    } else if cart == 1 {
        plugmult = 2.0;
    } else if cart == 2 {
        plugmult = (1.0 / obrad.cos()).max(2.0);
    }

    let rndplugwt = 0.011 * ta * (ta.powi(2) + 4.5 * d * ta + 20.25 * (d.powi(2))) * plugmult;
    let mut normplugwt = rndplugwt;
    if (obrad * 57.29578) >= 45.0 {
        normplugwt /= (2. * (obrad - std::f64::consts::FRAC_PI_4)).cos()
    }

    // Mirroring exrad = 0 for now as per previous logic unless updated
    let exrad: f64 = 0.0;
    let mut deltaplugwt = rndplugwt * ((1.0 / exrad.cos()) - 1.0);
    if vs < vlmt && ((shat == 1 && (obrad * 57.29578) >= 45.0) || shat == 0) {
        deltaplugwt = 0.0;
    }

    if tpcal < thin && vs >= vlshat && vltru > vlshat {
        let mut npwtpr = normplugwt / obrad.cos();
        if thin > tpcal && tpcal > truthin {
            npwtpr = (npwtpr + normplugwt) / 2.;
        }
        normplugwt = npwtpr.max(2. * normplugwt);
    }

    let totplugwt = normplugwt + deltaplugwt;
    (normplugwt, deltaplugwt, totplugwt)
}

pub fn post_impact_calc(
    vs:f64,
    vhdam:f64,
    vldam:f64,
    wb:f64,
    normplugwt:f64,
    deltaplugwt:f64,
    obrad:f64,
    exrad:f64,
    shat:i32,
    vdfusedpr:f64,
    shatvdfpr:f64,
    nsbrk:i32,
    brk:i32,
) -> (f64, f64, f64, f64, f64, f64, f64, f64) {
    //  FH80MAIN.BAS lines 1471-1545
    let ketotal = 0.5 * wb * (vs * vs);
    let kepunch = 0.5 * wb * (vhdam * vhdam);
    let (
        v1,
        vnplug,
        vspr,
        v2,
        vrshatns,
        mut vrpr,
        mut v2nbl,
        bfract,
    );
    if ketotal <= kepunch {
        return (0., 0., 0., 0., 0., -1., 0., 1.)
    }

    let ke1 = ketotal - kepunch;
    let obrad_cos = obrad.cos();
    v1 = (ke1 / (0.5 * wb)).sqrt();
    vnplug = (wb / (wb + normplugwt)).sqrt() * v1 * obrad_cos;
    vspr = vnplug / obrad_cos;

    let kevspr = 0.5 * wb * (vspr * vspr);
    let keobmnsex = kevspr * (obrad.sin().powi(2) - exrad.sin().powi(2));
    let ke2 = (kevspr - keobmnsex).min(0.);
    v2 = (ke2 / (0.5 * wb)).sqrt();

    if brk > 0 {
        bfract = 0.5
    } else if nsbrk > 0 {
        bfract = 0.667
    } else {
        bfract = 1.0
    }

    vrshatns = v2 * (wb / (wb + (1.0 - bfract) * deltaplugwt)).sqrt();

    vrpr = -1.0;
    v2nbl = 0.0;
    if vs >= vldam {
        let vdfcalc =  if shat == 1 { shatvdfpr } else { vdfusedpr };
        let topvel = ((1.0 / (1.0 - vdfcalc)) * vhdam).min(vldam);
        let kenbl = 0.5 * wb * (topvel * topvel);
        let ke1nbl = (kenbl - kepunch).min(0.);
        let v1nbl = (ke1nbl / (0.5 * wb)).sqrt();
        let vnplugnbl = (wb / (wb + normplugwt)).sqrt() * v1nbl * obrad_cos;
        let vnblpr = vnplugnbl / obrad_cos;
        let kenblpr = 0.5 * wb * (vnblpr * vnblpr);
        let kenome = kenblpr * ((obrad).sin().powi(2) - (exrad).sin().powi(2));
        let ke2nbl = (kenblpr - kenome).min(0.);
        v2nbl = (ke2nbl / (0.5 * wb)).sqrt();
        let diff = (v2 * v2 - v2nbl * v2nbl).min(0.);
        vrpr = ((wb / (wb + bfract * deltaplugwt)) * diff).sqrt();
    }
    (v1, vnplug, vspr, v2, vrshatns, vrpr, v2nbl, bfract)
}
