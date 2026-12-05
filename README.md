# Competitor Price Scraper & SQL Tracker

A Python web scraping and market intelligence tool that parses product catalogs from HTML pages, cleans currency strings, stores structured quotes in a relational SQLite database, and exports competitor price comparisons to Excel.

## Key Capabilities

* **HTML Parsing (`BeautifulSoup`)**: Extracts SKU codes, product titles, raw prices, and stock availability from product cards.
* **Data Normalization**: Strips currency symbols and thousand separators to convert raw strings into clean numeric values.
* **Relational Database (`SQLite`)**: Organizes vendor metadata (`stores`) and product listings (`price_quotes`) using foreign keys.
* **Market Analysis (`SQL` + `Pandas`)**: Uses `INNER JOIN`, `GROUP BY`, and aggregate functions (`MIN`, `AVG`) to identify the lowest in-stock price for each item and exports the full comparison to Excel.

## Project Structure

* `build_mock_pages.py`: Generates two sample competitor storefront HTML files (`store_alpha.html` and `store_beta.html`) for self-contained testing.
* `price_tracker.py`: Main scraping and analytics script that populates `market_prices.db` and generates `price_comparison_report.xlsx`.

## Setup & Usage

1. Install the required packages:
   ```bash
   pip install beautifulsoup4 pandas openpyxl
   ```

2. Generate the sample HTML storefronts:
   ```bash
   python build_mock_pages.py
   ```

3. Run the price scraper and generate the Excel report:
   ```bash
   python price_tracker.py
   ```

## Sample Terminal Output

```text
Scraping complete. Full comparison saved to 'price_comparison_report.xlsx'.

--- Best In-Stock Market Prices ---
               Product  Lowest_Price_USD  Average_Price_USD
    Dell UltraSharp 27             420.5             432.75
Keychron K2 Mechanical              85.5              85.50
   ThinkPad X1 Carbon            1195.0            1222.50
```
