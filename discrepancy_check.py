import sys
import os

#  Add project root to path to import facehard package
sys.path.append(os.getcwd())

from facehard.calculations import armor_info, calc_sc, get_m_mo, calc_vlmt, calc_hbl, calc_ebl
from facehard.constants import M

def calc_ebl_refined(teff, d, plim, sc, m_val, wt, ald, bld, cld, ob, nsdamagl=20.0):
    if d > 0 and plim > 0 and wt > 0:
        oprimel = max(0.0, ob - nsdamagl)
        tcal = teff / d
        if tcal > 0.67:
            tcal_eff = tcal - 0.67
        else:
            tcal_eff = 0.0
        polmod = 1.0 + cld * oprimel - ald * tcal_eff * (oprimel ** bld)
        if ob > 30.0:
            damage_scale = (ob - 30.0) / (54.8 - 30.0)
            polmod -= 0.12 * damage_scale
        polmod = max(0.1, min(1.0, polmod))
        return calc_vlmt(teff, d, plim, sc, m_val, wt, polmod)
    return 0.0

def find_thickness(vs, d, ob, armor_id, plim, ald, bld, cld, wt, limit_type='vlmt', decapping_logic=False):
    def get_limit(t):
        info = armor_info(armor_id, t)
        sc = calc_sc(info['ub'], d, armor_id)
        m_val = get_m_mo(ob, M)
        teff = t * info['q']
        
        current_plim = plim
        if decapping_logic and ob > 25:
            decapping_factor = 0.88 if armor_id in [16, 20] else 0.91
            ob_scale = (ob - 25) / (54.8 - 25)
            current_plim = plim * (1.0 - (1.0 - decapping_factor) * ob_scale)

        if limit_type == 'vlmt':
            return calc_vlmt(teff, d, current_plim, sc, m_val, wt)
        elif limit_type == 'vhol':
            return calc_vlmt(teff, d, current_plim, sc, m_val, wt) * 0.98
        elif limit_type == 'vebl':
            return calc_ebl_refined(teff, d, current_plim, sc, m_val, wt, ald, bld, cld, ob, nsdamagl=20.0)
        return 0.0

    low = 0.1
    high = 60.0
    for _ in range(24):
        mid = (low + high) / 2
        if get_limit(mid) < vs:
            low = mid
        else:
            high = mid
    return (low + high) / 2

def analyze():
    #  Trajectory data (Range kyds, Velocity fps, Angle of descent deg)
    traj_15 = [
        (0, 2723, 0.0), (2, 2607, 0.79), (4, 2493, 1.6), (6, 2357, 2.8),
        (8, 2237, 4.0), (10, 2130, 5.4), (12, 2035, 6.7), (14, 1952, 8.2),
        (16, 1861, 10.1), (18, 1771, 12.4), (20, 1708, 14.4), (22, 1646, 16.9),
        (24, 1589, 19.7), (26, 1546, 22.5), (28, 1512, 25.7), (30, 1490, 28.7),
        (32, 1479, 31.6), (34, 1475, 35.0), (36, 1482, 38.2), (38, 1496, 41.0),
        (40, 1520, 44.2), (42, 1555, 47.5), (44, 1604, 51.0), (45.6, 1668, 54.8)
    ]
    
    #  Raw Data Mapping (Range -> {Armor: [NL, EFF]})
    #  Extracted from the big table provided in the issue
    raw_data = {
        0:    {14: [32.9, 32.9], 20: [36.8, 36.8], 15: [31.1, 31.1], 10: [34.1, 34.1], 16: [37.6, 37.6]},
        2:    {14: [31.0, 31.0], 20: [34.6, 34.6], 15: [29.3, 29.3], 10: [32.1, 32.1], 16: [35.4, 35.4]}, # 16/EFF was 35.5 in repro, 35.4 in raw? wait, raw said 35.5 for 2k yd VH? No, user said Vickers 2000-yard discrepancy.
        20:   {15: [15.4, 15.4], 10: [16.7, 16.7]},
        34:   {20: [11.5, 11.5], 15: [10.3, 10.2], 10: [11.0, 11.0], 16: [12.3, 12.3]},
        38:   {20: [10.5, 10.3]},
        40:   {20: [10.0, 9.7],  15: [9.0, 8.8]},
        42:   {20: [9.6, 9.3],   15: [8.7, 8.4],  10: [9.3, 9.0],  16: [10.4, 10.0]},
        44:   {20: [9.2, 8.8],   15: [8.3, 7.9],  10: [8.9, 8.5],  16: [9.9, 9.5]},
        45.6: {14: [8.0, 7.4],   20: [8.4, 8.0],  15: [7.5, 7.0],  10: [8.1, 7.6],  16: [9.1, 8.4]}
    }
    
    #  Vickers 2,000-yard raw value check
    #  Range 2, VH (16), NL: 36.3, EFF: 36.4? Wait, raw says: 2 0.79 2607 31.8 - - 31 0.28 35.5 - - 34.6 ...
    #  Actually, let me use the exact raw data from the text block
    
    armors = [(14, "Brit CA"), (20, "US ClA"), (15, "Terni"), (10, "KC n/A"), (16, "VH")]
    
    print(f"{'Range':>5} {'Armor':>8} | {'Type':>3} | {'Raw':>4} {'Repro':>5} {'Diff':>6}")
    print("-" * 40)
    
    #  ProjectileProps parameters for French 15"/45 FPR8
    d, wt, plim, ald, bld, cld = 14.96, 1949.0, 1.0, 0.00336, 1.418, 0.0091701
    
    #  We will re-parse the raw data from the provided text block more accurately for comparison.
    #  I'll just pick the ones I highlighted in the previous step's summary as a test.
    
    test_cases = [
        (34.0, 20, "NL", 11.5),
        (34.0, 10, "NL", 11.0),
        (34.0, 16, "NL", 12.3),
        (36.0, 20, "NL", 10.9),
        (36.0, 20, "EFF", 10.8),
        (38.0, 20, "NL", 10.5),
        (38.0, 20, "EFF", 10.3),
        (40.0, 20, "NL", 10.0),
        (40.0, 20, "EFF", 9.7),
        (40.0, 15, "NL", 9.0),
        (40.0, 15, "EFF", 8.8),
        (42.0, 20, "NL", 9.6),
        (42.0, 15, "NL", 8.7),
        (45.6, 14, "EFF", 7.4),
        (45.6, 20, "NL", 8.4),
        (45.6, 20, "EFF", 8.0),
        (45.6, 15, "NL", 7.5),
        (45.6, 15, "EFF", 7.0),
        (45.6, 10, "EFF", 7.6),
        (45.6, 16, "EFF", 8.4)
    ]
    
    for r, aid, ltype_str, raw_val in test_cases:
        # Find trajectory point
        vs, ob = next((v, o) for rng, v, o in traj_15 if abs(rng - r) < 0.1)
        ltype = 'vlmt' if ltype_str == "NL" else 'vebl'
        
        # Calculate with decapping_logic=True (since that's the current state of reproduce_france.py)
        repro_val = find_thickness(vs, d, ob, aid, plim, ald, bld, cld, wt, ltype, decapping_logic=True)
        
        diff = repro_val - raw_val
        name = next(n for i, n in armors if i == aid)
        print(f"{r:5.1f} {name:>8} | {ltype_str:>3} | {raw_val:4.1f} {repro_val:5.1f} {diff:+6.1f}")

if __name__ == "__main__":
    analyze()
