'''
Task 3: Monthly Order Trend Dashboard (Matplotlib) :

Build a Matplotlib figure with three subplots that together form a visual performance report for
a food delivery platform across a 12-month period.

* Generate synthetic monthly data using NumPy: 12 months of total orders (random integers
1,000–5,000), monthly revenue (orders × random average order value between Rs 200–Rs
400), and average delivery time (normally distributed, mean=28, std=4).

* Subplot 1 — Line chart: Plot total orders per month with circular markers; annotate each data
point with its value displayed just above the marker.

*Subplot 2 — Bar chart: Plot monthly revenue; colour each bar green if revenue exceeds Rs
8,00,000 and red otherwise, and draw a horizontal dashed line at the Rs 8,00,000 threshold.

* Subplot 3 — Histogram: Plot 500 simulated delivery times (use the generated mean and std)
with 15 bins; add a vertical dashed line at the sample mean labelled 'Mean'.

* Apply a figure title, individual subplot titles, axis labels on all subplots, and plt.tight_layout();
save the figure as food_delivery_dashboard.png at DPI 150.'''

#CODE ANSWER :

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

total_orders = np.random.randint(1000, 5000, 12)
aov = np.random.randint(200, 400, 12)
monthly_revenue = total_orders * aov
delivery_times = np.random.normal(28, 4, 500)

plt.figure(figsize=(15, 5))

# --- Subplot 1: Line Chart (Total Orders) ---
plt.subplot(1, 3, 1)
plt.plot(months, total_orders, color='blue', marker='o', linestyle='-', linewidth=2)
plt.title("Monthly Total Orders")
plt.xlabel("Month")
plt.ylabel("Total Orders")

# Data points ke upar values display karna
for i in range(len(months)):
    plt.annotate(str(total_orders[i]), (months[i], total_orders[i] + 50), ha='center')

# --- Subplot 2: Bar Chart (Monthly Revenue) ---
plt.subplot(1, 3, 2)
# Revenue 8 Lakh se jyada par Green, varna Red color
colors = []
for rev in monthly_revenue:
    if rev > 800000:
        colors.append('green')
    else:
        colors.append('red')

plt.bar(months, monthly_revenue, color=colors, width=0.6)
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs)")
plt.legend()

# --- Subplot 3: Histogram (Delivery Time) ---
plt.subplot(1, 3, 3)
plt.hist(delivery_times, bins=15, color='skyblue', edgecolor='black')

mean_val = np.mean(delivery_times)

plt.title("Delivery Time Distribution")
plt.xlabel("Delivery Time (min)")
plt.ylabel("Frequency")
plt.legend()

# Layout adjust aur display
plt.tight_layout()
plt.savefig('food_delivery_dashboard.png', dpi=150)
plt.show()