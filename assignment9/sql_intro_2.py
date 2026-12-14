import pandas as pd
import sqlite3

conn = None

try:
    conn = sqlite3.connect("../db/lesson.db")

    # Retrieve data using a JOIN
    sql_statement = """
        SELECT line_items.line_item_id,
               line_items.quantity,
               products.product_id,
               products.product_name,
               products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
    """

    df = pd.read_sql_query(sql_statement, conn)

    # Print the first five rows
    print("Original DataFrame:")
    print(df.head())

    # Calculate the total price
    df["total"] = df["quantity"] * df["price"]

    print("\nDataFrame with total:")
    print(df.head())

    # Group data by product ID
    summary = df.groupby("product_id").agg({
        "line_item_id": "count",
        "total": "sum",
        "product_name": "first"
    })

    print("\nGrouped DataFrame:")
    print(summary.head())

    # Sort by product name
    summary = summary.sort_values("product_name")

    # Save results to a CSV file
    summary.to_csv("order_summary.csv")

    print("\nOrder summary saved successfully.")

except (sqlite3.Error, pd.errors.DatabaseError) as error:
    print(f"Database error: {error}")

finally:
    if conn is not None:
        conn.close()