use crate::types::ProjectileProps;
use crate::projectile::props::default::{DEFAULT_1, DEFAULT_2, DEFAULT_3, DEFAULT_4, DEFAULT_6};

//  FH80SBM1.BAS: AHPROJDATA
pub const APR_1: ProjectileProps = ProjectileProps {
    description: "PALLISER CHILLED CAST IRON SHOT & ALL COMMON SHELLS (1860-1900)",
    nation: "Austro-Hungary",
    ..DEFAULT_1
};

pub const APR_2: ProjectileProps = ProjectileProps {
    description: "SOFT-CAPPED CHILLED CAST IRON AP SHOT",
    nation: "Austro-Hungary",
    ..DEFAULT_2
};

pub const APR_3: ProjectileProps = ProjectileProps {
    description: "AVERAGE STEEL AP SHOT/SHELL (1890-1908)",
    nation: "Austro-Hungary",
    ..DEFAULT_3
};

pub const APR_4: ProjectileProps = ProjectileProps {
    description: "AVERAGE SOFT-CAPPED STEEL APC SHOT/SHELL (1898-1908)",
    nation: "Austro-Hungary",
    ..DEFAULT_4
};

pub const APR_5: ProjectileProps = ProjectileProps {
    plim: 0.728,
    pdam: 0.5,
    ltcase: 2,
    braak: 2,
    shatres: 1,
    apcap: 0,
    nsdamagl: 15.0,
    ald: 0.0004301,
    bld: 1.845,
    cld: 0.0027,
    aed: 0.03322,
    bed: 1.172,
    ced: 0.02222,
    description: "SKODA BRITISH-TYPE CP (9-10% FILLER) (UNCAPPED) (1895-1918)",
    nation: "Austro-Hungary",
    ..DEFAULT_1
};

pub const APR_6: ProjectileProps = ProjectileProps {
    nsdamagl: 15.0,
    description: "'TOUGH'-CAPPED AP SHELL/COMMON (4-6% FILLER) (E.GR.) (1909-18)",
    nation: "Austro-Hungary",
    ..DEFAULT_6
};

pub const APR_7: ProjectileProps = ProjectileProps {
    apcap: 3,
    nsdamagl: 15.0,
    description: "SKODA BRITISH-TYPE (BUT TOUGH-CAPPED) CPC (9-10% FILLER)(Z.GR.)(1909-1918)",
    nation: "Austro-Hungary",
    ..APR_5
};

pub const APR_8: ProjectileProps = ProjectileProps {
    plim: 0.83,
    pdam: 0.78,
    ltcase: 0,
    apcap: 3,
    braak: 1,
    shatres: 0,
    nsdamagl: 15.0,
    ald: 0.000143,
    bld: 2.24,
    cld: 0.00267,
    aed: 0.000247,
    bed: 2.129,
    ced: 0.00172,
    description: "SKODA WWI TOUGH-CAPPED APC (P.GR.) (1909-1918)",
    nation: "Austro-Hungary",
    ..DEFAULT_1
};
