from facehard.types import ProjectileProps


#  FH80SBM1.BAS: SUB ALLPROJDATA -> DEFAULT1-4
DEFAULT_1 = ProjectileProps(
    plim=0.6, pdam=0.5, shatres=2, apcap=0, critagl=0, nsdamagl=5,
    bend=0, cardonald=0, ltcase=1, ald=0.000143, bld=2.249, cld=0.00267,
    aed=-1, bed=-1, ced=-1, braak=1,
    description="UNCAPPED CHILLED CAST IRON SHOT/SHELL & ALL COMMON SHELLS (1860-1900)"
)

DEFAULT_2 = ProjectileProps(
    plim=0.6, pdam=0.5, shatres=2, apcap=1, critagl=0, nsdamagl=5,
    bend=0, cardonald=0, ltcase=1, ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172, braak=1,
    description="SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL"
)

DEFAULT_3 = ProjectileProps(
    plim=0.7, pdam=0.616, shatres=1, apcap=0, critagl=0, nsdamagl=15,
    bend=0, cardonald=0, ltcase=1, ald=0.0004301, bld=1.845, cld=0.0027,
    aed=0.03322, bed=1.172, ced=0.02222, braak=2,
    description="UNCAPPED AP SHOT/SHELL (NON-MIDVALE 1890-1910 & MIDVALE 1890-1895)"
)

DEFAULT_4 = ProjectileProps(
    plim=0.7, pdam=0.616, shatres=1, apcap=1, critagl=0, nsdamagl=15,
    bend=0, cardonald=0, ltcase=1, ald=0.0004301, bld=1.845, cld=0.0027,
    aed=0.03322, bed=1.172, ced=0.02222, braak=2,
    description="SOFT-CAPPED APC SHOT/SHELL (NON-MIDVALE 1896-1910)"
)

DEFAULT_5 = ProjectileProps(
    plim=0.86, pdam=0.768, shatres=1, apcap=-1, critagl=0, nsdamagl=15,
    bend=0, cardonald=0, ltcase=0, ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172, braak=1,
    description='COMMON WITH HOOD ("GRUNDRING") AFTER 1929'
)

DEFAULT_6 = ProjectileProps(
    plim=0.86, pdam=0.768, shatres=1, apcap=3, critagl=0, nsdamagl=15,
    bend=0, cardonald=0, ltcase=0, ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172, braak=1,
    description="CAPPED COMMON (SPGR.M.BDZ.U.K.)"
)

DEFAULT_7 = ProjectileProps(
    plim=0.795, pdam=0.7, shatres=1, apcap=3, critagl=0, nsdamagl=15,
    bend=0, cardonald=0, ltcase=0, ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172, braak=1,
    description="HARD-CAPPED SAPC (c.1909-45)"
)
