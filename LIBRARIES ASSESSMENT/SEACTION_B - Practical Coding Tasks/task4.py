'''
Task 4 : Full EDA Pipeline — Food Delivery Insights (NumPy 
                                                    
Build an end-to-end exploratory analysis pipeline that generates, cleans, enriches, and
visualises a synthetic food delivery dataset using all four modules in sequence.

* Use NumPy (seed=7) to generate a 200-row dataset with columns: order_value (uniform Rs
100–Rs 800), distance_km (uniform 1–20), delivery_time_mins (normal ?=30, ?=8), rating
(uniform 1.0–5.0), and discount_pct (uniform 0–30); load it into a Pandas DataFrame.
                                     
* Artificially introduce 5% null values into the delivery_time_mins and rating columns using
np.random.choice(); then fill all nulls with the respective column medians.

* Add a derived column: delivery_speed_kmph = distance_km / (delivery_time_mins / 60);
classify each row into a speed_band category ('Fast', 'Normal', 'Slow') using pd.qcut() on
delivery_speed_kmph with 3 equal-frequency bins.

* Produce a Seaborn heatmap of the Pearson correlation matrix for all numeric columns with
annotated values (annot=True) and a diverging colour palette; save as
correlation_heatmap.png.

* Produce a Seaborn pairplot of order_value, distance_km, delivery_time_mins, and rating,
coloured by speed_band; save as pairplot.png. Both charts must be saved at DPI >= 150 using
plt.savefig().
'''

#CODE ANSWER :


import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Random seed fix karna
np.random.seed(7)

# 2. Synthetic Data Generate karna (200 rows)
order_value = np.random.uniform(100, 800, 200)
distance_km = np.random.uniform(1, 20, 200)
delivery_time_mins = np.random.normal(30, 8, 200)
rating = np.random.uniform(1.0, 5.0, 200)
discount_pct = np.random.uniform(0, 30, 200)

# DataFrame banana
df = pd.DataFrame({
    'order_value': order_value,
    'distance_km': distance_km,
    'delivery_time_mins': delivery_time_mins,
    'rating': rating,
    'discount_pct': discount_pct
})

# 3. Artificially 5% null values introduce karna
# 200 rows ka 5% = 10 rows
null_indices_time = np.random.choice(df.index, size=10, replace=False)
null_indices_rating = np.random.choice(df.index, size=10, replace=False)

df.loc[null_indices_time, 'delivery_time_mins'] = np.nan
df.loc[null_indices_rating, 'rating'] = np.nan

# Null values ko median se fill karna
df['delivery_time_mins'] = df['delivery_time_mins'].fillna(df['delivery_time_mins'].median())
df['rating'] = df['rating'].fillna(df['rating'].median())

# 4. Derived column: delivery_speed_kmph
df['delivery_speed_kmph'] = df['distance_km'] / (df['delivery_time_mins'] / 60)

# Speed band classify karna using pd.qcut (3 equal bins)
df['speed_band'] = pd.qcut(df['delivery_speed_kmph'], q=3, labels=['Slow', 'Normal', 'Fast'])

# 5. Seaborn Heatmap (Correlation Matrix)
plt.figure(figsize=(8, 6))
numeric_df = df.select_dtypes(include=[np.number])  # sirf numeric columns
corr_matrix = numeric_df.corr()

sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig('correlation_heatmap.png', dpi=150)
plt.show()

# 6. Seaborn Pairplot
cols_for_pairplot = ['order_value', 'distance_km', 'delivery_time_mins', 'rating']
pairplot_fig = sns.pairplot(df, vars=cols_for_pairplot, hue='speed_band')
pairplot_fig.fig.suptitle("Pairplot colored by Speed Band", y=1.02)

pairplot_fig.savefig('pairplot.png', dpi=150)
plt.show()
