from quality.null_checks import check_nulls
from quality.duplicate_checks import check_duplicates
from quality.range_checks import check_range
from quality.format_checks import check_email_format
from quality.referential_checks import (
    check_referential_integrity
)


def run_all_checks(
    customers,
    products,
    orders
):

    results = {}

    # ----------------------------
    # CUSTOMER CHECKS
    # ----------------------------

    results["customer_nulls"] = check_nulls(
        customers,
        [
            "customer_id",
            "name",
            "email"
        ]
    )

    results["customer_duplicates"] = (
        check_duplicates(
            customers,
            "customer_id"
        )
    )

    results["email_format"] = (
        check_email_format(
            customers
        )
    )

    results["customer_age"] = (
        check_range(
            customers,
            "age",
            minimum=18,
            maximum=100
        )
    )

    # ----------------------------
    # PRODUCT CHECKS
    # ----------------------------

    results["product_price"] = (
        check_range(
            products,
            "price",
            minimum=0
        )
    )

    results["product_duplicates"] = (
        check_duplicates(
            products,
            "product_id"
        )
    )

    # ----------------------------
    # ORDER CHECKS
    # ----------------------------

    results["order_quantity"] = (
        check_range(
            orders,
            "quantity",
            minimum=1
        )
    )

    results["order_duplicates"] = (
        check_duplicates(
            orders,
            "order_id"
        )
    )

    # ----------------------------
    # REFERENTIAL INTEGRITY
    # ----------------------------

    results["customer_reference"] = (
        check_referential_integrity(
            orders,
            customers,
            "customer_id",
            "customer_id"
        )
    )

    results["product_reference"] = (
        check_referential_integrity(
            orders,
            products,
            "product_id",
            "product_id"
        )
    )

    return results