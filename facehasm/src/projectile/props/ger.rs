use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_5, DEFAULT_6};

//  FH80SBM1.BAS: GEPROJDATA
//  GCMN1: common with hood AFTER 1929
pub const GCMN1: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    ltcase: 0,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    nation: "Germany",
    description: "COMMON WITH HOOD (\"GRUNDRING\") AFTER 1929",
    ..DEFAULT_5
};

//  GCMN2: capped common
pub const GCMN2: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.768,
    ltcase: 0,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    nation: "Germany",
    description: "CAPPED COMMON (SPGR.M.BDZ.U.K.)",
    ..DEFAULT_6
};

pub const GPR_1: ProjectileProps = ProjectileProps {
    nation: "Germany",
    description: "AVE. OF GRUSON CHILLED CAST IRON AP SHOT & ALL COMMON SHELLS (1860-1890)",
    ..DEFAULT_1
};

//  Templates for Krupp AP variants (2-7)
const KRUPP_BASE: ProjectileProps = ProjectileProps {
    shatres: 0,
    apcap: 0,
    braak: 2,
    plim: 0.703,
    pdam: 0.655,
    ltcase: 1,
    ald: 0.000143,
    bld: 2.249,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    critagl: 0.0,
    nsdamagl: 10.0,
    bend: 0,
    description: "",
    ..GPR_1
};

pub const GPR_2: ProjectileProps = ProjectileProps {
    description: "KRUPP AP UP TO 1902",
    ..KRUPP_BASE
};

pub const GPR_3: ProjectileProps = ProjectileProps {
    shatres: 1,
    plim: 0.65,
    pdam: 0.6,
    description: "COMMON TO 1929",
    ..KRUPP_BASE
};

pub const GPR_4: ProjectileProps = ProjectileProps {
    apcap: 1,
    description: "CAPPED COMMON",
    ..GPR_3
};

pub const GPR_5: ProjectileProps = ProjectileProps {
    apcap: 1,
    description: "15-28.3CM PSGR L/2,6",
    ..KRUPP_BASE
};

pub const GPR_6: ProjectileProps = ProjectileProps {
    plim: 0.794,
    pdam: 0.754,
    description: "15-30.5CM PSGR L/2,9",
    ..GPR_5
};

pub const GPR_7: ProjectileProps = ProjectileProps {
    plim: 0.695,
    pdam: 0.645,
    description: "17CM PSGR L/3",
    ..GPR_5
};

pub const GPR_8: ProjectileProps = ProjectileProps {
    apcap: 3,
    braak: 1,
    plim: 0.877,
    pdam: 0.754,
    ltcase: 0,
    ald: 0.00006,
    nsdamagl: 15.0,
    description: "28.3CM (\"28CM\") L/3,2, 30.5CM L/3,4, & 38CM L/3,5 PSGR.M.K. (1911-1918)",
    ..KRUPP_BASE
};

pub const GPR_9: ProjectileProps = GCMN1;
pub const GPR_10: ProjectileProps = GCMN2;

pub const GPR_11: ProjectileProps = ProjectileProps {
    nsdamagl: 15.0,
    plim: 0.759,
    pdam: 0.709,
    ltcase: 1,
    apcap: 2,
    shatres: 0,
    ald: 0.0000243,
    bld: 2.477,
    cld: 0.00307,
    braak: 1,
    description: "15CM PSGR.M.K. L/3,7 (1925)",
    ..GCMN2
};

pub const GPR_12: ProjectileProps = ProjectileProps {
    nsdamagl: 15.0,
    plim: 0.794,
    pdam: 0.754,
    ltcase: 0,
    apcap: 2,
    shatres: 0,
    braak: 1,
    description: "28.3CM (\"28CM\") PSGR.M.K. L/3,7 (1928)",
    ..GCMN2
};

const LATE_BASE: ProjectileProps = ProjectileProps {
    ald: 0.00006891,
    bld: 2.26,
    cld: 0.00333,
    aed: 0.0000971,
    bed: 2.283,
    ced: 0.0035,
    nsdamagl: 25.0,
    apcap: 2,
    shatres: 0,
    description: "",
    ..GPR_12
};

pub const GPR_13: ProjectileProps = ProjectileProps {
    plim: 0.99,
    pdam: 0.972,
    description: "20.3/30.5CM PSGR",
    ..LATE_BASE
};

pub const GPR_14: ProjectileProps = ProjectileProps {
    plim: 0.979,
    pdam: 0.926,
    description: "28.3CM PSGR",
    ..LATE_BASE
};

pub const GPR_15: ProjectileProps = ProjectileProps {
    plim: 0.988,
    pdam: 0.977,
    description: "38CM PSGR",
    ..LATE_BASE
};

pub const GPR_16: ProjectileProps = ProjectileProps {
    plim: 0.929,
    pdam: 0.881,
    description: "40.6CM PSGR",
    ..LATE_BASE
};

pub const GPR_17: ProjectileProps = ProjectileProps {
    plim: 0.86,
    pdam: 0.8,
    description: "38/40.6CM COAST",
    ..LATE_BASE
};

pub const GPR_18: ProjectileProps = ProjectileProps {
    plim: 0.9,
    pdam: 0.86,
    description: "53CM GERAT 36",
    ..LATE_BASE
};
