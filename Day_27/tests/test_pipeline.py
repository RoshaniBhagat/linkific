import pandas as pd

from scripts.validation import split_valid_invalid
from scripts.transform import transform_data


def test_end_to_end_processing():

    df = pd.DataFrame({
        "customer_id": [1, 2],
        "name": ["John", "Jane"],
        "email": [
            "john@gmail.com",
            "jane@gmail.com"
        ],
        "age": [25, 30],
        "city": ["mangalore", "bangalore"],
        "amount": [1000, 2000]
    })

    valid, invalid = split_valid_invalid(df)

    transformed = transform_data(valid)

    assert len(invalid) == 0
    assert len(transformed) == 2
    assert transformed.iloc[0]["city"] == "Mangalore"
    assert transformed.iloc[0]["email"] == "john@gmail.com"