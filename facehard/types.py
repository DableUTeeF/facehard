from dataclasses import dataclass, replace
from typing import Optional, Any
from dataclasses import asdict


@dataclass(frozen=True)
class ProjectileProps:
    plim: float
    pdam: float
    shatres: int
    apcap: int
    critagl: float
    nsdamagl: float
    bend: int
    cardonald: int
    ltcase: int
    ald: float
    bld: float
    cld: float
    aed: float
    bed: float
    ced: float
    braak: int
    caphd: int = 0
    description: Optional[str] = None

    def evolve(self, **changes: Any) -> "ProjectileProps":
        return replace(self, **changes)

    def asdict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class Projectile:
    props: ProjectileProps
    name: str
    diameter: int
    nation: int
    weight_total: float
    weight_body: float


@dataclass(frozen=True)
class ArmorProps:
    q: float
    ub: float
    cartwl: int = 0
    cmpnd: int = 0
    softshat: int = 0
    thkthn: int = 0
    thnchl: int = 0
    qdam: Optional[float] = None

    def evolve(self, **changes: Any) -> "ArmorProps":
        return replace(self, **changes)

    def asdict(self) -> dict:
        return asdict(self)
