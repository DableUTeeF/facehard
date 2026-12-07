from facehard.projectiles.props.defaults import (
    DEFAULT_1, DEFAULT_2, DEFAULT_3, DEFAULT_4
)


#  FH80SBM1.BAS: RUPROJDATA
RPR_1 = DEFAULT_1.evolve(description="PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)")
RPR_2 = DEFAULT_2.evolve(
    description="SOFT-CAPPED CHILLED CAST IRON SHOT/SHELL (1896-1900)"
)

RPR_3 = DEFAULT_3.evolve(
    description="UNCAPPED AP SHOT/SHELL (1890-c1905)"
)

RPR_4 = DEFAULT_4.evolve(
    description="SOFT-CAPPED APC SHOT/SHELL (1896-c1905)"
)

RPR_5 = DEFAULT_1.evolve(
    plim=1.02, pdam=1.02, critagl=0, shatres=1, apcap=0, braak=0, ltcase=0, nsdamagl=20,
    ald=0.000454554, bld=2.08917437, cld=0.00514125, aed=0.03322, bed=1.172, ced=0.02222,
    description="UNCAPPED M190X-QUALITY STEEL AP SHELL"
)

RPR_6 = RPR_5.evolve(
    apcap=3, shatres=0,
    description="'TOUGH'-CAPPED M190X STEEL APC SHELL"
)

RPR_7 = DEFAULT_1.evolve(
    plim=0.728, pdam=0.5, ltcase=2, braak=1, shatres=1, apcap=0, nsdamagl=15,
    ald=0.0004301, bld=1.845, cld=0.0027, aed=0.03322, bed=1.172, ced=0.02222,
    description="UNCAPPED M190X COMMON"
)

RPR_8 = RPR_7.evolve(
    apcap=3, shatres=0,
    description="'TOUGH'=CAPPED M190X COMMON"
)
