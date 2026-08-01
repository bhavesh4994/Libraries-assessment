'''
SCENARIO 6
You are building a feature analysis report for a food delivery platform's data science
team before a regression model is trained. Your DataFrame contains eight numeric
columns: order_value, distance_km, delivery_time_mins, rating, discount_applied,
peak_hour_flag, restaurant_age_years, and driver_experience_years.

Question :
Explain how you would generate and interpret a Seaborn correlation heatmap to
identify multicollinearity risks among these features. In your answer, describe what the colour
scale in the heatmap represents, how to read a specific cell value, and what correlation
magnitude threshold you would use to flag a potential multicollinearity problem — and why that
threshold is conventionally chosen.

Answer :
1. Generating the Heatmap :
To check for multicollinearity, I would first calculate the correlation matrix using df.corr() and then plot it using Seaborn's heatmap:

import matplotlib.pyplot as plt
import seaborn as sns

# Compute correlation matrix
corr_matrix = df.corr()

# Plot the heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()

2. Interpreting the Heatmap :
Color Scale : The color bar represents correlation values from -1 to +1 :
Dark/Warm colors (close to +1): Show a strong positive correlation (when one feature increases, the other increases too).
Cool colors (close to -1) : Show a strong negative correlation.
Light colors (close to 0) : Show little to no linear relationship.
Reading a Cell Value : Each cell shows the correlation coefficient between the row feature and column feature. For example,
                       a value of 0.85 between distance_km and delivery_time_mins means there is a very strong positive relationship between distance and delivery time.

3. Multicollinearity Threshold and Why It Is Chosen :
Threshold : I would flag any pair of independent features with a correlation magnitude of \vert{}r\vert{} \ge 0.70 (or 0.80) as a multicollinearity risk.
Why this Threshold :
Prevents Model Instability: When two features have a correlation above 0.70-0.80, they carry nearly the same information. This makes linear regression coefficients unstable and unreliable.
Removes Redundant Data: Features like distance and delivery time often move together. Flagging them at 0.70-0.80 helps us decide whether to drop one feature or combine them before training the model.

'''