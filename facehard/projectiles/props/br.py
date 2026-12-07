from facehard.projectiles.props.defaults import DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6


#  FH80SBM1.BAS: BRPROJDATA
#  BCMN1: Italian post-1930 SAP (estimated using Grundring)
BCMN1 = DEFAULT_5.evolve(
    plim=0.86, pdam=0.768, ltcase=0,
    ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172,
    description="ITALIAN POST-1930 UNCAPPED COMMON (SAP)"
)

#  BCMN2: Italian post-1930 SAPC (estimated using SPGR.M.BDZ.U.K.)
BCMN2 = DEFAULT_6.evolve(
    plim=0.86, pdam=0.768, ltcase=0,
    ald=0.000143, bld=2.249, cld=0.00267,
    aed=0.000247, bed=2.129, ced=0.00172,
    description="ITALIAN POST-1930 HARD-CAPPED COMMON (SAPC)"
)

BPR_1 = DEFAULT_1.evolve(
    description="PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)"
)

BPR_2 = DEFAULT_3.evolve(
    description="UNCAPPED STEEL AP SHOT/SHELL 0-6% BLACK-POWDER/HE FILLER (1890-1905)"
)

_CP_BASE = DEFAULT_1.evolve(
    plim=0.728, pdam=0.5, ltcase=2, braak=2, cardonald=0,
    ald=0.0004301, bld=1.845, cld=0.0027, aed=0.03322, bed=1.172, ced=0.02222,
    critagl=0, nsdamagl=15, bend=0, shatres=1
)

BPR_3 = _CP_BASE.evolve(apcap=0, description="CP")
BPR_4 = _CP_BASE.evolve(apcap=1, description="CPC")

BPR_5 = DEFAULT_4.evolve(description="ORIGINAL 6-IN TO 12-IN APC 1905-1912")

BPR_6 = _CP_BASE.evolve(
    apcap=1, plim=0.985, pdam=0.985, ltcase=0, braak=1,
    description="AVE 6-13.5\" (LT) CAST-STEEL APC 1913-1918"
)

BPR_7 = BPR_6.evolve(
    plim=1.0, pdam=1.0, braak=0, cardonald=2,
    description="13.5\" (HY), 14\", & 15\" FORGED-STEEL APC 1913-1918"
)

BPR_8 = BPR_7.evolve(
    critagl=0, cardonald=0, nsdamagl=20, apcap=2, shatres=0,
    description="12\" MK 7A APC"
)

BPR_9 = BPR_8.evolve(
    plim=1.02, pdam=1.02, ald=0.000454554, bld=2.08917437, cld=0.00514125,
    shatres=0,
    description="13.5\" (HVY), 14\", & 15\" MK 5A APC"
)

BPR_10 = BPR_9.evolve(
    critagl=15, ald=0, bld=0, cld=0, aed=-1, bed=-1, ced=-1,
    shatres=0,
    description="15\" MK 5A BLUE-BAND APC"
)

_POST_WWI_BASE = DEFAULT_1.evolve(
    shatres=1, apcap=-1, plim=0.9, pdam=0.9,
    ald=0.000184977, bld=2.46, cld=0.02549452, critagl=-33, cardonald=0,
    ltcase=1, aed=-1, bed=-1, ced=-1, bend=1, braak=0, nsdamagl=25
)

BPR_11 = _POST_WWI_BASE.evolve(description="POST-WWI CPBC/SAP WITH HOOD")

BPR_12 = _POST_WWI_BASE.evolve(
    shatres=0, apcap=2, plim=0.93, pdam=0.93,
    ald=0.000000122, bld=3.84, cld=0.001118, ltcase=0,
    description="8\" SAPC"
)

BPR_13 = _CP_BASE.evolve(
    plim=1.0, pdam=0.99, critagl=15, apcap=2, ltcase=0, braak=0, nsdamagl=20,
    shatres=0,
    description="9.2\" GREEN BOY COAST DEFENSE 1919-1935"
)

BPR_14 = BPR_13.evolve(
    plim=1.06, pdam=1.06, ald=0.000232273, bld=2.00692, cld=0.00096671, critagl=-41, bend=1, nsdamagl=25,
    aed=-1, bed=-1, ced=-1, shatres=0,
    description="9.2\" COAST DEFENSE 1935-1950 (STILL 3.4% FILLER)"
)

BPR_15 = _POST_WWI_BASE.evolve(
    shatres=0, apcap=2, plim=1.01, pdam=1.01, critagl=-38, ltcase=0,
    description="16\" MK 1B APC"
)

BPR_16 = BPR_15.evolve(plim=1.05, pdam=1.05, description="14-16\" POST-1930")
BPR_17 = BPR_16.evolve(cardonald=1, description="15\" CARDONALD")
