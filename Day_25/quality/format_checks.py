import re


def is_valid_email(email):

    pattern = (
        r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    )

    return bool(
        re.match(pattern, str(email))
    )


def check_email_format(
    df,
    column="email"
):

    invalid_count = 0

    for email in df[column]:

        if not is_valid_email(email):
            invalid_count += 1

    return {
        "column": column,
        "invalid_count": invalid_count,
        "passed": invalid_count == 0
    }