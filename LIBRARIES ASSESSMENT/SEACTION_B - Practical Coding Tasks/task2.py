'''
Task 2 : Restaurant Performance Analyser (Pandas) :

Build a Pandas program that creates a food delivery dataset and produces a filtered, ranked
summary of restaurant performance using groupby aggregation.

* Construct a DataFrame with at least 40 rows containing columns: restaurant_name (5 unique
names), city (3 unique cities), order_value, delivery_time_mins, rating (1.0–5.0), and
cuisine_type (3 types).

* Use groupby() and agg() in a single method chain to compute: mean order value, mean
delivery time, and mean rating — grouped by restaurant_name.

*Filter the grouped result to retain only restaurants with a mean rating above 4.0 and a mean
delivery time below 35 minutes.

*Sort the final output by mean order value in descending order, reset the index, and print the
complete result with column headers clearly visible.
'''

#CODE ANSWER : 

import numpy as np
import pandas as pd

np.random.seed(42)
n_rows = 40

restaurants = [
    "Spicy Bites",
    "Pizza Hub",
    "Burger King",
    "Tandoori Hut",
    "Noodle House",
]
cities = ["Ahmedabad", "Mumbai", "Delhi"]
cuisines = ["Indian", "Italian", "Chinese"]

data = {
    "restaurant_name": np.random.choice(restaurants, size=n_rows),
    "city": np.random.choice(cities, size=n_rows),
    "order_value": np.random.uniform(150, 800, size=n_rows).round(2),
    "delivery_time_mins": np.random.randint(20, 40, size=n_rows),
    "rating": np.random.uniform(3.8, 5.0, size=n_rows).round(1),
    "cuisine_type": np.random.choice(cuisines, size=n_rows),
}

df = pd.DataFrame(data)

print(df.head())

result = (
    df.groupby("restaurant_name")
    .agg(
        mean_order_value=("order_value", "mean"),
        mean_delivery_time=("delivery_time_mins", "mean"),
        mean_rating=("rating", "mean"),
    )
    # Filter: rating > 4.0 aur delivery_time < 35
    .query("mean_rating > 4.0 and mean_delivery_time < 35")
    # Sort: Mean order value descending
    .sort_values(by="mean_order_value", ascending=False)
    # Index reset
    .reset_index()
)

print("Filtered & Ranked Restaurant Performance Summary")
print(result.to_string(index=False))