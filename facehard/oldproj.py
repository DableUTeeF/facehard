def get_proj_data(nation, proj):
    #  FH80SBM1.BAS: SUB ALLPROJDATA
    #  Start with a base set of values
    res = {
        'plim': 1.0, 'pdam': 1.0, 'shatres': 0, 'apcap': 2, 'critagl': 15,
        'nsdamagl': 15, 'bend': 0, 'cardonald': 0, 'ltcase': 0,
        'ald': 0.0, 'bld': 0.0, 'cld': 0.0, 'aed': -1, 'bed': -1, 'ced': -1, 'braak': 1
    }

    if nation == 1:  # US
        if proj == 1:
            res.update(get_default_proj(1))  # 1 UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(2))  # 2 SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL
        elif proj == 3:
            res.update(get_default_proj(3))  # 3 UNCAPPED AP SHOT/SHELL (NON-MIDVALE 1890-1910 & MIDVALE 1890-1895)
        elif proj == 4:
            res.update(get_default_proj(4))  # 4 SOFT-CAPPED APC SHOT/SHELL (NON-MIDVALE 1896-1910)
        elif proj == 5:  # 5 MIDVALE TOUGH-STEEL AP SHOT/SHELL 1895-1910
            res.update({'critagl': 5, 'braak': 1, 'shatres': 0, 'apcap': 0, 'nsdamagl': 15, 'plim': 0.7, 'ltcase': 0, 'bend': 2, 'pdam': -1, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'cardonald': 0})
        elif proj == 6:  # 6 MIDVALE TOUGH-STEEL SOFT-CAPPED APC SHOT/SHELL 1898-1910
            res.update({'critagl': 5, 'braak': 1, 'shatres': 0, 'apcap': 1, 'nsdamagl': 15, 'plim': 0.7, 'ltcase': 0, 'bend': 2, 'pdam': -1, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'cardonald': 0})
        elif proj == 7:  # 7 7/12/14" RAILROAD GUN BASE-FUZED WWI BOMBARDMENT/WWII CLASS 'B' LARGE-FILLER HE SHELLS
            res.update({'plim': 0.65, 'pdam': 0.6, 'ltcase': 2, 'critagl': 0, 'braak': 2, 'shatres': 1, 'apcap': 0, 'nsdamagl': 15, 'cardonald': 0, 'bend': 0, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172,
                        'ced': 0.02222})
        elif proj == 8:  # 8 SOFT-CAPPED NON-MIDVALE POST-1911 APC
            res.update({'critagl': 5, 'braak': 1, 'shatres': 0, 'apcap': 1, 'nsdamagl': 15, 'plim': 0.89, 'ltcase': 0, 'cardonald': 2, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 9:  # 9 SOFT-CAPPED MIDVALE UNBREAKABLE APC (1911 8" MARK 11 & POST-1916 12-16")
            res.update({'critagl': 5, 'braak': 0, 'shatres': 0, 'apcap': 1, 'nsdamagl': 15, 'plim': 1.0, 'ltcase': 0, 'cardonald': 2, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 10:  # 10 1921-35 A.C.D. APC (2-3% EX. D FILLER) ('MIDVALE ARMY 1921')
            res.update({'critagl': 10, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 15, 'plim': 0.94, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 11:  # 11 POST-1935 A.C.D. APC (1.4-2% EX. D FILLER)
            res.update({'critagl': 20, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 20, 'plim': 0.94, 'ltcase': 0, 'cardonald': 2, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 12:  # 12 POST-WWI BASE-FUZED COMMON (4-5% Ex. D FILLER w/WINDSCREEN & W/O HOOD)
            res.update({'critagl': 10, 'braak': 0, 'shatres': 1, 'apcap': 0, 'nsdamagl': 15, 'plim': 0.85, 'ltcase': 1, 'cardonald': 2, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 13:  # 13 POST-WWI BASE-FUZED 'SPECIAL' COMMON (3-4.4% EX. D FILLER W/HOOD & WINDSCREEN) (1930-45) (NOT 6" MK 27 OR 8" MK 15)
            res.update({'critagl': 15, 'braak': 0, 'shatres': 1, 'apcap': -1, 'nsdamagl': 15, 'plim': 0.9, 'ltcase': 0, 'cardonald': 2, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 14:  # 14 6" MK 27-1-6 BASE-FUZED 'SPECIAL' COMMON (2.1-2.4% EX. D FILLER W/HOOD) (1933)
            res.update({'critagl': 20, 'braak': 0, 'shatres': 0, 'apcap': -1, 'nsdamagl': 20, 'plim': 0.95, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 15:  # 15 8" MK 15-1 HARD-CAPPED BASE-FUZED 'SPECIAL' COMMON (4.4% EX. D FILLER) (1930)
            res.update({'critagl': 15, 'braak': 0, 'shatres': 1, 'apcap': 2, 'nsdamagl': 15, 'plim': 0.9, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 16:  # 16 3" MK 29-1/30-1 (to 1944) AND 8" MK 19-1-3 (to 1941) & A.C.D. MK 20-1 APC
            res.update({'critagl': 15, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 15, 'plim': 0.94, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 17:  # 17 8" MK 19-4-6 APC
            res.update({'critagl': 20, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 15, 'plim': 0.96, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 18:  # 18 6" MK 35-1 & 16" MK 8-1-5 (to 1944) APC
            res.update({'critagl': 20, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 20, 'plim': 0.9, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 19:  # 19 8" MK 21-1-4, 14" MK 16-1-6 (to 1944) & A.C.D. MK 20-1, AND 16" MK 5-1-4 (to 1944) & MK 5-6 (ex-A.C.D. MK 12-1 w/MK 21 BDF) APC
            res.update({'critagl': 25, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 25, 'plim': 0.94, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})
        elif proj == 20:  # 20 3" MK 29-2/30-2, 6" MK 35-9-11, 8" MK 21-5, 12" Mk 18-1, 14" MK 16-7-11, AND 16" MK 5-5 & MK 8-6-8 APC
            res.update({'critagl': 30, 'braak': 0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 30, 'plim': 1.0, 'ltcase': 0, 'cardonald': 0, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 0, 'pdam': -1})

    elif nation == 2:  # Britain
        if proj == 1:
            res.update(get_default_proj(1))  # 1 PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(3))  # 2 UNCAPPED STEEL AP SHOT/SHELL 0-6% BLACK-POWDER/HE FILLER (1890-1905)
        elif proj in [3, 4]:  # 3 CP / 4 CPC
            res.update({'apcap': (0 if proj == 3 else 1), 'plim': 0.728, 'pdam': 0.5, 'ltcase': 2, 'braak': 2, 'cardonald': 0, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0,
                        'nsdamagl': 15, 'bend': 0, 'shatres': 1})
        elif proj == 5:
            res.update(get_default_proj(4))  # 5 ORIGINAL 6-IN TO 12-IN APC 1905-1912
        elif proj == 6:  # 6 AVE 6-13.5" (LT) CAST-STEEL APC 1913-1918
            res.update({'apcap': 1, 'plim': 0.985, 'pdam': 0.985, 'ltcase': 0, 'braak': 1, 'cardonald': 0, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'nsdamagl': 15, 'bend': 0,
                        'shatres': 1})
        elif proj == 7:  # 7 13.5" (HY), 14", & 15" FORGED-STEEL APC 1913-1918
            res.update({'apcap': 1, 'plim': 1.0, 'pdam': 1.0, 'ltcase': 0, 'braak': 0, 'cardonald': 2, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'nsdamagl': 15, 'bend': 0,
                        'shatres': 1})
        elif proj == 8:  # 8 12" MK 7A APC
            res.update({'plim': 1.0, 'pdam': 1.0, 'critagl': 0, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'braak': 0,
                        'nsdamagl': 20})
        elif proj == 9:  # 9 13.5" (HVY), 14", & 15" MK 5A APC
            res.update(
                {'plim': 1.02, 'pdam': 1.02, 'critagl': 0, 'ald': 0.000454554, 'bld': 2.08917437, 'cld': 0.00514125, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'braak': 0,
                 'nsdamagl': 20})
        elif proj == 10:  # 10 15" MK 5A BLUE-BAND APC
            res.update({'plim': 1.02, 'pdam': 1.02, 'critagl': 15, 'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'braak': 0, 'nsdamagl': 20})
        elif proj == 11:  # 11 POST-WWI CPBC/SAP WITH HOOD
            res.update(
                {'shatres': 1, 'apcap': -1, 'plim': 0.9, 'pdam': 0.9, 'ald': 0.000184977, 'bld': 2.46, 'cld': 0.02549452, 'critagl': -33, 'cardonald': 0, 'ltcase': 1, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0, 'nsdamagl': 25})
        elif proj == 12:  # 12 8" SAPC
            res.update(
                {'shatres': 0, 'apcap': 2, 'plim': 0.93, 'pdam': 0.93, 'ald': 0.000000122, 'bld': 3.84, 'cld': 0.001118, 'critagl': -33, 'cardonald': 0, 'ltcase': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0, 'nsdamagl': 25})
        elif proj == 13:  # 13 9.2" GREEN BOY COAST DEFENSE 1919-1935
            res.update({'plim': 1.0, 'pdam': 0.99, 'critagl': 15, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'braak': 0,
                        'nsdamagl': 20})
        elif proj == 14:  # 14 9.2" COAST DEFENSE 1935-1950 (STILL 3.4% FILLER)
            res.update({'shatres': 0, 'apcap': 2, 'plim': 1.06, 'pdam': 1.06, 'ald': 0.000232273, 'bld': 2.00692, 'cld': 0.00096671, 'critagl': -41, 'cardonald': 0, 'ltcase': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0,
                        'nsdamagl': 25})
        elif proj == 15:  # 15 13.5" MK 1A APC
            res.update(
                {'shatres': 0, 'apcap': 2, 'plim': 1.01, 'pdam': 1.01, 'ald': 0.000184977, 'bld': 2.46, 'cld': 0.02549452, 'critagl': -38, 'cardonald': 0, 'ltcase': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0, 'nsdamagl': 25})
        elif proj == 16:  # 16 15" MK 1A APC
            res.update(
                {'shatres': 0, 'apcap': 2, 'plim': 1.05, 'pdam': 1.05, 'ald': 0.000184977, 'bld': 2.46, 'cld': 0.02549452, 'critagl': -38, 'cardonald': 0, 'ltcase': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0, 'nsdamagl': 25})
        elif proj == 17:  # 17 15" CARDONALD
            res.update(
                {'shatres': 0, 'apcap': 2, 'plim': 1.05, 'pdam': 1.05, 'ald': 0.000184977, 'bld': 2.46, 'cld': 0.02549452, 'critagl': -38, 'cardonald': 1, 'ltcase': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'bend': 1, 'braak': 0, 'nsdamagl': 25})

    elif nation == 3:  # Germany
        if proj == 1:
            res.update(get_default_proj(1))  # 1 AVE. OF GRUSON CHILLED CAST IRON AP SHOT & ALL COMMON SHELLS (1860-1890)
        elif proj in [2, 3, 4, 5, 6, 7]:  # 2 KRUPP AP UP TO 1902 / 3 COMMON TO 1929 / 4 CAPPED COMMON / 5 15-28.3CM PSGR L/2,6 / 6 15-30.5CM PSGR L/2,9 / 7 17CM PSGR L/3
            if proj == 2:
                res.update({'shatres': 0, 'apcap': 0, 'braak': 2, 'plim': 0.703, 'pdam': 0.655, 'ltcase': 1})
            elif proj == 3:
                res.update({'shatres': 1, 'apcap': 0, 'braak': 2, 'plim': 0.65, 'pdam': 0.6, 'ltcase': 1})
            elif proj == 4:
                res.update({'shatres': 1, 'apcap': 1, 'braak': 2, 'plim': 0.65, 'pdam': 0.6, 'ltcase': 1})
            elif proj == 5:
                res.update({'shatres': 0, 'apcap': 1, 'braak': 2, 'plim': 0.703, 'pdam': 0.655, 'ltcase': 1})
            elif proj == 6:
                res.update({'shatres': 0, 'apcap': 1, 'braak': 2, 'plim': 0.794, 'pdam': 0.754, 'ltcase': 1})
            elif proj == 7:
                res.update({'shatres': 0, 'apcap': 1, 'braak': 2, 'plim': 0.695, 'pdam': 0.645, 'ltcase': 1})
            res.update({'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267, 'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172, 'critagl': 0, 'nsdamagl': 10, 'cardonald': 0, 'bend': 0})
        elif proj == 8:  # 8 28.3CM ("28CM") L/3,2, 30.5CM L/3,4, & 38CM L/3,5 PSGR.M.K. (1911-1918)
            res.update(
                {'shatres': 0, 'apcap': 3, 'braak': 1, 'plim': 0.877, 'pdam': 0.754, 'ltcase': 0, 'ald': 0.00006, 'bld': 2.249, 'cld': 0.00267, 'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172, 'critagl': 0, 'nsdamagl': 15, 'cardonald': 0,
                 'bend': 0})
        elif proj == 9:
            res.update(get_default_proj(5))  # 9 COMMON WITH HOOD ("GRUNDRING") AFTER 1929
        elif proj == 10:
            res.update(get_default_proj(6))  # 10 38CM & PROJECTED 40.6CM CAPPED COMMON (SPGR.M.BDZ.U.K.)
        elif proj == 11:  # 11 15CM PSGR.M.K. L/3,7 (1925)
            res.update(
                {'nsdamagl': 15, 'plim': 0.759, 'pdam': 0.709, 'apcap': 2, 'ald': 0.0000243, 'bld': 2.477, 'cld': 0.00307, 'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172, 'critagl': 0, 'braak': 1, 'shatres': 0, 'cardonald': 0, 'bend': 0,
                 'ltcase': 1})
        elif proj == 12:  # 12 28.3CM ("28CM") PSGR.M.K. L/3,7 (1928)
            res.update(
                {'nsdamagl': 15, 'plim': 0.794, 'pdam': 0.754, 'apcap': 2, 'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267, 'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172, 'critagl': 0, 'braak': 1, 'shatres': 0, 'cardonald': 0, 'ltcase': 0,
                 'bend': 0})
        elif proj in [13, 14, 15, 16, 17, 18]:  # 13 20.3/30.5CM PSGR / 14 28.3CM PSGR / 15 38CM PSGR / 16 40.6CM PSGR / 17 38/40.6CM COAST / 18 53CM GERAT 36
            if proj == 13:
                res.update({'nsdamagl': 25, 'plim': 0.99, 'pdam': 0.972})
            elif proj == 14:
                res.update({'nsdamagl': 25, 'plim': 0.979, 'pdam': 0.926})
            elif proj == 15:
                res.update({'nsdamagl': 25, 'plim': 0.988, 'pdam': 0.977})
            elif proj == 16:
                res.update({'nsdamagl': 25, 'plim': 0.929, 'pdam': 0.881})
            elif proj == 17:
                res.update({'nsdamagl': 25, 'plim': 0.86, 'pdam': 0.8})
            elif proj == 18:
                res.update({'nsdamagl': 25, 'plim': 0.9, 'pdam': 0.86})
            res.update({'ald': 0.00006891, 'bld': 2.26, 'cld': 0.00333, 'aed': 0.0000971, 'bed': 2.283, 'ced': 0.0035, 'critagl': 0, 'braak': 1, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'cardonald': 0, 'bend': 0})

    elif nation == 4:  # France
        if proj == 1:
            res.update(get_default_proj(1))  # 1 UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1910)
        elif proj == 2:
            res.update(get_default_proj(2))  # 2 SOFT-CAPPED CHILLED CAST IRON APC SHOT/SHELL (1898-1910)
        elif proj == 3:
            res.update(get_default_proj(3))  # 3 UNCAPPED STEEL AP SHOT/SHELL
        elif proj == 4:
            res.update(get_default_proj(4))  # 4 SOFT-CAPPED SAPC (c.1900-c.1909)
        elif proj == 5:
            res.update(get_default_proj(7))  # 5 HARD-CAPPED SAPC (c.1909-45)
        elif proj == 6:
            res.update(get_default_proj(5))  # 6 USE UNCAPPED GERMAN SPGR.M.BDZ. (POST-1922)
        elif proj == 7:  # 7 33CM SAPC
            res.update({'ald': 0.00335, 'bld': 2.13, 'cld': 0.08701, 'critagl': 15, 'ltcase': 0, 'braak': 1, 'shatres': 0, 'apcap': 2, 'aed': -1, 'bed': -1, 'ced': -1, 'nsdamagl': 20, 'plim': 1.0, 'pdam': 1.0, 'cardonald': 0, 'bend': 0})
        elif proj == 8:  # 8 38CM FRENCH 1940 APC
            res.update({'ald': 0.00336, 'bld': 1.418, 'cld': 0.0091701, 'critagl': 20, 'ltcase': 0, 'braak': 1, 'shatres': 0, 'apcap': 2, 'aed': -1, 'bed': -1, 'ced': -1, 'nsdamagl': 20, 'plim': 1.0, 'pdam': 1.0, 'cardonald': 0, 'bend': 0})
        elif proj == 9:  # 9 38CM US CRUCIBLE STEEL COMPANY 380MM AP MK 1 SHELL FOR RICHELIEU
            res.update({'ald': 0, 'bld': 0, 'cld': 0, 'aed': -1, 'bed': -1, 'ced': -1, 'critagl': 30, 'braak': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'nsdamagl': 30, 'plim': 1.0, 'pdam': 1.0, 'cardonald': 0, 'bend': 0})

    elif nation == 5:  # Italy
        if proj == 1:
            res.update(get_default_proj(1))  # 1 AVE. PALLISER/GRUSON CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(3))  # 2 AVE. STEEL AP SHOT/SHELL (1890-1923)
        elif proj == 3:
            res.update(get_default_proj(4))  # 3 AVE. SOFT-CAPPED STEEL APC SHOT/SHELL (1905-1930)
        elif proj == 4:
            res.update(get_proj_data(2, 3))  # 4 AVE. BRITISH-TYPE UNCAPPED CP (LIGHT-CASE) (1900-23)
        elif proj == 5:
            res.update(get_proj_data(2, 4))  # 5 AVE. BRITISH-TYPE CPC (LIGHT-CASE) (1912-23)
        elif proj == 6:
            res.update(get_proj_data(2, 6))  # 6 AVE. BRITISH-TYPE IMPROVED 6-12" CAST-STEEL APC (1912-23)
        elif proj == 7:
            res.update(get_proj_data(2, 7))  # 7 AVE. BRITISH-TYPE IMPROVED 15" FORGED-STEEL APC FOR PROPOSED 1914 BB
        elif proj == 8:
            res.update(get_proj_data(2, 8))  # 8 AVE. BRITISH-12"-MARK-7A-TYPE POST-JUTLAND APC (1923-30)
        elif proj == 9:
            res.update(get_proj_data(2, 9))  # 9 AVE. BRITISH-15"-MARK 5A-TYPE POST-JUTLAND APC FOR PROPOSED 1914 BB
        elif proj == 10:
            res.update(get_default_proj(5))  # 10 ITALIAN POST-1930 UNCAPPED COMMON (SAP) (EST. USING KRUPP 20.3CM SPGR.M.BDZ. W/'GRUNDRING')
        elif proj == 11:
            res.update(get_default_proj(6))  # 11 ITALIAN POST-1930 HARD-CAPPED COMMON (SAPC) (EST. USING KRUPP 38CM SPGR.M.BDZ.U.K.)
        elif proj == 12:  # 12 ITALIAN POST-1930 15-38CM APC (EST. BASED ON BRITISH 15" MK 5A IMPROVMENTS)
            res.update(
                {'plim': 1.02, 'pdam': 1.02, 'ald': 0.0081984, 'bld': 1.119507, 'cld': 0.005032, 'aed': -1, 'bed': -1, 'ced': -1, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'ltcase': 0, 'critagl': 25, 'braak': 0, 'nsdamagl': 20})

    elif nation == 6:  # Japan
        if proj == 1:
            res.update(get_default_proj(1))  # 1 PALLISER CHILLED CAST IRON AP SHOT/SHELL & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(3))  # 2 AVERAGE STEEL AP SHOT/SHELL (0-6% FILLER)
        elif proj == 3:
            res.update(get_default_proj(4))  # 3 SOFT-CAPPED APC SHOT/SHELL (0-6% FILLER)
        elif proj in [4, 5, 6]:  # 4 USING BRITISH CP (9-10% FILLER) / 5 USING BRITISH CPC (9-10% FILLER) / 6 USING 14-INCH BRITISH PRE-JUTLAND APC 1912-1921
            if proj == 4:
                res.update({'apcap': 0, 'braak': 2, 'ltcase': 2, 'plim': 0.728, 'pdam': 0.5})
            elif proj == 5:
                res.update({'apcap': 1, 'braak': 2, 'ltcase': 2, 'plim': 0.728, 'pdam': 0.5})
            elif proj == 6:
                res.update({'apcap': 1, 'braak': 1, 'ltcase': 0, 'plim': 0.985, 'pdam': 0.985})
            res.update({'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'shatres': 1, 'critagl': 0, 'nsdamagl': 15, 'cardonald': 0, 'bend': 0})
        elif proj in [7, 8]:  # 7 14-IN BRITISH 'MK 5' APC (JAPANESE COPY) / 8 20CM, 36CM, & 41CM MK 6/TYPE 88 APC
            res.update(
                {'plim': 1.02, 'pdam': 1.01, 'ald': 0.0081984, 'bld': 1.119507, 'cld': 0.005032, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'cardonald': 0, 'bend': 0, 'shatres': 0, 'apcap': 2, 'critagl': 15, 'braak': 1, 'nsdamagl': 20,
                 'ltcase': 0})
        elif proj == 9:  # 9 ALL CAPPED TYPE 91 AP (APC)
            res.update(
                {'aed': 0.00104, 'bed': 1.773, 'ced': 0.00823, 'ltcase': 0, 'critagl': 0, 'shatres': 0, 'nsdamagl': 15, 'pdam': 0.85, 'ald': 0.00336, 'bld': 1.418, 'cld': 0.0091701, 'braak': 1, 'apcap': 2, 'plim': 0.945, 'cardonald': 0,
                 'bend': 0})
        elif proj == 10:  # 10 ALL UNCAPPED TYPE 91 AP (SAP)
            res.update(
                {'aed': -1, 'bed': -1, 'ced': -1, 'critagl': 15, 'shatres': 1, 'nsdamagl': 20, 'pdam': 0.945, 'ltcase': 1, 'ald': 0.00336, 'bld': 1.418, 'cld': 0.0091701, 'braak': 1, 'apcap': 2, 'plim': 0.945, 'cardonald': 0, 'bend': 0})

    elif nation == 7:  # Austro-Hungary
        if proj == 1:
            res.update(get_default_proj(1))  # 1 CHILLED CAST IRON AP SHOT/SHELL & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(2))  # 2 SOFT-CAPPED CHILLED CAST IRON AP SHOT
        elif proj == 3:
            res.update(get_default_proj(3))  # 3 AVERAGE STEEL AP SHOT/SHELL (1890-1908)
        elif proj == 4:
            res.update(get_default_proj(4))  # 4 AVERAGE SOFT-CAPPED STEEL APC SHOT/SHELL (1898-1908)
        elif proj == 5:  # 5 SKODA BRITISH-TYPE CP (9-10% FILLER) (UNCAPPED) (1895-1918)
            res.update({'apcap': 0, 'plim': 0.728, 'pdam': 0.5, 'ltcase': 2, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'braak': 2, 'nsdamagl': 15, 'cardonald': 0, 'bend': 0,
                        'shatres': 1})
        elif proj == 6:
            res.update(get_default_proj(6))  # 6 'TOUGH'-CAPPED AP SHELL/COMMON (4-6% FILLER) (E.GR.) (1909-18)
        elif proj == 7:  # 7 SKODA BRITISH-TYPE (BUT TOUGH-CAPPED) CPC (9-10% FILLER)(Z.GR.)(1909-1918)
            res.update({'apcap': 3, 'plim': 0.728, 'pdam': 0.5, 'ltcase': 2, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'braak': 2, 'nsdamagl': 15, 'cardonald': 0, 'bend': 0,
                        'shatres': 1})
        elif proj == 8:  # 8 SKODA WWI TOUGH-CAPPED APC (P.GR.) (1909-1918)
            res.update({'plim': 0.83, 'pdam': 0.78, 'ltcase': 0, 'ald': 0.000143, 'bld': 2.24, 'cld': 0.00267, 'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172, 'apcap': 3, 'critagl': 0, 'nsdamagl': 15, 'braak': 1, 'cardonald': 0, 'bend': 0,
                        'shatres': 0})

    elif nation == 8:  # Russia
        if proj == 1:
            res.update(get_default_proj(1))  # 1 UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1900)
        elif proj == 2:
            res.update(get_default_proj(2))  # 2 SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL (1896-1900)
        elif proj == 3:
            res.update(get_default_proj(3))  # 3 UNCAPPED AP SHOT/SHELL (1890-c1905)
        elif proj == 4:
            res.update(get_default_proj(4))  # 4 SOFT-CAPPED APC SHOT/SHELL (1896-c1905)
        elif proj == 5:  # 5 UNCAPPED M190X-QUALITY STEEL AP SHELL
            res.update(
                {'plim': 1.02, 'pdam': 1.02, 'critagl': 0, 'ald': 0.000454554, 'bld': 2.08917437, 'cld': 0.00514125, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'apcap': 0, 'shatres': 1, 'cardonald': 0, 'bend': 0, 'ltcase': 0, 'braak': 0,
                 'nsdamagl': 20})
        elif proj == 6:  # 6 'TOUGH'-CAPPED M190X STEEL APC SHELL
            res.update(
                {'plim': 1.02, 'pdam': 1.02, 'critagl': 0, 'ald': 0.000454554, 'bld': 2.08917437, 'cld': 0.00514125, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'apcap': 3, 'shatres': 0, 'cardonald': 0, 'bend': 0, 'ltcase': 0, 'braak': 0,
                 'nsdamagl': 20})
        elif proj == 7:  # 7 UNCAPPED M190X COMMON
            res.update(
                {'apcap': 0, 'plim': 0.728, 'pdam': 0.5, 'ltcase': 2, 'braak': 1, 'cardonald': 0, 'shatres': 1, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'nsdamagl': 15,
                 'bend': 0})
        elif proj == 8:  # 8 'TOUGH'=CAPPED M190X COMMON
            res.update(
                {'apcap': 3, 'plim': 0.728, 'pdam': 0.5, 'ltcase': 2, 'braak': 1, 'cardonald': 0, 'shatres': 0, 'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027, 'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222, 'critagl': 0, 'nsdamagl': 15,
                 'bend': 0})

    #  Map CAPHD for Japanese shells (FH80SBM2.BAS)
    res['caphd'] = 0
    if nation == 6:
        if proj in [4, 5, 6]:
            res['caphd'] = 1
        elif proj in [7, 8, 9, 10]:
            res['caphd'] = 2

    return res


def get_default_proj(type_num):
    data = {
        'plim': 1.0, 'pdam': 1.0, 'shatres': 0, 'apcap': 2, 'nsdamagl': 15,
        'ltcase': 1, 'aed': -1, 'bed': -1, 'ced': -1,
        'ald': 0.0, 'bld': 0.0, 'cld': 0.0,
        'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
    }

    if type_num == 1:  # DEFAULT1
        data.update({
            'plim': 0.6, 'pdam': 0.5, 'shatres': 2, 'apcap': 0, 'nsdamagl': 5, 'ltcase': 1,
            'aed': -1, 'bed': -1, 'ced': -1,
            'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267,
            'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
        })
    elif type_num == 2:  # DEFAULT2
        data.update({
            'plim': 0.6, 'pdam': 0.5, 'shatres': 2, 'apcap': 1, 'nsdamagl': 5, 'ltcase': 1,
            'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172,
            'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267,
            'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
        })
    elif type_num == 3:  # DEFAULT3
        data.update({
            'ltcase': 1, 'apcap': 0, 'bend': 0, 'plim': 0.7, 'pdam': 0.616,
            'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027,
            'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222,
            'critagl': 0, 'cardonald': 0, 'braak': 2, 'shatres': 1, 'nsdamagl': 15
        })
    elif type_num == 4:  # DEFAULT4
        data.update({
            'ltcase': 1, 'apcap': 1, 'bend': 0, 'plim': 0.7, 'pdam': 0.616,
            'ald': 0.0004301, 'bld': 1.845, 'cld': 0.0027,
            'aed': 0.03322, 'bed': 1.172, 'ced': 0.02222,
            'critagl': 0, 'cardonald': 0, 'braak': 2, 'shatres': 1, 'nsdamagl': 15
        })
    elif type_num == 5:  # DEFAULT5
        data.update({
            'plim': 0.86, 'pdam': 0.768, 'ltcase': 0, 'shatres': 1, 'apcap': -1, 'nsdamagl': 15,
            'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172,
            'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267,
            'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
        })
    elif type_num == 6:  # DEFAULT6
        data.update({
            'plim': 0.86, 'pdam': 0.768, 'ltcase': 0, 'shatres': 1, 'apcap': 3, 'nsdamagl': 15,
            'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172,
            'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267,
            'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
        })
    elif type_num == 7:  # DEFAULT7
        data.update({
            'plim': 0.795, 'pdam': 0.7, 'shatres': 1, 'apcap': 3, 'nsdamagl': 15, 'ltcase': 0,
            'aed': 0.000247, 'bed': 2.129, 'ced': 0.00172,
            'ald': 0.000143, 'bld': 2.249, 'cld': 0.00267,
            'critagl': 0, 'braak': 1, 'cardonald': 0, 'bend': 0
        })
    return data
