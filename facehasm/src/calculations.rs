pub fn calc_sc(back:f64, d:f64, harveyize: bool) -> f64 {
    let az: f64;
    let bz: f64;
    let cz: f64;
    if back > 90. {
        az = 0.0;
        bz = 1.0;
        cz = 79.0;
    }
    else if back > 75. {
        az = 6.65e-07;
        bz = 5.35;
        cz = 78.5;
    }
    else if back > 67.5 {
        az = 0.00037;
        bz = 3.23;
        cz = 77.8;
    }
    else if back > 62. {
        az = 0.003;
        bz = 2.75;
        cz = 77.7;
    }
    else if back > 52. {
        az = 0.03;
        bz = 2.1;
        cz = 77.0;
    }
    else if back > 30. {
        az = 1.0;
        bz = 1.25;
        cz = 67.0;
    }
    else {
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

pub fn calc_m_mshat(ob: f64, m_table: &[f64], ms_table: &[f64]) -> (f64, f64){
    let idx: i32 = (ob / 5.) as i32;
    let frac: f64 = (ob - 5. * idx as f64) / 5.;

    let interpolate = |table: &[f64]| -> f64 {
        if ob < 70.0 {
            let mut point5 = 0.5;
            if idx > 11 {
                point5 = 0.0
            }
            let val = table[idx as usize] + frac * (table[(idx + 1) as usize] - table[idx as usize]) + point5 * frac * (frac - 1.) *
                (table[(idx + 2)as usize] - 2. * table[(idx + 1)as usize] + table[idx as usize]);
            val
        }
        else if (ob-70.).abs() < 0.0001{
            8.0
        }
        else {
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

pub fn shatter_logic(hard: i32, ob: f64, softshat: i32, ta: f64, d: f64, caphd: f64, nsdamagl: f64, vs: f64, obrad: f64, cardonald: i32) -> (i32, i32){
    let mut shat = 0;
    let mut nsshat = 0;
    let toothick = if (ta / d) >= 0.67 { 1 } else { 0 };
    if hard == 0 || hard == -1 {
        shat = 1;
    }
    else if hard == 1 {
        if ob > 20.0 || softshat == 1{
            shat = 1;
        }
    }
    else if caphd == 1. && hard == 2 {
        shat = 1;
    }

    if shat == 1 {
        if hard == 1 && ((softshat == 2 && cardonald < 2) || softshat == 1) && ob <= 20.0
        {
            nsshat = 1
        }
        else if hard == -1 && softshat == 0 && ob <= 20.0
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

