import pandas as pd

from transformations.customer_transform import (
    transform_customers
)


def test_customer_transformation(
    tmp_path
):

    data = pd.DataFrame({

        "customer_id": [1, 1, 2],

        "name": [
            " Rahul ",
            " Rahul ",
            " Priya "
        ],

        "email": [
            "RAHUL@GMAIL.COM",
            "RAHUL@GMAIL.COM",
            "PRIYA@GMAIL.COM"
        ],

        "city": [
            "bangalore",
            "bangalore",
            "mumbai"
        ],

        "age": [25, 25, 28]
    })

    file = tmp_path / "customers.csv"

    data.to_csv(
        file,
        index=False
    )

    result = transform_customers(
        file
    )

    assert len(result) == 2

    assert (
        result.iloc[0]["email"]
        ==
        result.iloc[0]["email"].lower()
    )