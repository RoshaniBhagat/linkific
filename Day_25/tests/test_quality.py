import pandas as pd

from quality.range_checks import (
    check_range
)

from quality.duplicate_checks import (
    check_duplicates
)

from quality.format_checks import (
    check_email_format
)


def test_range_check():

    df = pd.DataFrame({
        "price": [100, 200, 300]
    })

    result = check_range(
        df,
        "price",
        minimum=0
    )

    assert result["passed"] is True


def test_duplicate_check():

    df = pd.DataFrame({
        "id": [1, 2, 2, 3]
    })

    result = check_duplicates(
        df,
        "id"
    )

    assert (
        result["duplicate_count"]
        == 1
    )


def test_email_check():

    df = pd.DataFrame({
        "email": [
            "abc@gmail.com",
            "test@yahoo.com"
        ]
    })

    result = check_email_format(df)

    assert result["passed"] is True