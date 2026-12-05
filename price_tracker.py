import os
import sqlite3
import pandas as pd
from bs4 import BeautifulSoup

def parse_price(raw_text):
    cleaned = raw_text.replace("$", "").replace(",", "").strip()
    return float(cleaned)

def scrape_store_file(file_path, store_id):
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Target HTML file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file.read(), "html.parser")

    extracted_items = []
    cards = soup.find_all("div", class_="product-card")

    for card in cards:
        sku = card.get("data-sku", "UNKNOWN").strip()
        title = card.find("h2", class_="title").get_text(strip=True)
        price_str = card.find("span", class_="price").get_text(strip=True)
        status = card.find("span", class_="availability").get_text(strip=True)

        extracted_items.append(
            {
                "store_id": store_id,
                "sku": sku,
                "product_name": title,
                "price": parse_price(price_str),
                "availability": status,
            }
        )

    return extracted_items

def save_to_database(db_name, records):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS price_quotes")
    cursor.execute("DROP TABLE IF EXISTS stores")

    cursor.execute(
        """
        CREATE TABLE stores (
            store_id INTEGER PRIMARY KEY,
            store_name TEXT NOT NULL,
            website_file TEXT NOT NULL
        )
        """
    )

    cursor.execute(
        """
        CREATE TABLE price_quotes (
            quote_id INTEGER PRIMARY KEY AUTOINCREMENT,
            store_id INTEGER,
            sku TEXT,
            product_name TEXT,
            price REAL,
            availability TEXT,
            FOREIGN KEY (store_id) REFERENCES stores (store_id)
        )
        """
    )

    stores_info = [
        (1, "Alpha Tech Store", "store_alpha.html"),
        (2, "Beta Electronics", "store_beta.html"),
    ]
    cursor.executemany(
        "INSERT INTO stores (store_id, store_name, website_file) VALUES (?, ?, ?)",
        stores_info,
    )

    for item in records:
        cursor.execute(
            """
            INSERT INTO price_quotes (store_id, sku, product_name, price, availability)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                item["store_id"],
                item["sku"],
                item["product_name"],
                item["price"],
                item["availability"],
            ),
        )

    conn.commit()
    return conn

def export_market_comparison(conn, excel_output):
    query = """
        SELECT 
            price_quotes.sku AS SKU,
            price_quotes.product_name AS Product,
            stores.store_name AS Competitor,
            price_quotes.price AS Price_USD,
            price_quotes.availability AS Stock_Status
        FROM price_quotes
        INNER JOIN stores ON price_quotes.store_id = stores.store_id
        ORDER BY price_quotes.sku ASC, price_quotes.price ASC
    """
    comparison_df = pd.read_sql_query(query, conn)
    comparison_df.to_excel(excel_output, index=False)

    best_deals_query = """
        SELECT 
            product_name AS Product,
            MIN(price) AS Lowest_Price_USD,
            ROUND(AVG(price), 2) AS Average_Price_USD
        FROM price_quotes
        WHERE availability = 'In Stock'
        GROUP BY product_name
    """
    deals_df = pd.read_sql_query(best_deals_query, conn)

    print(f"Scraping complete. Full comparison saved to '{excel_output}'.")
    print("\n--- Best In-Stock Market Prices ---")
    print(deals_df.to_string(index=False))

def main():
    db_file = "market_prices.db"
    output_excel = "price_comparison_report.xlsx"

    try:
        alpha_data = scrape_store_file("store_alpha.html", store_id=1)
        beta_data = scrape_store_file("store_beta.html", store_id=2)
        all_records = alpha_data + beta_data

        connection = save_to_database(db_file, all_records)
        export_market_comparison(connection, output_excel)
        connection.close()
    except Exception as err:
        print(f"Scraper execution failed: {err}")

if __name__ == "__main__":
    main()