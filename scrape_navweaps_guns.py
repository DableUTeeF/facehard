import os
import re
from bs4 import BeautifulSoup
import requests
import time

def scrape_guns():
    info_dir = 'raw_data/info'
    output_base_dir = 'raw_data/guns'
    
    if not os.path.exists(output_base_dir):
        os.makedirs(output_base_dir)
        
    # Find all WN* files
    files = [f for f in os.listdir(info_dir) if f.startswith('WN') and f.endswith('.html')]
    
    for filename in files:
        country_code = filename.split('_')[0] # e.g. WNUS
        country_name = country_code[2:] # e.g. US
        
        country_dir = os.path.join(output_base_dir, country_name)
        if not os.path.exists(country_dir):
            os.makedirs(country_dir)
            
        print(f"Processing {filename} for {country_name}...")
        
        path = os.path.join(info_dir, filename)
        with open(path, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
            
        # Find all gun links. Usually they start with WN[CountryCode]_ or are relevant guns.
        # Looking at WNUS_Main.html, many are like WNUS_16-50_mk7.php
        # Some might be shared like WNSweden_... if it's used by US.
        
        links = []
        for a in soup.find_all('a', href=True):
            href = a['href']
            # We want .php links that look like weapons pages, not tech indices or main index
            if href.endswith('.php') and not href.endswith('_Main.php') and 'index_' not in href:
                # Resolve relative path if needed, but navweaps links in these files are usually relative
                if href.startswith('../'):
                    # These are likely outside the Weapons directory, might be tech info
                    continue
                links.append(href)
        
        # Unique links
        links = sorted(list(set(links)))
        
        for link in links:
            # Prepare filename
            gun_html_name = link.replace('.php', '.html')
            gun_path = os.path.join(country_dir, gun_html_name)
            
            # Check if file exists in ANY country folder to handle shared guns
            already_downloaded = False
            for d in os.listdir(output_base_dir):
                if os.path.exists(os.path.join(output_base_dir, d, gun_html_name)):
                    already_downloaded = True
                    break
            
            if already_downloaded:
                continue
                
            url = f"https://www.navweaps.com/Weapons/{link}"
            print(f"  Downloading {url}...")
            
            try:
                response = requests.get(url)
                if response.status_code == 200:
                    with open(gun_path, 'w', encoding='utf-8') as gf:
                        gf.write(response.text)
                    time.sleep(0.5) # Be polite
                else:
                    print(f"  Failed to download {url}: Status {response.status_code}")
            except Exception as e:
                print(f"  Error downloading {url}: {e}")

if __name__ == "__main__":
    scrape_guns()
