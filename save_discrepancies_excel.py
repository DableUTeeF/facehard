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
    base_dir = os.path.join('raw_data', 'penetration')
    files = [f for f in os.listdir(base_dir) if f.endswith('.html')]
    
    table_to_nation = {}
    for f in files:
        nation = f.replace('Penetration_', '').replace('.html', '')
        path = os.path.join(base_dir, f)
        with open(path, 'r', encoding='utf-8') as fh:
            soup = BeautifulSoup(fh.read(), 'html.parser')
            for h2 in soup.find_all('h2'):
                name = h2.get_text().strip()
                if name: table_to_nation[name] = nation

    armors = [(14, "British CA"), (20, "US Class A"), (15, "Terni"), (10, "KC n/A"), (16, "VH")]
    
    nation_map = {
        "Britain": "BR",
        "France": "FR",
        "Germany": "GER",
        "United_States": "US",
        "Japan": "JP",
        "Italy": "IT"
    }
    
    armor_to_short = {
        "British CA": "BR",
        "US Class A": "US",
        "Terni": "IT",
        "KC n/A": "GER",
        "VH": "JP"
    }

    nation_data = {} # nation -> {table_name -> DataFrame}

    for name in table_names:
        nation = table_to_nation.get(name, "Unknown")
        if nation not in nation_data: nation_data[nation] = {}
            
        data = get_penetration_data(name)
        if not data or 'Range' not in data: continue
            
        metadata = data.get('_metadata', {})
        params = get_shell_params(name, metadata=metadata)
        wt, d = params['wt'], params['d']
        num_rows = len(data['Range'])
        
        results = []
        for i in range(num_rows):
            try:
                rng = float(data['Range'][i])
                ob = float(data['Angle'][i])
                vs = float(data['Velocity'][i])
            except (ValueError, TypeError): continue

            row_res = {'Range': rng, 'Angle': ob, 'Velocity': vs}
            for aid, arm_name in armors:
                raw_nl = data.get(f"{arm_name}_NL", [None]*num_rows)[i]
                raw_eff = data.get(f"{arm_name}_EFF", [None]*num_rows)[i]
                
                short_arm = armor_to_short.get(arm_name, arm_name)
                
                diff_nl, diff_eff = None, None
                if isinstance(raw_nl, float):
                    repro_nl = find_thickness(vs, d, ob, aid, params['plim'], params['ald'], params['bld'], params['cld'], wt, 'vlmt')
                    diff_nl = round(repro_nl - raw_nl, 2)
                    
                if isinstance(raw_eff, float):
                    repro_eff = find_thickness(vs, d, ob, aid, params['plim'], params['ald'], params['bld'], params['cld'], wt, 'vebl')
                    diff_eff = round(repro_eff - raw_eff, 2)
                
                if diff_nl is not None or diff_eff is not None:
                    nl_str = f"({diff_nl})" if diff_nl is not None else ""
                    eff_str = f"{diff_eff}" if diff_eff is not None else ""
                    row_res[short_arm] = f"{nl_str} {eff_str}".strip()
            results.append(row_res)
        
        if results:
            sheet_name = re.sub(r'[\\/*?:\[\]]', '_', name[:31])
            nation_data[nation][sheet_name] = pd.DataFrame(results) # Sheet names limited to 31 chars and no invalid chars

    os.makedirs(os.path.join('output', 'raw'), exist_ok=True)
    for nation, tables in nation_data.items():
        short_nation = nation_map.get(nation, nation)
        filename = os.path.join('output', 'raw', f"discrepancies_{short_nation}.xlsx")
        print(f"Saving {filename}...")
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            for table_name, df in tables.items():
                df.to_excel(writer, sheet_name=table_name, index=False)
                worksheet = writer.sheets[table_name]
                for idx, col in enumerate(df.columns):
                    series = df[col]
                    # Calculate max length of content in column
                    max_content_len = series.astype(str).map(len).max()
                    header_len = len(str(series.name))
                    max_len = max(max_content_len, header_len) + 2
                    
                    # Make it ~20% wider as requested
                    # openpyxl uses character units approx.
                    adjusted_width = max_len * 1.2
                    
                    # Column letters are A, B, C...
                    column_letter = chr(65 + idx)
                    worksheet.column_dimensions[column_letter].width = adjusted_width

if __name__ == "__main__":
    main()
