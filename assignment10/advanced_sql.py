import sqlite3

conn = None

try:
    conn = sqlite3.connect("../db/lesson.db")
    conn.execute("PRAGMA foreign_keys = 1")
    cursor = conn.cursor()
# Task 1
    query = """
        SELECT orders.order_id,
               SUM(products.price * line_items.quantity) AS total_price
        FROM orders
        JOIN line_items
        ON orders.order_id = line_items.order_id
        JOIN products
        ON line_items.product_id = products.product_id
        GROUP BY orders.order_id
        ORDER BY orders.order_id
        LIMIT 5;
    """

    cursor.execute(query)

    print("Task 1: Total price of the first five orders")

    for row in cursor.fetchall():
        print(row)
# Task 2
    query = """
        SELECT customers.customer_name,
               AVG(order_totals.total_price) AS average_total_price
        FROM customers
        LEFT JOIN (
            SELECT orders.customer_id AS customer_id_b,
                   SUM(products.price * line_items.quantity) AS total_price
            FROM orders
            JOIN line_items
            ON orders.order_id = line_items.order_id
            JOIN products
            ON line_items.product_id = products.product_id
            GROUP BY orders.order_id, orders.customer_id
        ) AS order_totals
        ON customers.customer_id = order_totals.customer_id_b
        GROUP BY customers.customer_id, customers.customer_name;
    """

    cursor.execute(query)

    print("\nTask 2: Average order price for each customer")

    for row in cursor.fetchall():
        print(row)
    # Task 3
    print("\nTask 3: Create a new order")

    
    cursor.execute(
        "SELECT customer_id FROM customers WHERE customer_name = ?",
        ("Perez and Sons",)
    )
    customer_id = cursor.fetchone()[0]

    
    cursor.execute(
        "SELECT employee_id FROM employees WHERE first_name = ? AND last_name = ?",
        ("Miranda", "Harris")
    )
    employee_id = cursor.fetchone()[0]

    
    cursor.execute("""
        SELECT product_id FROM products
        ORDER BY price, product_id
        LIMIT 5
    """)

    products = cursor.fetchall()

    
    with conn:
        cursor.execute("""
            INSERT INTO orders (customer_id, employee_id, date)
            VALUES (?, ?, date('now'))
        """, (customer_id, employee_id))

        order_id = cursor.lastrowid

        for product in products:
            cursor.execute("""
                INSERT INTO line_items
                (order_id, product_id, quantity)
                VALUES (?, ?, ?)
            """, (order_id, product[0], 10))

   
    print("New order ID:", order_id)

    cursor.execute("""
        SELECT line_items.line_item_id,
               line_items.quantity,
               products.product_name
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
        WHERE line_items.order_id = ?
    """, (order_id,))

    for row in cursor.fetchall():
        print(row)
    # Task 4
    query = """
        SELECT employees.employee_id,
               employees.first_name,
               employees.last_name,
               COUNT(orders.order_id) AS order_count
        FROM employees
        JOIN orders
        ON employees.employee_id = orders.employee_id
        GROUP BY employees.employee_id,
                 employees.first_name,
                 employees.last_name
        HAVING COUNT(orders.order_id) > 5;
    """

    cursor.execute(query)

    print("\nTask 4: Employees with more than five orders")

    for row in cursor.fetchall():
        print(row)   
except sqlite3.Error as error:
    print(f"Database error: {error}")

finally:
    if conn is not None:
        conn.close()