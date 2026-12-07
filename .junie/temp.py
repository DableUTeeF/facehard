from facehard.calculations import calc_vlmt, calc_sc, armor_info, calc_m_mshat, find_thickness
from facehard.constants import M, MS, Armor

def debug():
    # US 16/45 Mk 8 (Target V=2300, 2700lb, D=16, Raw T=26.6)
    d = 16.0
    wt = 2700.0
    plim = 1.0
    ob = 0.0
    vs = 2300.0
    
    # Try different Q values for ID 20 (WWIICLA)
    for q_test in [1.0, 0.95, 0.928, 0.889]:
        # Manual v_calc logic
        ub = 45
        sc = calc_sc(ub, d, 20)
        teff = 26.6 * q_test
        m_val, _ = calc_m_mshat(ob, M, MS)
        
        v_calc = calc_vlmt(teff, d, plim, sc, m_val, wt)
        print(f"US 16/45 Mk 8 (Q={q_test:.3f}) -> Calc V: {v_calc:.2f} (Target: {vs})")

    # French 13.4 (Target V=2559, 1268lb, D=13.4, Raw T=13.2)
    d_fr = 13.4
    wt_fr = 1268.0
    vs_fr = 2559.0
    raw_t_fr = 13.2
    # Terni (ID 15) uses dynamic UB/Q
    info_fr = armor_info(15, raw_t_fr)
    sc_fr = calc_sc(info_fr['ub'], d_fr, 15)
    teff_fr = raw_t_fr * info_fr['q']
    v_calc_fr = calc_vlmt(teff_fr, d_fr, 1.0, sc_fr, 1.0, wt_fr)
    print(f"French 13.4 (T={raw_t_fr}, Q={info_fr['q']:.3f}, UB={info_fr['ub']}) -> Calc V: {v_calc_fr:.2f} (Target: {vs_fr})")

if __name__ == "__main__":
    debug()
