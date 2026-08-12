import re
import pandas as pd


EMAIL_PATTERN = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def validate_required_columns(df):
    required_columns = [
        "customer_id",
        "name",
        "email",
        "age",
        "city",
        "amount"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    return missing_columns


def validate_customer_id(df):
    return (
        df["customer_id"].notna()
        & df["customer_id"].astype(str).str.isnumeric()
        & ~df["customer_id"].duplicated(keep=False)
    )


def validate_name(df):
    return df["name"].notna() & (df["name"].astype(str).str.strip() != "")


def validate_email(df):
    return (
        df["email"].notna()
        & df["email"].astype(str).str.match(EMAIL_PATTERN)
    )


def validate_age(df):
    return (
        df["age"].notna()
        & (df["age"] >= 18)
        & (df["age"] <= 100)
    )


def validate_amount(df):
    return (
        df["amount"].notna()
        & (df["amount"] >= 0)
    )


def validate_dataframe(df):

    required_columns = validate_required_columns(df)

    if required_columns:
        raise ValueError(
            f"Missing columns: {required_columns}"
        )

    result = df.copy()

    result["valid_customer_id"] = validate_customer_id(result)
    result["valid_name"] = validate_name(result)
    result["valid_email"] = validate_email(result)
    result["valid_age"] = validate_age(result)
    result["valid_amount"] = validate_amount(result)

    validation_columns = [
        "valid_customer_id",
        "valid_name",
        "valid_email",
        "valid_age",
        "valid_amount"
    ]

    result["is_valid"] = result[validation_columns].all(axis=1)

    return result


def split_valid_invalid(df):

    validated = validate_dataframe(df)

    valid_data = validated[
        validated["is_valid"]
    ].copy()

    invalid_data = validated[
        ~validated["is_valid"]
    ].copy()

    return valid_data, invalid_data