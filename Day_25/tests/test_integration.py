from transformations.customer_transform import (
    transform_customers
)

from transformations.product_transform import (
    transform_products
)

from transformations.order_transform import (
    transform_orders
)


def test_complete_transformation():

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

    assert len(customers) > 0

    assert len(products) > 0

    assert len(orders) > 0

    assert "revenue" in orders.columns