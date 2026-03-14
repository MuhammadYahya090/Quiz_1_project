import sys
import os

# Ensure the src directory is in the path so imports work perfectly
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from scraper.crawler import run_crawler
from scraper.exporters import export_data

def main():
    target_url = "https://webscraper.io/test-sites/e-commerce/static"
    print("Initializing scraper...")
    
    products = run_crawler(target_url)
    
    if not products:
        print("No products were found. Check your crawler logic!")
        return
        
    print(f"Crawling finished. Found {len(products)} total items (including potential duplicates).")
    export_data(products)
    print("Check the /data folder for your output files.")

if __name__ == "__main__":
    main()