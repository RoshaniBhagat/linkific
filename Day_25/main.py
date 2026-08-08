from transformations.customer_transform import (
    transform_customers
)

from transformations.product_transform import (
    transform_products
)

from transformations.order_transform import (
    transform_orders
)

from quality.quality_runner import (
    run_all_checks
)

from incremental.upsert import (
    upsert_customer,
    upsert_product,
    upsert_order
)

from error_handling.logger import logger


def main():

    try:

        logger.info(
            "DAY 25 ETL STARTED"
        )

        # ==================================
        # STEP 1: TRANSFORMATION
        # ==================================

        customers = transform_customers(
            "data/customers.csv"
        )

        products = transform_products(
            "data/products.csv"
        )

        orders = transform_orders(
            "data/orders.csv",
            "data/products.csv"
        )

        print(
            "Transformation completed."
        )

        logger.info(
            "Transformation completed."
        )

        # ==================================
        # STEP 2: DATA QUALITY
        # ==================================

        results = run_all_checks(
            customers,
            products,
            orders
        )

        print(
            "\nDATA QUALITY RESULTS"
        )

        print(
            "===================="
        )

        failed = 0

        for check, result in results.items():

            print(
                f"{check}: {result}"
            )

        # ==================================
        # STEP 3: LOAD
        # ==================================

        if failed == 0:

            for _, row in customers.iterrows():

                upsert_customer(row)

            for _, row in products.iterrows():

                upsert_product(row)

            for _, row in orders.iterrows():

                upsert_order(row)

            print(
                "\nData loaded successfully."
            )

            logger.info(
                "Data loaded successfully."
            )

        else:

            print(
                "Data quality failed."
            )

        logger.info(
            "DAY 25 ETL COMPLETED"
        )

    except Exception as error:

        logger.exception(
            "DAY 25 ETL FAILED"
        )

        print(
            f"ETL FAILED: {error}"
        )


if __name__ == "__main__":
    main()