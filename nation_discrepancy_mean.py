import sys
import os
import math
import re
import pandas as pd
from facehard.calculations import find_thickness, get_shell_params
from utils.navweaps_parser import get_table_names, get_penetration_data
from bs4 import BeautifulSoup


def main():
    table_names = get_table_names()
    
    nation_stats = {} # nation -> {count, total_nl_diff, total_eff_diff}

    # Map table name to nation based on file source (not available directly from get_table_names)
    # Re-implementing a bit of get_table_names logic to get nation
    base_dir = os.path.join('raw_data', 'penetration')
    files = [f for f in os.listdir(base_dir) if f.endswith('.html')]
    
    table_to_nation = {}
    for f in files:
        nation = f.replace('Penetration_', '').replace('.html', '')
        path = os.path.join(base_dir, f)
        with open(path, 'r', encoding='utf-8') as fh:
            content = fh.read()
            soup = BeautifulSoup(fh.read() if not content else content, 'html.parser')
            for h2 in soup.find_all('h2'):
                name = h2.get_text().strip()
                if name:
                    table_to_nation[name] = nation

    armors = [
        (14, "British CA"), (20, "US Class A"), (15, "Terni"), (10, "KC n/A"), (16, "VH")
    ]

    for name in table_names:
        nation = table_to_nation.get(name, "Unknown")
        if nation not in nation_stats:
            nation_stats[nation] = {'count': 0, 'nl_diff': 0.0, 'eff_diff': 0.0, 'points': 0}
            
        data = get_penetration_data(name)
        if not data or 'Range' not in data:
            continue
            
        metadata = data.get('_metadata', {})
        params = get_shell_params(name, metadata=metadata)
        # Try to find weight from data or previous row (not always in table)
        # For simplicity, if we can't find it, we'll use a default scaled by d^3
        wt = params['wt']
        d = params['d']
        
        # Iterating through rows
        num_rows = len(data['Range'])
        table_rows = []
        for i in range(num_rows):
            try:
                rng = float(data['Range'][i])
                ob = float(data['Angle'][i])
                vs = float(data['Velocity'][i])
            except (ValueError, TypeError):
                continue
            
            row_diffs = {'Range': rng}
            for aid, arm_name in armors:
                raw_nl = data.get(f"{arm_name}_NL", [None]*num_rows)[i]
                raw_eff = data.get(f"{arm_name}_EFF", [None]*num_rows)[i]
                
                if isinstance(raw_nl, float):
                    repro_nl = find_thickness(
                        vs,
                        d,
                        ob,
                        aid,
                        params['plim'],
                        params['ald'],
                        params['bld'],
                        params['cld'],
                        wt,
                        'vlmt'
                    )
                    diff_nl = repro_nl - raw_nl
                    nation_stats[nation]['nl_diff'] += abs(diff_nl)
                    nation_stats[nation]['points'] += 1
                    row_diffs[f"{arm_name}_NL_diff"] = diff_nl
                else:
                    row_diffs[f"{arm_name}_NL_diff"] = None
                    
                if isinstance(raw_eff, float):
                    repro_eff = find_thickness(
                        vs,
                        d,
                        ob,
                        aid,
                        params['plim'],
                        params['ald'],
                        params['bld'],
                        params['cld'],
                        wt,
                        'vebl'
                    )
                    diff_eff = repro_eff - raw_eff
                    nation_stats[nation]['eff_diff'] += abs(diff_eff)
                    row_diffs[f"{arm_name}_EFF_diff"] = diff_eff
                else:
                    row_diffs[f"{arm_name}_EFF_diff"] = None
            
            table_rows.append(row_diffs)
        
        # Print table diff for current table
        if table_rows:
            print(f"\nDiscrepancy Table: {name} ({nation})")
            header = f"{'Range':>6} |"
            for _, arm_name in armors:
                header += f" {arm_name[:4]:>4} NL | {arm_name[:4]:>4} EF |"
            print(header)
            print("-" * len(header))
            for row in table_rows:
                line = f"{row['Range']:6.1f} |"
                for _, arm_name in armors:
                    d_nl = row[f"{arm_name}_NL_diff"]
                    d_ef = row[f"{arm_name}_EFF_diff"]
                    s_nl = f"{d_nl:7.2f}" if d_nl is not None else "      -"
                    s_ef = f"{d_ef:7.2f}" if d_ef is not None else "      -"
                    line += f" {s_nl} | {s_ef} |"
                print(line)
        
        nation_stats[nation]['count'] += 1

    print(f"{'Nation':<15} | {'Tables':<6} | {'NL MAD':<8} | {'EFF MAD':<8}")
    print("-" * 45)
    for nation, stats in sorted(nation_stats.items()):
        if stats['points'] > 0:
            mad_nl = stats['nl_diff'] / stats['points']
            mad_eff = stats['eff_diff'] / stats['points']
            print(f"{nation:<15} | {stats['count']:<6} | {mad_nl:8.3f} | {mad_eff:8.3f}")

if __name__ == "__main__":
    from bs4 import BeautifulSoup
    main()
