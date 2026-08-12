import pandas as pd

from scripts.validation import validate_dataframe


def test_boundary_age_18_is_valid():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [18],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert bool(result["is_valid"].iloc[0]) is True


def test_boundary_age_100_is_valid():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [100],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert bool(result["is_valid"].iloc[0]) is True


def test_age_101_is_invalid():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [101],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert bool(result["is_valid"].iloc[0]) is False