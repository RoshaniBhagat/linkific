def check_referential_integrity(
    child_df,
    parent_df,
    child_column,
    parent_column
):

    parent_values = set(
        parent_df[parent_column]
    )

    invalid = child_df[
        ~child_df[child_column].isin(
            parent_values
        )
    ]

    return {
        "child_column": child_column,
        "invalid_count": len(invalid),
        "passed": len(invalid) == 0
    }