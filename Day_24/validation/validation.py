from database.connection import get_connection


def validate():

    conn = get_connection()
    cursor = conn.cursor()

    print("=" * 50)
    print("DATA WAREHOUSE VALIDATION")
    print("=" * 50)

    tables = [
        "dim_customer",
        "dim_product",
        "dim_store",
        "dim_date",
        "fact_sales"
    ]

    for table in tables:

        cursor.execute(f"""

            SELECT COUNT(*)

            FROM warehouse.{table}

        """)

        count = cursor.fetchone()[0]

        print(f"{table:<20} : {count}")

    print("\nChecking Referential Integrity...")

    checks = {

        "Customer":
        """
        SELECT COUNT(*)
        FROM warehouse.fact_sales f
        LEFT JOIN warehouse.dim_customer c
        ON f.customer_key=c.customer_key
        WHERE c.customer_key IS NULL
        """,

        "Product":
        """
        SELECT COUNT(*)
        FROM warehouse.fact_sales f
        LEFT JOIN warehouse.dim_product p
        ON f.product_key=p.product_key
        WHERE p.product_key IS NULL
        """,

        "Store":
        """
        SELECT COUNT(*)
        FROM warehouse.fact_sales f
        LEFT JOIN warehouse.dim_store s
        ON f.store_key=s.store_key
        WHERE s.store_key IS NULL
        """,

        "Date":
        """
        SELECT COUNT(*)
        FROM warehouse.fact_sales f
        LEFT JOIN warehouse.dim_date d
        ON f.date_key=d.date_key
        WHERE d.date_key IS NULL
        """
    }

    for name, query in checks.items():

        cursor.execute(query)

        issues = cursor.fetchone()[0]

        print(f"{name:<15}: {issues} issue(s)")

    print("\nValidation Completed Successfully")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    validate()