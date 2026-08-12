import pandas as pd

from scripts.validation import validate_dataframe


def test_valid_data():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [25],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert result["is_valid"].iloc[0] == True


def test_invalid_email():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["invalid-email"],
        "age": [25],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert result["is_valid"].iloc[0] == False


def test_negative_amount():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [25],
        "city": ["Mangalore"],
        "amount": [-500]
    })

    result = validate_dataframe(df)

    assert result["is_valid"].iloc[0] == False


def test_invalid_age():

    df = pd.DataFrame({
        "customer_id": [1],
        "name": ["John"],
        "email": ["john@gmail.com"],
        "age": [150],
        "city": ["Mangalore"],
        "amount": [1000]
    })

    result = validate_dataframe(df)

    assert result["is_valid"].iloc[0] == False