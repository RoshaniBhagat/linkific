def check_duplicates(df, column):

    count = df[column].duplicated().sum()

    return {
        "column": column,
        "duplicate_count": int(count),
        "passed": count == 0
    }