import math
import re
from .constants import M


from .types import ArmorProps


def find_thickness(
    vs,
    d,
    ob,
    armor_id,
    plim,
    ald,
    bld,
    cld,
    wt,
    limit_type='vlmt',
    nsdamagl=20.0,
    aed=-1.0,
    bed=-1.0,
    ced=-1.0,
    ltcase=0,
    pdam=-1.0,
    **_
):
    def get_limit(t):
        from .constants import MS
        info = armor_info(armor_id, t)
        info_dict = info.asdict()
        sc = calc_sc(info_dict['ub'], d, armor_id)
        m_val, ms_val = calc_m_mshat(ob, M, MS)
        teff = t * info_dict['q']
        if limit_type == 'vlmt':
            return calc_vlmt(teff, d, plim, sc, m_val, wt)
        elif limit_type == 'vebl':
            return calc_ebl(
                teff, d, plim, sc, m_val, wt,
                ald, bld, cld, aed, bed, ced,
                ob, nsdamagl, ltcase, pdam
            )
        return 0.0

    low = 0
    high = 0
    for m in range(1, 600):
        mid = m / 10
        low = mid
        if get_limit(mid) > vs:
            break
        high = mid
    return (low + high) / 2


def get_shell_params(table_name, metadata=None, nation=None):
    from .projectiles.projectiles import get_proj_data
    
    # Base defaults
    params = {
        'd': 15.0, 'wt': 2000.0, 'plim': 1.0, 
        'ald': 0.00336, 'bld': 1.418, 'cld': 0.0091701, 'nsdamagl': 20.0
    }
    
    # 1. Extract caliber from name
    match_d = re.search(r'(\d+\.?\d*)"', table_name)
    if match_d:
        params['d'] = float(match_d.group(1))
    
    # 2. Extract weight from metadata if available
    if metadata and 'shell_props' in metadata:
        props = metadata['shell_props']
        mass_str = props.get('Mass', '')
        # Try to find something like "1,949-lb"
        match_wt = re.search(r'([\d,]+)-lb', mass_str)
        if match_wt:
            params['wt'] = float(match_wt.group(1).replace(',', ''))
    
    # 3. Match nation and project constants
    search_str = (table_name + " " + (nation if nation else "")).lower()
    
    nation_id = 0
    if 'us' in search_str or 'united_states' in search_str: nation_id = 1
    elif 'british' in search_str or 'britain' in search_str or 'uk' in search_str: nation_id = 2
    elif 'german' in search_str: nation_id = 3
    elif 'french' in search_str: nation_id = 4
    elif 'italian' in search_str: nation_id = 5
    elif 'japanese' in search_str: nation_id = 6
    elif 'austro-hungary' in search_str: nation_id = 7
    elif 'russian' in search_str: nation_id = 8
    
    # Try to identify specific projectile IDs if possible, otherwise use reasonable defaults
    proj_id = 1  # Default fallback
    if nation_id == 1: # US
        if 'mk 8' in search_str: proj_id = 20
        elif 'mk 5' in search_str: proj_id = 19
        elif 'special common' in search_str: proj_id = 13
        elif 'midvale' in search_str: proj_id = 9
        elif 'class a' in search_str: proj_id = 20
    elif nation_id == 2: # Britain
        if 'cardonald' in search_str: proj_id = 17
        elif 'mk 5a' in search_str: proj_id = 9
        elif 'mk 1a' in search_str: proj_id = 16
        elif 'cpc' in search_str: proj_id = 4
        elif 'cp' in search_str: proj_id = 3
    elif nation_id == 3: # Germany
        if 'l/4.4' in search_str or 'l/4,4' in search_str or '15"/47' in search_str: proj_id = 15
        elif 'l/3.5' in search_str or 'l/3,5' in search_str: proj_id = 8
    elif nation_id == 4: # France
        if '1940' in search_str or 'fpr8' in search_str: proj_id = 8
        elif '13.4"' in search_str: proj_id = 7
    elif nation_id == 6: # Japan
        if 'type 91' in search_str: proj_id = 10
        elif 'common' in search_str: proj_id = 6 # Using German default as per FH80 logic
    
    if nation_id > 0:
        data = get_proj_data(nation_id, proj_id)
        params.update({
            'plim': data.get('plim', 1.0),
            'ald': data.get('ald', 0.0),
            'bld': data.get('bld', 0.0),
            'cld': data.get('cld', 0.0),
            'nsdamagl': data.get('nsdamagl', 20.0),
            'aed': data.get('aed', -1.0),
            'bed': data.get('bed', -1.0),
            'ced': data.get('ced', -1.0),
            'ltcase': data.get('ltcase', 0),
            'pdam': data.get('pdam', -1.0)
        })
    
    return params


def nosedam_logic(nsdamagl, cmpnd, armr, ta, thnchl, softshat):
    #  FH80SBM2.BAS: SUB NOSEDAM
    ndap = nsdamagl
    if cmpnd == 1:
        ndap += 10
    elif armr in [3, 4]:
        if ta >= 8:
            ndap += 10
        elif thnchl == 1:
            ndap += (5 + 5 * ((ta - 5) / 3.0))
    elif thnchl == 1:
        ndap += 5
        
    if softshat == 1:
        ndap -= 5
        
    if ndap < 5 and nsdamagl > 0:
        ndap = 5
    if ndap < 0:
        ndap = 0
    return ndap


def promod_calc(ob, tcal, ltcase, ald, bld, cld, aed, bed, ced):
    #  FH80SBM1.BAS: SUB PROJQMODS
    lcdam = 0.5 if (ltcase == 2 and tcal > 0.67) else 0.0
    
    oprimel = min(ob, 60.0)
    oprimed = min(ob, 60.0)
    
    lcmod = lcdam * (tcal - 0.67)
    polmod = 1.0 + cld * oprimel - ald * tcal * (oprimel ** bld) - lcmod
    polmod = max(0.1, min(1.0, polmod))
    
    if aed < 0:
        poimod = polmod
    else:
        poimod = 1.0 + ced * oprimed - aed * tcal * (oprimed ** bed) - lcmod
        poimod = max(0.095, min(1.0, poimod))
        
    return polmod, poimod


def calc_vdf(
    thkthn,
    braik,
    ltcase,
    hard,
    armr,
    bend,
    cardonald,
    ob,
    vdfused_base
):
    #  FH80SBM1.BAS: SUB CALCVDF
    from .constants import VDFSTDWW1, VDFSTDWW2, VDFHARVEY
    
    if thkthn > 0 or (braik > 0 and ltcase == 2 and abs(hard) == 1):
        vdfstd = VDFSTDWW2
    elif armr in [3, 4]:
        vdfstd = VDFHARVEY
    else:
        vdfstd = VDFSTDWW1
        
    vdfused = vdfstd
    vdfbnd = 0
    if bend == 1 and cardonald == 0:
        obvdf = max(22.5, min(45.0, ob))
        vdfval = (math.pi / 2.0) * (2 * ((obvdf - 22.5) / 22.5) + 1)
        dif1, dif2 = 0.08, 0.01
        vdfbnd = (vdfused / (dif1 + dif2)) * (dif1 * (1 - math.sin(vdfval)) / 2.0 + dif2)
        
    return vdfstd, vdfused, vdfbnd


def modify_vdf(
    armr,
    ta,
    vdfbrk,
    vdfstd,
    vdfbnd,
    vdfused,
    vltru,
    vlnd,
    vlshat,
    vlshatmax,
    shatvdf,
    plim,
    ub,
    cart,
    softshat,
    vltruwk,
    swapflg,  # todo
    vhshat,
    vhshatmax
):
    #  FH80SBM2.BAS: SUB MODIFYVDF
    vdfusedpr = vdfused
    shatvdfpr = vdfused

    if armr in [3, 4]:
        vdfthin = 0 if ta >= 8 else (-0.023 * ta + 0.184)
        vdf_eff = vdfbrk + vdfthin
        vhtru = (1 - vdf_eff) * vltru
        vhnd = (1 - vdf_eff) * vlnd
        vhshat = int((1 - vdf_eff) * vlshat)
        vhshatmax = int((1 - vdf_eff) * vlshatmax)
        vdfusedpr = vdf_eff
        if vdf_eff < shatvdf:
            shatvdfpr = vdf_eff
    else:
        if vdfbnd == 0 and (vltru == vlnd): # Simplified BRAIK/LTCASE/HARD check
             vhtru = (1 - vdfstd) * vltru
             vhnd = (1 - vdfstd) * vlnd
        elif vdfbnd > 0:
            if ub > 45 and ub < 70 and cart == 0 and softshat == 1:
                vdf_eff = (vdfstd + vdfbnd) / 2.0
                vhtru = (1 - vdf_eff) * vltru
                vhnd = (1 - vdf_eff) * vlnd
                vdfusedpr = vdf_eff
            else:
                vhtru = (1 - vdfbnd) * vltru
                vhnd = (1 - vdfbnd) * vlnd
                vdfusedpr = vdfbnd
        else:
            vhtru = (1 - vdfbrk) * vltru
            vhnd = (1 - vdfbrk) * vlnd
            vhshat = int((1 - vdfbrk) * vlshat)
            vhshatmax = int((1 - vdfbrk) * vlshatmax)
            vdfusedpr = vdfbrk
            if vdfbrk < shatvdf:
                shatvdfpr = vdfbrk

    if plim < 0.85:
        vhtru = vhtru * (vltruwk / vltru)
        # if swapflg == 1: vltru = vltruwk # Handled in main loop
        
    return int(vhtru), int(vhnd), vhshat, vhshatmax, vdfusedpr, shatvdfpr


def shatrdam_logic(crvrl, braik, penflg, nsshat):
    #  FH80SBM2.BAS: SUB SHATRDAM
    if (crvrl == 1 and braik == 0) or (penflg == 2 and nsshat > 0 and nsshat != 2) or (nsshat == 2):
        return {'nsbrk': 2, 'brk': 0, 'bdydm': 0}
    elif penflg < 2 and nsshat > 0:
        return {'nsbrk': 2, 'brk': 2, 'bdydm': 2}
    else:
        return {'nsbrk': 2, 'brk': 1, 'bdydm': 2}


def shtrmult_select(armr, ta, softshat, hard, nsshat, ob):
    #  FH80SBM2.BAS: SUB SHTRMULTSELECT
    shatmult = 1.0
    if armr in [3, 4]:
        if ta < 8:
            shatmult = 1.25 - 0.03125 * ta
    elif softshat == 2 and abs(hard) == 1 and nsshat == 1 and ob <= 20.0:
        shatmult = 1.2
    return shatmult


def face_calc(armr, ta):
    #  FH80SBM1.BAS: SUB FACECALC
    ubcalc = 65
    if armr == 1: # GRUSON
        if ta <= 15.75:
            ubcalc = 45
        elif ta >= 33.07:
            ubcalc = 67
        else:
            ubcalc = int(45 + 22 * (ta - 15.75) / 17.32)
    elif armr in [3, 4]: # HARVEY
        ubcalc = int(100 * (1 - (1.25 / ta)))
    elif armr == 15:  # TERNI
        if ta < 6.2205:
            ubcalc = 50
        elif ta > 10.433:
            ubcalc = 70
        else:
            face = 3.1102 + 0.004682 * (ta - 6.2205)
            ubcalc = int(100 * (1 - (face / ta)))
    return ubcalc


def armor_info(armor, ta) -> ArmorProps:
    #  FH80SBM1.BAS line 555+ & FH80SBM2.BAS lines 229+
    q = 1.0  #  Default Q at top of table (line 572)
    ub = 65   #  Default UB at top of table (line 572)
    cartwl = 0
    cmpnd = 0
    softshat = 0
    thkthn = 0
    thnchl = 0
    qdam = None
    
    #  Harvey-specific dynamic parameters (Line 588+)
    tharveymax = min(ta, 20.0)
    qvelhthick = -0.027917 * tharveymax + 1.2525
    qvelhthin = (-0.035 * tharveymax + 1.28) * qvelhthick
    qvelhmult = qvelhthin if ta < 8 else qvelhthick

    if armor == 1:  #  GRUSON
        q = 0.617
        cartwl = 1
        ub = face_calc(armor, ta)
    elif armor == 2:  #  COMPOUND
        ub = 70
        q = 0.575
        qdam = 0.45
        cmpnd = 1
    elif armor == 3:  #  HARVEY MS
        qbase = 0.702
        q = qbase * 0.982 * (qvelhmult ** (1/1.21))
        qdam = 0.864 * q
        ub = face_calc(armor, ta)
        thnchl = 1 if ub > 75 else 0
    elif armor == 4:  #  HARVEY NI
        qbase = 0.724
        q = qbase * 0.982 * (qvelhmult ** (1/1.21))
        qdam = 0.864 * q
        ub = face_calc(armor, ta)
        thnchl = 1 if ub > 75 else 0
    elif armor == 5:  #  KCAA1892
        q = 0.632
    elif armor == 6:  #  KCAA1894
        q = 0.712
    elif armor == 7:  #  KCAA1906
        q = 0.828
    elif armor == 8:  #  KCAA1911
        q = 0.877 if ta < 8.11 else 0.828
    elif armor == 9:  #  KCNA1
        ub = 59
        q = 0.9
        thkthn = 1
    elif armor == 10:  #  KCNA2
        ub = 59
        q = 0.96
        softshat = 1
        thkthn = 1
    elif armor == 11:  #  AHKC
        q = 0.947
        softshat = 1
        thkthn = 1
    elif armor == 12:  #  BRWWIKC
        q = 0.85
        softshat = 2
        thkthn = 2
    elif armor == 13:  #  BR1922KC
        q = 0.9
        softshat = 2
        thkthn = 2
    elif armor == 14:  #  CA
        ub = 70
        q = 0.928
        softshat = 1
        thkthn = 1
    elif armor == 15:  #  TERNI
        q = 0.98
        ub = face_calc(armor, ta)
        softshat = 1
        thkthn = 1
    elif armor == 16:  #  VH
        q = 0.839
    elif armor == 17:  #  MNC
        ub = 18
        q = 0.881
        cartwl = 1
        softshat = 1
    elif armor == 18:  #  BTC
        ub = 85
        q = 0.889
        qdam = 0.85
        thnchl = 1
    elif armor == 19:  #  WWICLA
        q = 0.889
    elif armor == 20:  #  WWIICLA
        ub = 45
        softshat = 1
        thkthn = 1
    elif armor == 21:  #  WWIICLA2
        q = 1.025
        ub = 45
        softshat = 1
        thkthn = 1
    elif armor == 22:  #  AVE1898
        q = 0.787
        cartwl = 2
    elif armor == 23:  #  AVE1911
        q = 0.85
    elif armor == 24:  #  AVE1922
        q = 0.9
    elif armor == 25:  #  AVE1930
        softshat = 1
        thkthn = 1

    if qdam is None:
        qdam = q
        
    return ArmorProps(
        q=q,
        ub=ub,
        cartwl=cartwl,
        cmpnd=cmpnd,
        softshat=softshat,
        thkthn=thkthn,
        thnchl=thnchl,
        qdam=qdam
    )


def plug_calc(
    shat,
    cart,
    ta,
    d,
    obrad,
    vs,
    vlmt,
    vlshat,
    vltru,
    tpcal,
    thin,
    truthin
):
    #  FH80MAIN.BAS: SUB PLUGCALC
    if shat == 1:
        plugmult = 1.5
    elif cart == 1:
        plugmult = 2.0
    elif cart == 2:
        plugmult = 1.0 / math.cos(obrad)
        if plugmult > 2.0:
            plugmult = 2.0
    else:
        plugmult = 1.0
    
    rndplugwt = 0.011 * ta * (ta**2 + 4.5 * d * ta + 20.25 * (d**2)) * plugmult
    normplugwt = rndplugwt
    if (obrad * 57.29578) >= 45.0:
        normplugwt /= math.cos(2 * (obrad - 0.7853981))
    
    #  Mirroring exrad = 0 for now as per previous logic unless updated
    exrad = 0.0
    deltaplugwt = rndplugwt * ((1.0 / math.cos(exrad)) - 1.0)
    if vs < vlmt and ((shat == 1 and (obrad * 57.29578) >= 45.0) or shat == 0):
        deltaplugwt = 0.0
        
    if tpcal < thin and vs >= vlshat and vltru > vlshat:
        npwtpr = normplugwt / math.cos(obrad)
        if thin > tpcal > truthin:
            npwtpr = (npwtpr + normplugwt) / 2
        normplugwt = max(2 * normplugwt, npwtpr)
    
    totplugwt = normplugwt + deltaplugwt
    return normplugwt, deltaplugwt, totplugwt


def threshold_calc(
    thval,
    ob,
    shat,
    ob45,
    sncsmax,
    vlexrev,
    vhexrev,
    maxdiff,
    vlmt,
    vhol
):
    #  FH80SBM2.BAS: SUB THRESHOLDCALC
    thspd = 0.0
    if thval <= ob:
        exth = ob - thval
        if shat == 1 or (exth > 15.0 and ob > 15.0):
            temp0 = thval / 57.29578
            temp1 = temp0 / (1.0 + ob45)
            temp2 = math.sin(temp1) * math.cos(temp1)
            temp3 = sncsmax / temp2
            temp4 = 2.0 * temp3 - 1.0
            if temp4 < 0:
                temp4 = 0
            thspd = vlexrev * temp3 / math.sqrt(temp4)
            if thspd < vlexrev:
                thspd = vlexrev
        else:
            if ob <= 15.0:
                thvusd = thval
            else:
                thvusd = 15.0 - exth
            thspd = vlexrev - (thvusd / maxdiff) * (vlexrev - vhexrev)
        
        if abs(thspd - vlmt) < 0.5:
            thspd = vlmt
        if abs(thspd - vhol) < 0.5:
            thspd = vhol
    return thspd


def calc_sc(back, d, armr):
    #  FH80SBM1.BAS: SUB SCALEFACTOR
    if back > 90:
        az, bz, cz = 0.0, 1.0, 79.0
    elif back > 75:
        az, bz, cz = 6.65e-07, 5.35, 78.5
    elif back > 67.5:
        az, bz, cz = 0.00037, 3.23, 77.8
    elif back > 62:
        az, bz, cz = 0.003, 2.75, 77.7
    elif back > 52:
        az, bz, cz = 0.03, 2.1, 77.0
    elif back > 30:
        az, bz, cz = 1.0, 1.25, 67.0
    else:
        az, bz, cz = 10.57, 0.80625, 17.26
    
    sc = az * (d ** bz) + cz
    
    if armr in [3, 4]:
        scmod = 0.00027694 * (d ** 2.0291) - 0.0396135
        sc = sc * (1 + scmod)
    
    return sc


def calc_m_mshat(ob, m_table, ms_table):
    #  FH80SBM1.BAS: SUB SETOBMULT
    idx = int(ob / 5)
    frac = (ob - 5 * idx) / 5
    
    def interpolate(table):
        if ob < 70.0:
            point5 = 0.5
            if idx > 11:
                point5 = 0.0
            val = table[idx] + frac * (table[idx + 1] - table[idx]) + \
                  point5 * frac * (frac - 1) * (table[idx + 2] - 2 * table[idx + 1] + table[idx])
            return val
        elif abs(ob - 70.0) < 0.0001:
            return 8.0 # Approximate for M at 70
        else:
            return 100.0
            
    mo = interpolate(m_table)
    mshat = interpolate(ms_table)
    if ob > 70.0:
        mo = 100.0
        mshat = 100.0
    return mo, mshat


def calc_vlmt(
    teff,
    d,
    plim,
    sc,
    m_val,
    wt,
    polmod=1.0
):
    #  FH80MAIN.BAS: (TEFF * MO / (PENCONST# * PNL * POLMOD)) ^ VXP
    from .constants import VXP
    if d > 0 and plim > 0 and wt > 0:
        den = (wt / (d ** 3)) ** 0.2
        penconst = 1.9822e-06 * d * sc * den
        return (teff * m_val / (penconst * plim * polmod)) ** VXP
    return 0.0


def calc_vitru(teff, m_val, penconst, pni, poimod):
    #  FH80MAIN.BAS: VITRU = (TEFF * MO / (PENCONST# * PNI * POIMOD)) ^ VXP
    from .constants import VXP
    if pni > 0 and poimod > 0:
        return int((teff * m_val / (penconst * pni * poimod)) ** VXP)
    return 0


def calc_hbl(teff, d, plim, sc, ob, m_table, ms_table, wt):
    #  Simplified HBL for now, usually derived from VLMT with VDFSTD
    #  In FH80, VHOL is often VLMT * (1 - VDFSTD)
    #  For reproduction, we'll use the standard VLMT as a base.
    m_val, ms_val = calc_m_mshat(ob, m_table, ms_table)
    return calc_vlmt(teff, d, plim, sc, m_val, wt)


def calc_ebl(
    teff,
    d,
    plim,
    sc,
    m_val,
    wt,
    ald,
    bld,
    cld,
    aed,
    bed,
    ced,
    ob,
    nsdamagl=20.0,
    ltcase=0,
    pdam=-1.0
):
    #  FH80SBM1.BAS: PROJQMODS / POLMOD / POIMOD logic
    if d > 0 and plim > 0 and wt > 0:
        #  OPRIMEL (Obliquity Prime for NBL) and OPRIMED (for EBL)
        oprimel = max(0.0, ob - nsdamagl)
        if oprimel > 60.0:
            oprimel = 60.0
        
        tcal = teff / d
        
        #  LCDAM is 0.5 for Light-Case (LTCASE=2) shells
        lcdam = 0.5 if ltcase == 2 else 0.0
        lcmod = 0.0
        if tcal > 0.67:
            lcmod = lcdam * (tcal - 0.67)
            
        #  POLMOD (for penetration quality)
        polmod = 1.0 + cld * oprimel - ald * tcal * (oprimel ** bld) - lcmod
        polmod = max(0.1, min(1.0, polmod))
        
        #  POIMOD (for damage/effective limit)
        if aed < 0:
            poimod = polmod
        else:
            oprimed = oprimel  # Simplified mapping for reproduction
            poimod = 1.0 + ced * oprimed - aed * tcal * (oprimed ** bed) - lcmod
            poimod = max(0.1, min(1.0, poimod))
            
        #  PDAM sentinel logic
        pni = pdam
        if pni < 0 or pni > plim:
            pni = plim
            
        #  EBL uses POIMOD and PNI (damage quality)
        den = (wt / (d ** 3)) ** 0.2
        penconst = 1.9822e-06 * d * sc * den
        from .constants import VXP
        return (teff * m_val / (penconst * pni * poimod)) ** VXP
    return 0.0


def deflection_logic(
    ob,
    vs,
    vhol,
    vlmt,
    exmin,
    shat,
    hard,
    vhshat,
    vlshat
):
    #  todo: deflection_logic
    #  FH80MAIN.BAS lines 1195-1280 (SUB DEFLECCALC)
    if vs < vhol:
        return {'ex': -1.0, 'exrad': -1.0, 'obdf': -1.0, 'penflg': 0}
    
    penflg = 0
    ex = 0.0
    
    #  Mirroring SNCSMAX logic: max deflection at OB=45
    #  SNCSMAX = SIN(45)*COS(45) = 0.5
    sncsmax = 0.5
    
    if shat == 1:
        if vs >= vhshat and vs < vlshat:
            penflg = 1
    
    #  Deflection EX calculation
    if shat == 0 or (shat == 1 and hard == 2):
        if vs >= vhol and vs < vlmt:
            penflg = 1
            ex = exmin * (vs - vhol) / (vlmt - vhol)
        else:
            if ob > 15.0:
                #  Asymptotic approach to OB as velocity increases
                #  Approximate VRAT and OBDF logic from lines 1243-1250
                vrat = vs / vlmt
                #  Simplified deflection angle (obdf)
                obdf = (ob - exmin) / (vrat ** 2)
                ex = ob - obdf
            else:
                ex = ob
    else:
        #  Shattered deflection
        if ob > 0.005:
            vrat = vs / vhol
            obdf = (ob - exmin) / (vrat ** 2)
            ex = ob - obdf
        else:
            ex = 0.0
            
    exrad = ex / 57.29578
    obdf = ob - ex
    
    return {'ex': ex, 'exrad': exrad, 'obdf': obdf, 'penflg': penflg}


def shatter_logic(
    hard,
    ob,
    softshat,
    ta,
    d,
    caphd,
    nsdamagl,
    vs,
    obrad,
    cardonald
):
    #  todo: verify this later
    #  FH80MAIN.BAS lines 500+
    shat = 0
    nsshat = 0
    toothick = 1 if (ta / d) >= 0.67 else 0
    
    if hard in [0, -1]:
        shat = 1
    elif hard == 1:
        if ob > 20.0 or softshat == 1:
            shat = 1
    elif hard == 3:
        if softshat == 1 and toothick == 1 and ob > 30.0:
            shat = 1
    elif caphd == 1 and hard == 2:
        shat = 1
        
    if shat == 1:
        if hard == 1 and ((softshat == 2 and cardonald < 2) or softshat == 1) and ob <= 20.0:
            nsshat = 1
        elif hard == -1 and softshat == 0 and ob <= 20.0:
            nsshat = 4
            
    #  Nose-only shatter threshold logic (FH80MAIN.BAS lines 550+)
    if shat == 1 and nsshat == 0:
        if nsdamagl > 0 and ob <= 15.0:
            nsvalue = nsdamagl / 20.0
            minshvel = 1 + (math.sqrt(nsvalue) * 1170.0 * math.cos(obrad))
            if vs < minshvel:
                nsshat = 2

    if shat == 1:
        cart = 0

    return shat, nsshat, cart


def damage_logic(
    vs,
    vhol,
    vlmt,
    ob,
    armr,
    shat,
    softshat,
    curv,
    plim,
    pdam,
    cardonald,
    bend
):
    #  todo: damage_logic
    #  FH80MAIN.BAS lines 1294-1380 (DAMAGECALC, SHATRDAM, NOSEBROKE)
    #  Also incorporates refinements from nosedam_logic
    nsbrk = 0
    brk = 0
    bdydm = 0
    
    #  Broken projectile logic (BRAAK/BRK)
    #  ...
    obrk = 50.0 if armr == 2 else 40.0
    
    if vs >= vhol:
        if shat == 1:
            #  Shatter damage
            if ob <= 15.0:
                nsbrk = 1
            else:
                brk = 1
        else:
            #  Non-shatter damage
            if ob > obrk:
                if vs < vlmt:
                    brk = 1
                elif vs < vlmt * 1.2:
                    nsbrk = 1
                    
        #  Curved plate special rule
        if curv == 1 and ob > 45.0:
            if vs >= vhol and vs < vlmt:
                bdydm = 0  #  Curve eliminates body damage
                
    return {'nsbrk': nsbrk, 'brk': brk, 'bdydm': bdydm}


def post_impact_calc(
    vs,
    vhdam,
    vldam,
    wb,
    normplugwt,
    deltaplugwt,
    obrad,
    exrad,
    shat,
    vdfusedpr,
    shatvdfpr,
    nsbrk,
    brk
):
    #  FH80MAIN.BAS lines 1471-1545
    ketotal = 0.5 * wb * (vs ** 2)
    kepunch = 0.5 * wb * (vhdam ** 2)
    
    if ketotal <= kepunch:
        return {
            'v1': 0.0, 'vnplug': 0.0, 'vspr': 0.0, 'v2': 0.0, 
            'vrshatns': 0.0, 'vrpr': -1.0, 'v2nbl': 0.0, 'bfract': 1.0
        }

    ke1 = ketotal - kepunch
    v1 = math.sqrt(ke1 / (0.5 * wb))
    vnplug = math.sqrt(wb / (wb + normplugwt)) * v1 * math.cos(obrad)
    vspr = vnplug / math.cos(obrad)
    
    kevspr = 0.5 * wb * (vspr ** 2)
    keobmnsex = kevspr * (math.sin(obrad) ** 2 - math.sin(exrad) ** 2)
    ke2 = kevspr - keobmnsex
    if ke2 < 0:
        ke2 = 0
    v2 = math.sqrt(ke2 / (0.5 * wb))
    
    if brk > 0:
        bfract = 0.5
    elif nsbrk > 0:
        bfract = 0.667
    else:
        bfract = 1.0
        
    vrshatns = v2 * math.sqrt(wb / (wb + (1.0 - bfract) * deltaplugwt))
    
    vrpr = -1.0
    v2nbl = 0.0
    if vs >= vldam:
        vdfcalc = shatvdfpr if shat == 1 else vdfusedpr
        topvel = (1.0 / (1.0 - vdfcalc)) * vhdam
        if vldam < topvel:
            topvel = vldam
        
        kenbl = 0.5 * wb * (topvel ** 2)
        ke1nbl = kenbl - kepunch
        if ke1nbl < 0:
            ke1nbl = 0
        v1nbl = math.sqrt(ke1nbl / (0.5 * wb))
        vnplugnbl = math.sqrt(wb / (wb + normplugwt)) * v1nbl * math.cos(obrad)
        vnblpr = vnplugnbl / math.cos(obrad)
        
        kenblpr = 0.5 * wb * (vnblpr ** 2)
        kenome = kenblpr * (math.sin(obrad) ** 2 - math.sin(exrad) ** 2)
        ke2nbl = kenblpr - kenome
        if ke2nbl < 0:
            ke2nbl = 0
        v2nbl = math.sqrt(ke2nbl / (0.5 * wb))
        
        diff = v2 ** 2 - v2nbl ** 2
        if diff < 0:
            diff = 0
        vrpr = math.sqrt((wb / (wb + bfract * deltaplugwt)) * diff)
        
    return {
        'v1': v1, 'vnplug': vnplug, 'vspr': vspr, 'v2': v2,
        'vrshatns': vrshatns, 'vrpr': vrpr, 'v2nbl': v2nbl,
        'bfract': bfract
    }
