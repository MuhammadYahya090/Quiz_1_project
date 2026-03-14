# E-Commerce Catalog Scraper (Mini-Project)

## Project Purpose
This project is a modular web scraper built in Python to extract structured data from the [Web Scraper Test Site](https://webscraper.io/test-sites/e-commerce/static). It demonstrates professional data engineering practices, including automated discovery of site hierarchy, handling pagination, and generating analytical summaries.

## Technical Setup & Installation

This project uses **uv**, an extremely fast Python package and project manager.

1.  **Clone the Repository:**
    ```bash
    git clone <your-repo-url>
    cd catalog_scraper
    ```

2.  **Install Dependencies:**
    Ensure you have `uv` installed. If not, install it via `pip install uv`. Then run:
    ```bash
    uv sync
    ```
    This will automatically create a virtual environment and install `requests` and `beautifulsoup4`.

## Running the Project

To execute the full scraping and data export pipeline, run:

```bash
uv run python src/main.py

Upon completion, you will find two files in the /data directory:

products.csv: The full raw dataset.

category_summary.csv: Aggregated statistics per subcategory.

Git Branching Workflow
The project followed a professional feature-branching strategy to maintain a clean main branch:

main: The stable, production-ready branch.

dev: Integration branch for all features.

feature/catalog-navigation: Implementation of category discovery and pagination logic.

feature/product-details: Implementation of the HTML parsing and data extraction logic.

fix/url-resolution: Resolved issues with relative pathing for images and links.

fix/deduplication: Added logic to filter out duplicate product entries based on URLs.

Assumptions
Static Content: The scraper assumes the target site is static HTML and does not require a headless browser (like Selenium) for JavaScript rendering.

Site Structure: It assumes the sidebar (#side-menu) remains the primary method for discovering the category hierarchy.

Retry Logic: A simple 3-retry mechanism is assumed sufficient for handling minor network hiccups.

Limitations
Rate Limiting: The scraper does not currently implement advanced proxy rotation or sophisticated delays; it is designed for a friendly "test site" environment.

Schema Changes: If the website changes its CSS class names (e.g., changing .price to .amount), the parsers.py file will require manual updates.

Memory Constraints: The scraper stores all products in a list in memory before exporting. For a site with millions of products, a "stream-to-file" approach would be required.