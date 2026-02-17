import sqlite3

def init_db():
    #creates database
    conn = sqlite3.connect('data/prices.db')
    cursor = conn.cursor()

    #table 1 - product info normalized
    cursor.execute('''CREATE TABLE IF NOT EXISTS products 
                      (id INTEGER PRIMARY KEY, name TEXT, url TEXT UNIQUE)''')

    #table 2 - time series price data - foreign key link
    cursor.execute('''CREATE TABLE IF NOT EXISTS price_history(id INTEGER PRIMARY KEY, product_id INTEGER, price REAL, timestamp DATETIME DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(product_id) REFERENCES products(id))''')

    conn.commit()
    conn.close()

def save_price(product_name, url, price):
    conn = sqlite3.connect('data/prices.db')
    cursor = conn.cursor()

    #1. insert product if it doesnt exist
    cursor.execute("INSERT OR IGNORE INTO PRODUCTS (name, url) VALUES (?, ?)",(product_name, url))

    #2. get product ID
    cursor.execute("SELECT id FROM products WHERE url = ?", (url,))
    product_id = cursor.fetchone()[0]

    #3. insert new price timestamp
    cursor.execute("INSERT INTO price_history (product_id, price) VALUES (?, ?)", (product_id, price))

    conn.commit()
    conn.close()
    print(f"Successfully saved ${price} to database for {product_name}")
