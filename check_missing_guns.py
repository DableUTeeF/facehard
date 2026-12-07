import os
from bs4 import BeautifulSoup

def check_missing():
    info_dir = 'raw_data/info'
    guns_dir = 'raw_data/guns'
    
    # Countries that have folders in raw_data/guns
    processed_countries = [d for d in os.listdir(guns_dir) if os.path.isdir(os.path.join(guns_dir, d))]
    
    for country in processed_countries:
        # Find the source Main file
        main_file = f'WN{country}_Main.html'
        if country == 'Russian':
            main_file = 'WNRussian_Main.html'
            
        path = os.path.join(info_dir, main_file)
        if not os.path.exists(path):
             print(f"Source file {main_file} for {country} not found.")
             continue
        
        with open(path, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
            
        links = []
        for a in soup.find_all('a', href=True):
            href = a['href']
            if href.endswith('.php') and not href.endswith('_Main.php') and 'index_' not in href:
                if not href.startswith('../'):
                    links.append(href.replace('.php', '.html'))
        
        links = set(links)
        
        country_dir = os.path.join(guns_dir, country)
        existing = set(os.listdir(country_dir))
        
        missing = links - existing
        if missing:
            print(f"{country}: {len(existing)} downloaded, {len(missing)} missing.")
        else:
            print(f"{country}: ALL {len(existing)} downloaded.")

if __name__ == "__main__":
    check_missing()
