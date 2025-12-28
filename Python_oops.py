import pandas as pd
import numpy as np

data = {
    "source_airport": ["LHR", "LHR", "CDG", "AMS"],
    "destination_airport": ["JFK", "AMS", "LHR", "LHR"],
    "price": [550, 120, 180, 150],
    "departure_time": [
        "2025-05-12 09:30",
        "2025-05-12 10:00",
        "2025-05-12 14:00",
        "2025-05-12 07:00"
    ],
    "arrival_time": [
        "2025-05-12 12:30",
        "2025-05-12 12:00",
        "2025-05-12 15:00",
        "2025-05-12 08:00"
    ]
}

df = pd.DataFrame(data)

def filter_and_sort_flights(df, source=None, destination=None):
    # Step 1: Apply filters
    filtered_df = df.copy()
    if source:
        filtered_df = filtered_df[filtered_df["source_airport"] == source]
    if destination:
        filtered_df = filtered_df[filtered_df["destination_airport"] == destination]

    # Step 2: Sort by price (ascending)
    filtered_df = filtered_df.sort_values(by="price", ascending=True)

    # Step 3: Return relevant columns
    return filtered_df[[
        "source_airport",
        "destination_airport",
        "price",
        "departure_time",
        "arrival_time"
    ]]