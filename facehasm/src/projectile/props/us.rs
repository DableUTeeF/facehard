use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_3, DEFAULT_4};

//  FH80SBM1.BAS: USPROJDATA
pub const UPR_1: ProjectileProps = ProjectileProps {
    nation: "US",
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    ..DEFAULT_1
};

pub const UPR_2: ProjectileProps = ProjectileProps {
    nation: "US",
    description: "UNCAPPED STEEL AP SHOT/SHELL (1890-1910) (E.G. WHEELER-STERLING 1890-94)",
    ..DEFAULT_3
};

pub const UPR_3: ProjectileProps = ProjectileProps {
    nation: "US",
    description: "SOFT-CAPPED APC SHOT/SHELL (1896-1910) (E.G. WHEELER-STERLING 1895-1910)",
    ..DEFAULT_4
};

const TOUGH_BASE: ProjectileProps = ProjectileProps {
    plim: 0.795,
    pdam: 0.724,
    shatres: 0,
    apcap: 0,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    cardonald: 1,
    ltcase: 0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    braak: 0,
    caphd: 0,
    nation: "US",
    description: "",
    ..DEFAULT_1
};

pub const UPR_4: ProjectileProps = ProjectileProps {
    description: "EARLY MIDVALE \"TOUGH\" UNCAPPED AP (1895-1910)",
    ..TOUGH_BASE
};

pub const UPR_5: ProjectileProps = ProjectileProps {
    apcap: 1,
    description: "EARLY MIDVALE \"TOUGH\" SOFT-CAPPED APC (1896-1910)",
    ..TOUGH_BASE
};

pub const UPR_6: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.7,
    shatres: 0,
    apcap: 0,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    cardonald: 2,
    ltcase: 0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    braak: 0,
    caphd: 0,
    nation: "US",
    description: "MIDVALE \"UNBREAKABLE\" UNCAPPED AP (1895-1910)",
    ..DEFAULT_1
};

pub const UPR_7: ProjectileProps = ProjectileProps {
    apcap: 1,
    description: "MIDVALE \"UNBREAKABLE\" SOFT-CAPPED APC (1896-1910)",
    ..UPR_6
};

const _1911_BASE: ProjectileProps = ProjectileProps {
    shatres: 1,
    apcap: 2,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    cardonald: 0,
    ltcase: 0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    braak: 0,
    caphd: 0,
    nation: "US",
    description: "",
    ..DEFAULT_1
};

pub const UPR_8: ProjectileProps = ProjectileProps {
    plim: 0.835,
    pdam: 0.78,
    description: "12\" MK 15, 14\" MK 1 & 2 APC (1911-1915)",
    .._1911_BASE
};

pub const UPR_9: ProjectileProps = ProjectileProps {
    plim: 0.903,
    pdam: 0.81,
    description: "12\" MK 15, 14\" MK 3 APC (1916-1923)",
    .._1911_BASE
};

pub const UPR_10: ProjectileProps = ProjectileProps {
    plim: 0.941,
    pdam: 0.86,
    description: "12\" MK 15, 14\" MK 7, 8, & 9, 16\" MK 1, 2, & 3 APC (1924-1930)",
    .._1911_BASE
};

const _1930_BASE: ProjectileProps = ProjectileProps {
    shatres: 0,
    apcap: 2,
    critagl: 0.0,
    nsdamagl: 15.0,
    bend: 0,
    cardonald: 0,
    ltcase: 0,
    ald: 0.0001004,
    bld: 2.164,
    cld: 0.00287,
    aed: 0.000146,
    bed: 2.052,
    ced: 0.00331,
    braak: 0,
    caphd: 1,
    description: "",
    nation: "US",
    ..DEFAULT_1
};

pub const UPR_11: ProjectileProps = ProjectileProps {
    plim: 0.965,
    pdam: 0.916,
    description: "3\" MK 29, 6\" MK 27, 8\" MK 19, 12\" MK 16, 14\" MK 16-1, & 16\" MK 5-1-4 APC (1930-1945)",
    .._1930_BASE
};

pub const UPR_12: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.8,
    description: "3\" MK 29 SPECIAL SAPC (SHATTERS LIKE SAP)",
    ..UPR_11
};

pub const UPR_13: ProjectileProps = ProjectileProps {
    plim: 0.932,
    pdam: 0.893,
    description: "6\" MK 33 & 35-1-4 APC",
    ..UPR_11
};

pub const UPR_14: ProjectileProps = ProjectileProps {
    plim: 0.949,
    pdam: 0.91,
    description: "6\" MK 35-5-8, 12\" MK 18 & 14\" MK 16-7-11 (to 1944) APC",
    ..UPR_11
};

pub const UPR_15: ProjectileProps = ProjectileProps {
    plim: 0.982,
    pdam: 0.954,
    description: "8\" MK 21-1-4 (to 1944) & 16\" MK 5-5 APC",
    ..UPR_11
};

pub const UPR_16: ProjectileProps = ProjectileProps {
    plim: 1.0,
    pdam: 1.0,
    description: "8\" MK 21-5 (ex-A.C.D. MK 20-1), 16\" MK 8 & MK 5-6 (ex-A.C.D. MK 12-1) APC",
    ..UPR_11
};

pub const UPR_17: ProjectileProps = ProjectileProps {
    critagl: 15.0,
    nsdamagl: 15.0,
    cardonald: 0,
    description: "6\" MK 33 & 35-1-4, AND 12\" MK 16 APC",
    ..UPR_11
};

pub const UPR_18: ProjectileProps = ProjectileProps {
    critagl: 20.0,
    nsdamagl: 20.0,
    cardonald: 0,
    description: "6\" MK 35-5-8 (to 1944), 12\" MK 18 (to 1944), AND 14\" MK 16-7-11 (to 1944) APC",
    ..UPR_11
};

pub const UPR_19: ProjectileProps = ProjectileProps {
    critagl: 25.0,
    nsdamagl: 25.0,
    cardonald: 0,
    description: "8\" MK 21-1-4, 14\" MK 16-1-6 (to 1944) & A.C.D. MK 20-1, AND 16\" MK 5-1-4 (to 1944) & MK 5-6 (ex-A.C.D. MK 12-1 w/MK 21 BDF) APC",
    ..UPR_11
};

pub const UPR_20: ProjectileProps = ProjectileProps {
    critagl: 30.0,
    nsdamagl: 30.0,
    plim: 1.0,
    cardonald: 0,
    description: "3\" MK 29-2/30-2, 6\" MK 35-9-11, 8\" MK 21-5, 12\" Mk 18-1, 14\" MK 16-7-11, AND 16\" MK 5-5 & MK 8-6-8 APC",
    ..UPR_11
};
