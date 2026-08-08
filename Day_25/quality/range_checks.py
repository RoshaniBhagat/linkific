def check_range(
    df,
    column,
    minimum=None,
    maximum=None
):

    invalid_count = 0

    if minimum is not None:

        invalid_count += (
            df[column] < minimum
        ).sum()

    if maximum is not None:

        invalid_count += (
            df[column] > maximum
        ).sum()

    return {
        "column": column,
        "invalid_count": int(invalid_count),
        "passed": bool(invalid_count == 0)
    }