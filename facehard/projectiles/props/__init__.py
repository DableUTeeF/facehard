
from facehard.projectiles.props.us import (
    UPR_1, UPR_2, UPR_3, UPR_4, UPR_5, UPR_6, UPR_7, UPR_8, UPR_9, UPR_10,
    UPR_11, UPR_12, UPR_13, UPR_14, UPR_15, UPR_16, UPR_17, UPR_18, UPR_19, UPR_20
)
from facehard.projectiles.props.br import (
    BPR_1, BPR_2, BPR_3, BPR_4, BPR_5, BPR_6, BPR_7, BPR_8, BPR_9, BPR_10,
    BPR_11, BPR_12, BPR_13, BPR_14, BPR_15, BPR_16, BPR_17
)
from facehard.projectiles.props.ger import (
    GPR_1, GPR_2, GPR_3, GPR_4, GPR_5, GPR_6, GPR_7, GPR_8, GPR_9, GPR_10,
    GPR_11, GPR_12, GPR_13, GPR_14, GPR_15, GPR_16, GPR_17, GPR_18
)
from facehard.projectiles.props.fr import (
    FPR_1, FPR_2, FPR_3, FPR_4, FPR_5, FPR_6, FPR_7, FPR_8, FPR_9
)
from facehard.projectiles.props.it import (
    IPR_1, IPR_2, IPR_3, IPR_4, IPR_5, IPR_6, IPR_7, IPR_8, IPR_9, IPR_10,
    IPR_11, IPR_12
)
from facehard.projectiles.props.jp import (
    JPR_1, JPR_2, JPR_3, JPR_4, JPR_5, JPR_6, JPR_7, JPR_8, JPR_9, JPR_10
)
from facehard.projectiles.props.ah import (
    APR_1, APR_2, APR_3, APR_4, APR_5, APR_6, APR_7, APR_8
)
from facehard.projectiles.props.ru import (
    RPR_1, RPR_2, RPR_3, RPR_4, RPR_5, RPR_6, RPR_7, RPR_8
)


from facehard.constants import Nation

def get_proj_data(nation, proj):
    # Handle Enum for nation if passed
    if hasattr(nation, 'value'):
        nation = nation.value

    #  Mapping of (nation, proj) to structured ProjectileProps objects
    mapping = {
        #  US
        (1, 1): UPR_1, (1, 2): UPR_2, (1, 3): UPR_3, (1, 4): UPR_4, (1, 5): UPR_5,
        (1, 6): UPR_6, (1, 7): UPR_7, (1, 8): UPR_8, (1, 9): UPR_9, (1, 10): UPR_10,
        (1, 11): UPR_11, (1, 12): UPR_12, (1, 13): UPR_13, (1, 14): UPR_14, (1, 15): UPR_15,
        (1, 16): UPR_16, (1, 17): UPR_17, (1, 18): UPR_18, (1, 19): UPR_19, (1, 20): UPR_20,
        
        #  Britain
        (2, 1): BPR_1, (2, 2): BPR_2, (2, 3): BPR_3, (2, 4): BPR_4, (2, 5): BPR_5,
        (2, 6): BPR_6, (2, 7): BPR_7, (2, 8): BPR_8, (2, 9): BPR_9, (2, 10): BPR_10,
        (2, 11): BPR_11, (2, 12): BPR_12, (2, 13): BPR_13, (2, 14): BPR_14, (2, 15): BPR_15,
        (2, 16): BPR_16, (2, 17): BPR_17,
        
        #  Germany
        (3, 1): GPR_1, (3, 2): GPR_2, (3, 3): GPR_3, (3, 4): GPR_4, (3, 5): GPR_5,
        (3, 6): GPR_6, (3, 7): GPR_7, (3, 8): GPR_8, (3, 9): GPR_9, (3, 10): GPR_10,
        (3, 11): GPR_11, (3, 12): GPR_12, (3, 13): GPR_13, (3, 14): GPR_14, (3, 15): GPR_15,
        (3, 16): GPR_16, (3, 17): GPR_17, (3, 18): GPR_18,
        
        #  France
        (4, 1): FPR_1, (4, 2): FPR_2, (4, 3): FPR_3, (4, 4): FPR_4, (4, 5): FPR_5,
        (4, 6): FPR_6, (4, 7): FPR_7, (4, 8): FPR_8, (4, 9): FPR_9,
        
        #  Italy
        (5, 1): IPR_1, (5, 2): IPR_2, (5, 3): IPR_3, (5, 4): IPR_4, (5, 5): IPR_5,
        (5, 6): IPR_6, (5, 7): IPR_7, (5, 8): IPR_8, (5, 9): IPR_9, (5, 10): IPR_10,
        (5, 11): IPR_11, (5, 12): IPR_12,
        
        #  Japan
        (6, 1): JPR_1, (6, 2): JPR_2, (6, 3): JPR_3, (6, 4): JPR_4, (6, 5): JPR_5,
        (6, 6): JPR_6, (6, 7): JPR_7, (6, 8): JPR_8, (6, 9): JPR_9, (6, 10): JPR_10,
        
        #  Austro-Hungary
        (7, 1): APR_1, (7, 2): APR_2, (7, 3): APR_3, (7, 4): APR_4, (7, 5): APR_5,
        (7, 6): APR_6, (7, 7): APR_7, (7, 8): APR_8,
        
        #  Russia
        (8, 1): RPR_1, (8, 2): RPR_2, (8, 3): RPR_3, (8, 4): RPR_4, (8, 5): RPR_5,
        (8, 6): RPR_6, (8, 7): RPR_7, (8, 8): RPR_8,
    }
    
    obj = mapping.get((nation, proj))
    if obj:
        #  Maintain backward compatibility by returning a dictionary
        return obj.asdict()
    
    #  Fallback for safety
    return {
        'plim': 1.0, 'pdam': 1.0, 'shatres': 0, 'apcap': 2, 'critagl': 15, 
        'nsdamagl': 15, 'bend': 0, 'cardonald': 0, 'ltcase': 0,
        'ald': 0.0, 'bld': 0.0, 'cld': 0.0, 'aed': -1, 'bed': -1, 'ced': -1, 'braak': 1
    }
