'''
Section D  —  AI-Augmented Learning :

STEP 1  ·  BUILD WITH AI
Use an AI tool of your choice (ChatGPT, Claude, GitHub Copilot, etc.) to help you write a Python
program that :

* Generates a synthetic food delivery dataset with at least 5 numeric columns and one
  categorical column (e.g., cuisine_type) using NumPy, loaded into a Pandas DataFrame.

* Produces a Seaborn pairplot of all numeric columns, coloured by the categorical column, and
  saves it as a PNG file.

* Computes the Pearson correlation matrix and displays it as a Seaborn heatmap with
  annotated cell values and a diverging colour palette.

* Exports the heatmap as a separate PNG file at DPI 200 with a descriptive filename.

STEP 2  ·  TEST & DEBUG  (WITHOUT AI)
Then, working without AI, run the code on your machine and identify at least one bug, limitation,
or improvement in the AI's solution — for example: missing DPI on savefig(), incorrect
DataFrame dtypes, or a pairplot that breaks when the categorical column has null values. Fix
the issue yourself.

SUBMIT :          All 3 items required

1 The exact prompt(s) you gave the AI tool.
2 The AI's original code and your corrected version (clearly marked).
3 A 3-4 line note explaining what you changed and why the AI's version needed the fix
'''

# CODE ANSWER :

# 1. Exact Prompt Given to the AI
'''
Write a Python program that generates a synthetic food delivery dataset using NumPy and loads it into a Pandas DataFrame. The dataset should contain at least 200 rows, at least 5 numeric columns, and one categorical column called cuisine_type.

Then:
1. Create a Seaborn pairplot of all numeric columns coloured by cuisine_type and save it as a PNG file.
2. Compute the Pearson correlation matrix.
3. Display the correlation matrix as a Seaborn heatmap with annotations and a diverging colour palette.
4. Save the heatmap as a PNG file.
5. Use clear comments throughout the code.
'''

# 2. AI's Original Code

# ```python
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed
np.random.seed(42)

# Generate synthetic dataset
n = 200

data = {
    "delivery_time": np.random.randint(15, 60, n),
    "distance_km": np.random.uniform(1, 20, n),
    "order_value": np.random.uniform(100, 1000, n),
    "driver_rating": np.random.uniform(3.5, 5.0, n),
    "customer_rating": np.random.uniform(3.0, 5.0, n),
    "cuisine_type": np.random.choice(
        ["Indian", "Chinese", "Italian", "Mexican"],
        n
    )
}

df = pd.DataFrame(data)

# Pairplot
sns.pairplot(df, hue="cuisine_type")
plt.savefig("food_delivery_pairplot.png")
plt.close()

# Correlation matrix
corr = df.corr(numeric_only=True)

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Food Delivery Correlation Heatmap")
plt.savefig("food_delivery_heatmap.png")
plt.show()

# Corrected Version (My Fix)
# python
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set random seed
np.random.seed(42)

# Generate synthetic dataset
n = 200

data = {
    "delivery_time": np.random.randint(15, 60, n),
    "distance_km": np.random.uniform(1, 20, n),
    "order_value": np.random.uniform(100, 1000, n),
    "driver_rating": np.random.uniform(3.5, 5.0, n),
    "customer_rating": np.random.uniform(3.0, 5.0, n),
    "cuisine_type": np.random.choice(
        ["Indian", "Chinese", "Italian", "Mexican"],
        n
    )
}

df = pd.DataFrame(data)

# Pairplot
sns.pairplot(df, hue="cuisine_type")
plt.savefig("food_delivery_pairplot.png")
plt.close()

# Pearson correlation matrix
corr = df.corr(numeric_only=True)

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    center=0,
    fmt=".2f",
    linewidths=0.5
)

plt.title("Food Delivery Pearson Correlation Heatmap")

# FIX: Save at DPI 200 with descriptive filename
plt.savefig(
    "food_delivery_pearson_correlation_heatmap.png",
    dpi=200,
    bbox_inches="tight"
)

plt.show()

# 3. Explanation (3–4 lines)
'''
The AI-generated code saved the heatmap image using the default resolution,
which did not meet the assignment requirement of exporting it at **DPI 200**. 
I corrected the `savefig()` function by adding `dpi=200` and `bbox_inches="tight"` and also gave the output file a more descriptive name.
I additionally added `center=0` and `linewidths=0.5` to make the correlation heatmap easier to read.
'''
