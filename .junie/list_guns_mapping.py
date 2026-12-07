import os
from utils.navweaps_parser import get_table_names

def list_guns_by_nation():
    """
    Lists all unique gun names found in the penetration HTML files, 
    grouped by nation for easy manual mapping.
    """
    base_dir = os.path.join('raw_data', 'penetration')
    nations = {
        'Britain': 'Penetration_Britain.html',
        'France': 'Penetration_France.html',
        'Germany': 'Penetration_Germany.html',
        'Italy': 'Penetration_Italy.html',
        'Japan': 'Penetration_Japan.html',
        'United_States': 'Penetration_United_States.html'
    }

    print("=== NAVWEAPS GUN PENETRATION TABLES BY NATION ===")
    print("Format: table_name -> [YOUR MAPPING HERE]\n")

    for nation, filename in nations.items():
        path = os.path.join(base_dir, filename)
        if not os.path.exists(path):
            continue
        
        print(f"--- {nation} ---")
        
        # We use a custom scan for each file to keep them grouped by nation
        from bs4 import BeautifulSoup
        with open(path, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f, 'html.parser')
            # Extract unique h2 names in this specific file
            names = []
            for h2 in soup.find_all('h2'):
                name = h2.get_text().strip()
                if name and name not in names:
                    names.append(name)
            
            for name in sorted(names):
                print(f"{name:<60} -> ")
        print()

if __name__ == "__main__":
    list_guns_by_nation()
