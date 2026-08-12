import pandas as pd


def test_incremental_logic():

    existing_ids = {1, 2, 3, 4, 5}

    incoming_data = pd.DataFrame({
        "customer_id": [4, 5, 6, 7, 8],
        "name": [
            "A",
            "B",
            "C",
            "D",
            "E"
        ]
    })

    new_data = incoming_data[
        ~incoming_data["customer_id"].isin(
            existing_ids
        )
    ]

    assert list(
        new_data["customer_id"]
    ) == [6, 7, 8]