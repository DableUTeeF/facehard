import sys
import os
sys.path.append('/home/palm/PycharmProjects/facehard')

from facehard.projectiles.props.projectiles import get_proj_data as get_new
from facehard.oldproj import get_proj_data as get_old

def compare_dicts(d1, d2, label):
    #  We only care about the keys that affect physics
    keys = [
        'plim', 'pdam', 'shatres', 'apcap', 'critagl', 'nsdamagl', 
        'bend', 'cardonald', 'ltcase', 'ald', 'bld', 'cld', 
        'aed', 'bed', 'ced', 'braak', 'caphd'
    ]
    diffs = []
    for k in keys:
        v1 = d1.get(k)
        v2 = d2.get(k)
        #  Handle floating point comparison
        if isinstance(v1, float) and isinstance(v2, (int, float)):
            if abs(v1 - v2) > 1e-9:
                diffs.append(f"{k}: {v1} != {v2}")
        elif v1 != v2:
            diffs.append(f"{k}: {v1} != {v2}")
    
    if diffs:
        print(f"DIFFERENCE in {label}:")
        for d in diffs:
            print(f"  {d}")
        return False
    return True

def run_audit():
    nations = {
        1: 20, # US
        2: 17, # Britain
        3: 18, # Germany
        4: 9,  # France
        5: 12, # Italy
        6: 10, # Japan
        7: 8,  # Austro-Hungary
        8: 8   # Russia
    }
    
    total_passed = 0
    total_checked = 0
    
    for nation, count in nations.items():
        for proj in range(1, count + 1):
            total_checked += 1
            old_data = get_old(nation, proj)
            new_data = get_new(nation, proj)
            if compare_dicts(new_data, old_data, f"Nation {nation} Proj {proj}"):
                total_passed += 1
            else:
                print(f"  Old: {old_data}")
                print(f"  New: {new_data}")

    print(f"\nAudit complete: {total_passed}/{total_checked} projectiles matched exactly.")
    if total_passed == total_checked:
        print("ALL PROJECTILES PORTED CORRECTLY.")
    else:
        sys.exit(1)

if __name__ == "__main__":
    run_audit()
