from database.connection import get_connection


def delete_customer(customer_id):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM day25.customers
            WHERE customer_id = %s
            """,
            (customer_id,)
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()


def delete_product(product_id):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM day25.products
            WHERE product_id = %s
            """,
            (product_id,)
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()


def delete_order(order_id):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            DELETE FROM day25.orders
            WHERE order_id = %s
            """,
            (order_id,)
        )

        conn.commit()

    except Exception:

        conn.rollback()

        raise

    finally:

        cursor.close()
        conn.close()