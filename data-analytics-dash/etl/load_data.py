from db_connection import get_connection
from extract import load_csv
from transform import clean_sales

def load_csv_to_db(file_path):
    # 1. Extract
    df = load_csv(file_path)

    # 2. Transform
    df = clean_sales(df)

    # 3. Load
    conn = get_connection()
    cur = conn.cursor()

    for _, row in df.iterrows():
        cur.execute(
            """
            INSERT INTO sales_data (date, product, quantity, price)
            VALUES (%s, %s, %s, %s)
            """,
            (row["date"], row["product"], int(row["quantity"]), float(row["price"]))
        )

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Data loaded successfully!")

if __name__ == "__main__":
    load_csv_to_db("data/raw/sales.csv")
