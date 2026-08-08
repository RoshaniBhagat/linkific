import pandas as pd


def detect_changes(
    source_df,
    target_df,
    key_column
):

    source_ids = set(
        source_df[key_column]
    )

    target_ids = set(
        target_df[key_column]
    )

    # New records
    new_ids = (
        source_ids - target_ids
    )

    # Deleted records
    deleted_ids = (
        target_ids - source_ids
    )

    new_records = source_df[
        source_df[key_column].isin(
            new_ids
        )
    ].copy()

    deleted_records = target_df[
        target_df[key_column].isin(
            deleted_ids
        )
    ].copy()

    # Existing records
    common_ids = (
        source_ids & target_ids
    )

    source_common = source_df[
        source_df[key_column].isin(
            common_ids
        )
    ].copy()

    target_common = target_df[
        target_df[key_column].isin(
            common_ids
        )
    ].copy()

    source_common = (
        source_common
        .set_index(key_column)
    )

    target_common = (
        target_common
        .set_index(key_column)
    )

    changed_ids = []

    for record_id in common_ids:

        source_row = source_common.loc[
            record_id
        ]

        target_row = target_common.loc[
            record_id
        ]

        source_values = (
            source_row.drop(
                labels=["updated_at"],
                errors="ignore"
            )
        )

        target_values = (
            target_row.drop(
                labels=["updated_at"],
                errors="ignore"
            )
        )

        if not source_values.equals(
            target_values
        ):

            changed_ids.append(
                record_id
            )

    changed_records = source_df[
        source_df[key_column].isin(
            changed_ids
        )
    ].copy()

    return (
        new_records,
        changed_records,
        deleted_records
    )