from facehard.projectiles.props.defaults import DEFAULT_1, DEFAULT_5, DEFAULT_6


#  FH80SBM1.BAS: GEPROJDATA
#  GCMN1: common with hood AFTER 1929
GCMN1 = DEFAULT_5.evolve(
    plim=0.86, pdam=0.768, ltcase=0,
    ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172,
    description='COMMON WITH HOOD ("GRUNDRING") AFTER 1929'
)

#  GCMN2: capped common
GCMN2 = DEFAULT_6.evolve(
    plim=0.86, pdam=0.768, ltcase=0,
    ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172,
    description="CAPPED COMMON (SPGR.M.BDZ.U.K.)"
)

GPR_1 = DEFAULT_1.evolve(
    description="AVE. OF GRUSON CHILLED CAST IRON AP SHOT & ALL COMMON SHELLS (1860-1890)"
)

#  Templates for Krupp AP variants (2-7)
_KRUPP_BASE = GPR_1.evolve(
    shatres=0, apcap=0, braak=2, plim=0.703, pdam=0.655, ltcase=1,
    ald=0.000143, bld=2.249, cld=0.00267, aed=0.000247, bed=2.129, ced=0.00172,
    critagl=0, nsdamagl=10, bend=0
)

GPR_2 = _KRUPP_BASE.evolve(description="KRUPP AP UP TO 1902")
GPR_3 = _KRUPP_BASE.evolve(shatres=1, plim=0.65, pdam=0.6, description="COMMON TO 1929")
GPR_4 = GPR_3.evolve(apcap=1, description="CAPPED COMMON")
GPR_5 = _KRUPP_BASE.evolve(apcap=1, description="15-28.3CM PSGR L/2,6")
GPR_6 = GPR_5.evolve(plim=0.794, pdam=0.754, description="15-30.5CM PSGR L/2,9")
GPR_7 = GPR_5.evolve(plim=0.695, pdam=0.645, description="17CM PSGR L/3")

GPR_8 = _KRUPP_BASE.evolve(
    apcap=3, braak=1, plim=0.877, pdam=0.754, ltcase=0,
    ald=0.00006, nsdamagl=15,
    description='28.3CM ("28CM") L/3,2, 30.5CM L/3,4, & 38CM L/3,5 PSGR.M.K. (1911-1918)'
)

GPR_9 = GCMN1
GPR_10 = GCMN2

GPR_11 = GCMN2.evolve(
    nsdamagl=15, plim=0.759, pdam=0.709, ltcase=1, apcap=2, shatres=0,
    ald=0.0000243, bld=2.477, cld=0.00307, braak=1,
    description="15CM PSGR.M.K. L/3,7 (1925)"
)

GPR_12 = GCMN2.evolve(
    nsdamagl=15, plim=0.794, pdam=0.754, ltcase=0, apcap=2, shatres=0,
    braak=1,
    description='28.3CM ("28CM") PSGR.M.K. L/3,7 (1928)'
)

_LATE_BASE = GPR_12.evolve(
    ald=0.00006891, bld=2.26, cld=0.00333, aed=0.0000971, bed=2.283, ced=0.0035,
    nsdamagl=25, apcap=2, shatres=0
)

GPR_13 = _LATE_BASE.evolve(plim=0.99, pdam=0.972, description="20.3/30.5CM PSGR")
GPR_14 = _LATE_BASE.evolve(plim=0.979, pdam=0.926, description="28.3CM PSGR")
GPR_15 = _LATE_BASE.evolve(plim=0.988, pdam=0.977, description="38CM PSGR")
GPR_16 = _LATE_BASE.evolve(plim=0.929, pdam=0.881, description="40.6CM PSGR")
GPR_17 = _LATE_BASE.evolve(plim=0.86, pdam=0.8, description="38/40.6CM COAST")
GPR_18 = _LATE_BASE.evolve(plim=0.9, pdam=0.86, description="53CM GERAT 36")
