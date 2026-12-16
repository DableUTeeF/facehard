use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_3, DEFAULT_4, DEFAULT_5, DEFAULT_6};

//  FH80SBM1.BAS: BRPROJDATA
//  BCMN1: Italian post-1930 SAP (estimated using Grundring)
pub const BCMN1: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    ltcase: 0,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    nation: "Italy",
    description: "ITALIAN POST-1930 UNCAPPED COMMON (SAP)",
    ..DEFAULT_5
};

//  BCMN2: Italian post-1930 SAPC (estimated using SPGR.M.BDZ.U.K.)
pub const BCMN2: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    ltcase: 0,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    nation: "Italy",
    description: "ITALIAN POST-1930 HARD-CAPPED COMMON (SAPC)",
    ..DEFAULT_6
};

pub const BPR_1: ProjectileProps = ProjectileProps {
    nation: "Britain",
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    ..DEFAULT_1
};

pub const BPR_2: ProjectileProps = ProjectileProps {
    nation: "Britain",
    description: "UNCAPPED STEEL AP SHOT/SHELL 0-6% BLACK-POWDER/HE FILLER (1890-1905)",
    ..DEFAULT_3
};

const CP_BASE: ProjectileProps = ProjectileProps {
    plim: 0.728,
    pdam: 0.5,
    ltcase: 2,
    braak: 2,
    cardonald: 0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    shatres: 1,
    nation: "Britain",
    description: "",
    ..DEFAULT_1
};

pub const BPR_3: ProjectileProps = ProjectileProps {
    apcap: 0,
    nation: "Britain",
    description: "CP",
    ..CP_BASE
};

pub const BPR_4: ProjectileProps = ProjectileProps {
    apcap: 1,
    nation: "Britain",
    description: "CPC",
    ..CP_BASE
};

pub const BPR_5: ProjectileProps = ProjectileProps {
    nation: "Britain",
    description: "ORIGINAL 6-IN TO 12-IN APC 1905-1912",
    ..DEFAULT_4
};

pub const BPR_6: ProjectileProps = ProjectileProps {
    apcap: 1,
    plim: 0.985,
    pdam: 0.985,
    ltcase: 0,
    braak: 1,
    nation: "Britain",
    description: "AVE 6-13.5\" (LT) CAST-STEEL APC 1913-1918",
    ..CP_BASE
};

pub const BPR_7: ProjectileProps = ProjectileProps {
    plim: 1.0,
    pdam: 1.0,
    braak: 0,
    cardonald: 2,
    nation: "Britain",
    description: "13.5\" (HY), 14\", & 15\" FORGED-STEEL APC 1913-1918",
    ..BPR_6
};

pub const BPR_8: ProjectileProps = ProjectileProps {
    critagl: 0.0,
    cardonald: 0,
    nsdamagl: 20.0,
    apcap: 2,
    shatres: 0,
    nation: "Britain",
    description: "12\" MK 7A APC",
    ..BPR_7
};

pub const BPR_9: ProjectileProps = ProjectileProps {
    plim: 1.02,
    pdam: 1.02,
    ald: 0.000454554,
    bld: 2.08917437,
    cld: 0.00514125,
    shatres: 0,
    nation: "Britain",
    description: "13.5\" (HVY), 14\", & 15\" MK 5A APC",
    ..BPR_8
};

pub const BPR_10: ProjectileProps = ProjectileProps {
    critagl: 15.0,
    ald: 0.0,
    bld: 0.0,
    cld: 0.0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    shatres: 0,
    nation: "Britain",
    description: "15\" MK 5A BLUE-BAND APC",
    ..BPR_9
};

const POST_WWI_BASE: ProjectileProps = ProjectileProps {
    shatres: 1,
    apcap: -1,
    plim: 0.9,
    pdam: 0.9,
    ald: 0.000184977,
    bld: 2.46,
    cld: 0.02549452,
    critagl: -33.0,
    cardonald: 0,
    ltcase: 1,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    bend: 1,
    braak: 0,
    nsdamagl: 25.0,
    nation: "Britain",
    description: "",
    ..DEFAULT_1
};

pub const BPR_11: ProjectileProps = ProjectileProps {
    description: "POST-WWI CPBC/SAP WITH HOOD",
    ..POST_WWI_BASE
};

pub const BPR_12: ProjectileProps = ProjectileProps {
    shatres: 0,
    apcap: 2,
    plim: 0.93,
    pdam: 0.93,
    ald: 0.000000122,
    bld: 3.84,
    cld: 0.001118,
    ltcase: 0,
    description: "8\" SAPC",
    ..POST_WWI_BASE
};

pub const BPR_13: ProjectileProps = ProjectileProps {
    plim: 1.0,
    pdam: 0.99,
    critagl: 15.0,
    apcap: 2,
    ltcase: 0,
    braak: 0,
    nsdamagl: 20.0,
    shatres: 0,
    description: "9.2\" GREEN BOY COAST DEFENSE 1919-1935",
    ..CP_BASE
};

pub const BPR_14: ProjectileProps = ProjectileProps {
    plim: 1.06,
    pdam: 1.06,
    ald: 0.000232273,
    bld: 2.00692,
    cld: 0.00096671,
    critagl: -41.0,
    bend: 1,
    nsdamagl: 25.0,
    aed: -1.0,
    bed: -1.0,
    ced: -1.0,
    shatres: 0,
    description: "9.2\" COAST DEFENSE 1935-1950 (STILL 3.4% FILLER)",
    ..BPR_13
};

pub const BPR_15: ProjectileProps = ProjectileProps {
    shatres: 0,
    apcap: 2,
    plim: 1.01,
    pdam: 1.01,
    critagl: -38.0,
    ltcase: 0,
    description: "16\" MK 1B APC",
    ..POST_WWI_BASE
};

pub const BPR_16: ProjectileProps = ProjectileProps {
    plim: 1.05,
    pdam: 1.05,
    description: "14-16\" POST-1930",
    ..BPR_15
};

pub const BPR_17: ProjectileProps = ProjectileProps {
    cardonald: 1,
    description: "15\" CARDONALD",
    ..BPR_16
};
