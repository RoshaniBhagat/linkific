import pandas as pd

from incremental.cdc import (
    detect_changes
)


def test_new_records():

    source = pd.DataFrame({

        "id": [1, 2, 3],

        "name": [
            "A",
            "B",
            "C"
        ]
    })

    target = pd.DataFrame({

        "id": [1, 2],

        "name": [
            "A",
            "B"
        ]
    })

    new_records, changed, deleted = (
        detect_changes(
            source,
            target,
            "id"
        )
    )

    assert len(new_records) == 1

    assert len(deleted) == 0