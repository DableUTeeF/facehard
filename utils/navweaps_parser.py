import os
import re
from bs4 import BeautifulSoup
from typing import NamedTuple, List

from facehard.constants import Armor


class ShellData(NamedTuple):
    diameter: float
    total_weight: float


class Pen(NamedTuple):
    pp: float
    h: float
    nl: float
    ef: float
    deck: float
    aid: int  # temporary for debug


class RangePenetrations(NamedTuple):
    range: float
    angle_of_descent: float
    velocity: float
    br: Pen
    it: Pen
    gr: Pen
    us: Pen
    jp: Pen


class PenetrationData:
    def __init__(self, data_dict):
        self._data = data_dict
        self.metadata = data_dict['_metadata']
        props = self.metadata['shell_props']
        
        self.shell_props = ShellData(
            diameter=props['diameter'],
            total_weight=props['total_weight'],
        )
        self.diameter = self.shell_props.diameter
        self.total_weight = self.shell_props.total_weight
        self.table_name = self.metadata['table_name']
        
        self.ranges: List[RangePenetrations] = []
        
        # Populate ranges list
        rng_list = self._data['Range']
        ang_list = self._data['Angle']
        vel_list = self._data['Velocity']
        
        for i in range(len(rng_list)):
            def get_pen(prefix, aid):
                return Pen(
                    pp=self._data[f"{prefix}_PP"][i],
                    h=self._data[f"{prefix}_H"][i],
                    nl=self._data[f"{prefix}_NL"][i],
                    ef=self._data[f"{prefix}_EFF"][i],
                    deck=self._data[f"{prefix}_Deck"][i],
                    aid=aid,
                )

            self.ranges.append(RangePenetrations(
                range=rng_list[i],
                angle_of_descent=ang_list[i],
                velocity=vel_list[i],
                br=get_pen("British CA", Armor.Britain.CA),
                it=get_pen("Terni", Armor.Italy.TERNI),
                gr=get_pen("KC n/A", Armor.Germany.KC_NA_1936),
                us=get_pen("US Class A", Armor.US.WWIICLA),
                jp=get_pen("VH", Armor.Japan.VH)
            ))

    def get_ballistic_params(self, nation=None):
        from facehard.calculations import get_shell_params
        return get_shell_params(self.table_name, self.metadata, nation)

    def __getitem__(self, key):
        return self._data[key]

    def keys(self):
        return self._data.keys()


def get_table_names():
    """
    Scans raw_data/penetration/*.html and returns a list of table names (Gun/Shell types).
    Returns:
        list of str: Unique table names found in h2 tags.
    """
    base_dir = os.path.join(os.path.dirname(__file__), '..', 'raw_data', 'penetration')
    table_names = []

    if not os.path.exists(base_dir):
        return []

    for filename in sorted(os.listdir(base_dir)):
        if filename.endswith('.html'):
            path = os.path.join(base_dir, filename)
            with open(path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f, 'html.parser')
                # Table names are usually in h2 tags
                for h2 in soup.find_all('h2'):
                    name = h2.get_text().strip()
                    if name and name not in table_names and name not in ['Page History', 'Contents']:
                        table_names.append(name)
    
    return table_names


def get_penetration_data(table_name) -> PenetrationData:
    """
    Parses the penetration values for a given table name.
    Args:
        table_name (str): The name of the gun/shell table (from h2 tag).
    Returns:
        dict: A pandas-compatible dictionary where keys are column names 
              and values are lists of data points.
    """
    base_dir = os.path.join(os.path.dirname(__file__), '..', 'raw_data', 'penetration')
    
    target_h2 = None
    target_soup = None

    # 1. Find the file containing the h2
    # table_name might contain text that is formatted with tags like <i> in HTML
    # We should search for it more robustly.
    for filename in sorted(os.listdir(base_dir)):
        if filename.endswith('.html'):
            path = os.path.join(base_dir, filename)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Basic check before full parse
                if any(part in content for part in table_name.split(',')):
                    soup = BeautifulSoup(content, 'html.parser')
                    for h2 in soup.find_all('h2'):
                        if h2.get_text().strip() == table_name:
                            target_h2 = h2
                            target_soup = soup
                            break
            if target_h2:
                break

    if not target_h2:
        return PenetrationData({})

    # 2. Find the shell properties table and data table following this h2
    shell_props = {}
    data_table = None
    
    # The h2 is inside a <header> which is inside a <div class="sectionheader">
    # The tables are in the next sibling <div class="sectioncont collapsiblearea">
    container = target_h2.find_parent('div', class_='sectionheader')
    if container:
        content_div = container.find_next_sibling('div', class_='sectioncont')
        if content_div:
            # Look for shell properties table
            prop_table = content_div.find('table', class_='prettytable')
            if prop_table and "Shell properties" in prop_table.get_text():
                for tr in prop_table.find_all('tr'):
                    th = tr.find('th')
                    td = tr.find('td')
                    if th and td:
                        shell_props[th.get_text().strip()] = td.get_text().strip()
                
                # Extract diameter and total weight from table_name and shell_props
                match_d = re.search(r'(\d+\.?\d*)"', table_name)
                if match_d:
                    shell_props['diameter'] = float(match_d.group(1))
                elif table_name == '16/45 gun, Mk 2B':
                    shell_props['diameter'] = 16.0
                
                mass_text = shell_props.get('Mass', '')
                match_wt = re.search(r'([\d,]+)-lb', mass_text)
                if match_wt:
                    shell_props['total_weight'] = float(match_wt.group(1).replace(',', ''))
            
            # Look for data table (usually follows shell_props or is the first one with "Range")
            for table in content_div.find_all('table', class_='prettytable'):
                if "Range" in table.get_text():
                    data_table = table
                    break

    if not data_table:
        # Fallback to original logic if the div-based structure isn't found
        curr = target_h2.find_parent('div') if target_h2.find_parent('div') else target_h2
        found = False
        for sibling in curr.find_next_siblings():
            if not shell_props:
                prop_table = sibling.find('table', class_='prettytable')
                if not prop_table and sibling.name == 'table' and 'prettytable' in sibling.get('class', []):
                    prop_table = sibling
                
                if prop_table and "Shell properties" in prop_table.get_text():
                    for tr in prop_table.find_all('tr'):
                        th = tr.find('th')
                        td = tr.find('td')
                        if th and td:
                            shell_props[th.get_text().strip()] = td.get_text().strip()
                    
                    # Extract diameter and total weight from table_name and shell_props
                    match_d = re.search(r'(\d+\.?\d*)"', table_name)
                    if match_d:
                        shell_props['diameter'] = float(match_d.group(1))
                    
                    mass_text = shell_props.get('Mass', '')
                    match_wt = re.search(r'([\d,]+)-lb', mass_text)
                    if match_wt:
                        shell_props['total_weight'] = float(match_wt.group(1).replace(',', ''))
            
            if not data_table:
                data_table = sibling.find('table', class_='prettytable')
                if not data_table and sibling.name == 'table' and 'prettytable' in sibling.get('class', []):
                    data_table = sibling

                if data_table and "Range" in data_table.get_text() and data_table != prop_table:
                    found = True
                    break
    else:
        found = True
    
    if not found and not data_table:
        # Fallback for data table
        data_table = target_h2.find_next('table', class_='prettytable', style=re.compile(r'font-size:90%'))
        if not data_table:
             data_table = target_h2.find_next('table', class_='prettytable')

    if not data_table:
        return PenetrationData({})

    # 3. Parse headers
    # The headers are complex (rowspan/colspan). 
    # Based on observation, the columns are:
    # Range, Angle, Velocity, 
    # 5 armor types * 5 sub-columns (PP, H, NL, EFF, Deck) = 25 columns
    # Total 28 columns
    
    armor_types = [
        "British CA", "US Class A", "Terni", "KC n/A", "VH"
    ]
    sub_cols = ["PP", "H", "NL", "EFF", "Deck"]
    
    columns = ["Range", "Angle", "Velocity"]
    for arm in armor_types:
        for sub in sub_cols:
            columns.append(f"{arm}_{sub}")

    data_dict = {col: [] for col in columns}
    # Store shell properties in metadata
    data_dict['_metadata'] = {'shell_props': shell_props, 'table_name': table_name}

    # 4. Parse rows
    rows = data_table.find_all('tr')
    for row in rows:
        cells = row.find_all('td')
        if len(cells) < 3:
            continue
            
        # Extract text and clean up
        row_data = [c.get_text().strip() for c in cells]
        
        # Ensure we have enough columns (usually 28)
        # If the row has fewer, it might be a sub-header or malformed
        if len(row_data) >= 3:
            # Map row_data to columns
            for i, val in enumerate(row_data):
                if i < len(columns):
                    # Convert to float if possible, else keep as string (e.g. "-")
                    clean_val = val.replace(',', '')
                    try:
                        data_dict[columns[i]].append(float(clean_val))
                    except ValueError:
                        data_dict[columns[i]].append(val)
    
    return PenetrationData(data_dict)


if __name__ == "__main__":
    # Quick test
    names = get_table_names()
    print(f"Found {len(names)} tables.")
    if names:
        print(f"First 5: {names[:5]}")
        data = get_penetration_data(names[0])
        print(f"Data for {names[0]}: {list(data.keys())[:5]}... (Rows: {len(data.get('Range', []))})")
