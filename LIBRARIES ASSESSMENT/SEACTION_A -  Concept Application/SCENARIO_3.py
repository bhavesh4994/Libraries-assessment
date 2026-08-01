
'''
SCENARIO 3
You are developing a monthly performance report for a food delivery startup. The report
must present three pieces of information side by side: (a) total orders placed per month
over a year, (b) the proportion of orders by cuisine type (Fast Food, Indian, Chinese,
Desserts), and (c) the distribution of delivery times across all orders.

Question :

Identify the most appropriate Matplotlib chart type for each of the three metrics and
justify each choice based on the nature of the data. Then explain how plt.subplots() would be
configured to arrange all three charts in a single figure, and state whether a shared x-axis would
or would not be appropriate for this layout — and why.

Answer :

1. Appropriate Matplotlib Charts & Justification :
(a) Total orders placed per month over a year :
==>Chart Type: Line Chart
==>Justification: A Line Chart is best suited for time-series data as it clearly displays trends and continuous changes over time (months).
(b) Proportion of orders by cuisine type (Fast Food, Indian, Chinese, Desserts):
==>Chart Type: Pie Chart (or Donut Chart / Bar Chart)
==>Justification: A Pie Chart (or Donut Chart) effectively shows parts-of-a-whole relationships and percentages across categorical variables.
(c) Distribution of delivery times across all orders:
==>Chart Type: Histogram
==>Justification: A Histogram is ideal for visualizing continuous quantitative data distribution, frequency, spread, and identifying skewness or outliers in delivery times.

2. Configuration of plt.subplots() :
==>To arrange all three charts side-by-side in a single row, configure plt.subplots() with 1 row and 3 columns:
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
==>Here, 1 represents the number of rows, 3 represents the number of columns, and figsize expands the layout horizontally so the charts do not overlap.

3. Appropriateness of shared x-axis(sharedx) :
==>we will not use sharex=True because each chart's X-axis represents entirely different data units—months, cuisine types, and delivery minutes.
   Sharing an X-axis across these different data types would distort the plots and make them unreadable."

'''