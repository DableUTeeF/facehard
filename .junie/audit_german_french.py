import os
import sys
import numpy as np
import pandas as pd
from facehard.calculations import find_thickness, get_shell_params
from facehard.constants import Nation, Armor
from utils.navweaps_parser import get_table_names, get_penetration_data

def audit_ballistics():
    tables = get_table_names()
    targets = [
        ('15"/47 gun', 'GER'),
        ('13.4"/50 gun', 'FR'),
        ('15"/42 gun, Mk 13A', 'BR'), # Check CPC/CP logic
        ('16"/45 gun, Mk 8', 'US'),   # Reference late war
    ]
    
    print("### Ballistic Audit Report")
    print("-" * 80)
    print(f"{'Table Name':<40} | {'Type':<4} | {'Range':<6} | {'Raw':<6} | {'Repro':<6} | {'Diff%':<8}")
    print("-" * 80)

    for table_pattern, nation_code in targets:
        # Find the actual table name from the list
        full_name = next((n for n in tables if table_pattern in n), None)
        if not full_name:
            continue
            
        data = get_penetration_data(full_name)
        meta = data.get('_metadata', {})
        params = get_shell_params(full_name, meta, nation=nation_code)
        
        # Determine armor mapping
        armor_map = {
            'US': ('US Class A Armor (1935-1943)_EFF', Armor.WWIICLA),
            'BR': ('British Cemented Armor_EFF', Armor.CA),
            'GER': ('German KC n/A (1936-1945)_EFF', Armor.KCNA2),
            'FR': ('Italian Terni Cermented Armor_EFF', Armor.TERNI),
            'IT': ('Italian Terni Cermented Armor_EFF', Armor.TERNI),
            'JP': ('Japanese Vickers Hardened Armor (1937-1945)_EFF', Armor.VH)
        }

        # For audit, let's look at a few key ranges: 0, 20k, 40k
        ranges_to_check = [0, 20, 40]
        
        col_name, armor_enum = armor_map.get(nation_code, (None, None))
        if not col_name or col_name not in data:
            # Fallback to first available armor
            col_name = next((c for c in data.keys() if '_EFF' in c), None)
            # Rough guess for enum
            armor_enum = Armor.CA
            
        if not col_name:
            continue

        for r, ob, vs, raw_val in zip(data['Range'], data['Angle'], data['Velocity'], data[col_name]):
            if r not in ranges_to_check and r != max(data['Range']):
                continue
            
            if pd.isna(raw_val) or raw_val == '-':
                continue
            
            try:
                raw_f = float(raw_val)
                repro_f = find_thickness(
                    vs=vs, d=params['d'], ob=ob, armor_id=armor_enum,
                    plim=params['plim'], ald=params['ald'], bld=params['bld'], cld=params['cld'],
                    wt=params['wt'], limit_type='vebl', nsdamagl=params['nsdamagl'],
                    aed=params.get('aed', -1.0), bed=params.get('bed', -1.0), ced=params.get('ced', -1.0),
                    ltcase=params.get('ltcase', 0), pdam=params.get('pdam', -1.0)
                )
                
                diff_pct = (repro_f - raw_f) / raw_f * 100
                print(f"{full_name[:40]:<40} | {'EFF':<4} | {r:<6} | {raw_f:<6.2f} | {repro_f:<6.2f} | {diff_pct:>+7.2f}%")
            except Exception as e:
                print(f"{full_name[:40]:<40} | ERR  | {r:<6} | {e}")

    print("-" * 80)

if __name__ == "__main__":
    audit_ballistics()
