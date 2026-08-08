from database.connection import get_connection


def upsert_customer(row):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO day25.customers
            (
                customer_id,
                name,
                email,
                city,
                age,
                updated_at
            )
            VALUES (
                %s, %s, %s, %s, %s,
                CURRENT_TIMESTAMP
            )

            ON CONFLICT (customer_id)

            DO UPDATE SET
                name = EXCLUDED.name,
                email = EXCLUDED.email,
                city = EXCLUDED.city,
                age = EXCLUDED.age,
                updated_at = CURRENT_TIMESTAMP
            """,
            (
                int(row["customer_id"]),
                row["name"],
                row["email"],
                row["city"],
                int(row["age"])
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()


def upsert_product(row):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO day25.products
            (
                product_id,
                product_name,
                category,
                price,
                updated_at
            )
            VALUES (
                %s, %s, %s, %s,
                CURRENT_TIMESTAMP
            )

            ON CONFLICT (product_id)

            DO UPDATE SET
                product_name =
                    EXCLUDED.product_name,
                category =
                    EXCLUDED.category,
                price =
                    EXCLUDED.price,
                updated_at =
                    CURRENT_TIMESTAMP
            """,
            (
                int(row["product_id"]),
                row["product_name"],
                row["category"],
                float(row["price"])
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()


def upsert_order(row):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO day25.orders
            (
                order_id,
                customer_id,
                product_id,
                quantity,
                order_date,
                status,
                revenue,
                updated_at
            )
            VALUES (
                %s, %s, %s, %s,
                %s, %s, %s,
                CURRENT_TIMESTAMP
            )

            ON CONFLICT (order_id)

            DO UPDATE SET
                customer_id =
                    EXCLUDED.customer_id,
                product_id =
                    EXCLUDED.product_id,
                quantity =
                    EXCLUDED.quantity,
                order_date =
                    EXCLUDED.order_date,
                status =
                    EXCLUDED.status,
                revenue =
                    EXCLUDED.revenue,
                updated_at =
                    CURRENT_TIMESTAMP
            """,
            (
                int(row["order_id"]),
                int(row["customer_id"]),
                int(row["product_id"]),
                int(row["quantity"]),
                row["order_date"].date(),
                row["status"],
                float(row["revenue"])
            )
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()