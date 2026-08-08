def check_nulls(df, columns):

    results = {}

    for column in columns:

        count = df[column].isnull().sum()

        results[column] = {
            "null_count": int(count),
            "passed": count == 0
        }

    return results