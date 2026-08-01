'''
SCENARIO 5
You are designing a visual analysis of customer ratings for a food delivery app. Your
dataset has 10,000 rows. Each row belongs to one of three restaurant categories (Fast
Food, Fine Dining, Casual) and has a customer rating on a discrete 1-5 scale. Your
manager wants to understand how ratings are distributed within each category and
whether any category produces more extreme outliers.

Question :

Compare sns.boxplot() and sns.violinplot() for this specific task. Which would you
recommend and why? Provide at least two data-specific reasons that reference properties of
this dataset (10,000 rows, 3 categories, discrete 1-5 scale), and explain one situation where the
other chart type would be preferable.

Answer :

==> I recommend using sns.boxplot() for this task.
* Reasons :
* Ratings are Discrete Numbers (1 to 5) :
A Violin plot uses smooth curves, which works best for continuous numbers.For a simple 1 to 5 scale,
a violin plot can stretch the curve and mistakenly show values below 1 or above 5. A Boxplot is better because it cleanly shows medians and quartiles for discrete data.

* Easier to Spot Outliers :
Our manager wants to find extreme outliers. A Boxplot clearly shows outliers as individual dots outside the main box using the IQR method.
In a violin plot, single extreme outliers get hidden inside the thin ends of the curve.

==> When is sns.violinplot() better ?
A Violin plot would be better if our ratings were continuous numbers (like 4.2 or 3.8) and we wanted to see if the data has multiple peaks (for example,
if ratings are polarized with mostly 1-star and 5-star reviews). Boxplots hide these peaks, while violin plots show the full shape of the distribution across 10,000 rows

'''