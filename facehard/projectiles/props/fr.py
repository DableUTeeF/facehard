from facehard.projectiles.props.defaults import DEFAULT_1, DEFAULT_2, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_7


#  FH80SBM1.BAS: FRPROJDATA
#  FCMN: use UNCAPPED GERMAN SPGR.M.BDZ. (POST-1922)
FCMN = DEFAULT_5.evolve(
    plim=0.86, pdam=0.768, ltcase=0,
    ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172,
    description="USE UNCAPPED GERMAN SPGR.M.BDZ. (POST-1922)"
)

FPR_1 = DEFAULT_1.evolve(
    description="UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1910)"
)

FPR_2 = DEFAULT_2.evolve(
    description="SOFT-CAPPED CHILLED CAST IRON APC SHOT/SHELL (1898-1910)"
)

FPR_3 = DEFAULT_3.evolve(
    description="UNCAPPED STEEL AP SHOT/SHELL"
)

FPR_4 = DEFAULT_4.evolve(
    description="SOFT-CAPPED SAPC (c.1900-c.1909)"
)

FPR_5 = DEFAULT_7.evolve(
    description="HARD-CAPPED SAPC (c.1909-45)"
)

FPR_6 = FCMN

FPR_7 = FPR_5.evolve(
    ald=0.00335, bld=2.13, cld=0.08701, critagl=15, braak=1, nsdamagl=20,
    plim=1.0, pdam=1.0, apcap=2, shatres=0, aed=-1, bed=-1, ced=-1,
    description="33CM SAPC"
)

FPR_8 = FPR_7.evolve(
    ald=0.00336, bld=1.418, cld=0.0091701, critagl=20, nsdamagl=20,
    apcap=2, shatres=0, aed=-1, bed=-1, ced=-1,
    description="38CM FRENCH 1940 APC"
)

FPR_9 = FPR_8.evolve(
    ald=0, bld=0, cld=0, critagl=30, braak=0, nsdamagl=30,
    apcap=2, shatres=0, aed=-1, bed=-1, ced=-1,
    description="38CM US CRUCIBLE STEEL COMPANY 380MM AP MK 1 SHELL FOR RICHELIEU"
)
