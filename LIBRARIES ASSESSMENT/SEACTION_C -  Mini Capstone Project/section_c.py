'''
Section C  —  Mini Capstone Project :

Mini Project:  Food Delivery Analytics Console — Full EDA Report

Objective:
Build a menu-driven Python console program that performs a complete exploratory data
analysis on a synthetic food delivery dataset, integrating NumPy array operations, Pandas data
wrangling, Matplotlib charting, and Seaborn statistical visualisation into a single cohesive script.

Your project must:

* The program must present a numbered menu with at least 4 analysis options: (1) Summary
  Statistics, (2) Distribution Analysis, (3) Correlation Heatmap, (4) Restaurant Performance
  Report — and loop until the user chooses to exit.

* Each menu option must be implemented as a separate function; each function must use at
  least one technique from a different module (NumPy statistical functions, Pandas groupby,
  Matplotlib subplot, or Seaborn plot) — no function may duplicate another's primary technique.

* The underlying dataset must have at least 200 rows, generated with NumPy at program
  startup; the program must check for and fill any null values in numeric columns before any
  analysis option is invoked.

* All charts produced by the menu options must be saved as PNG files with descriptive
  filenames and DPI >= 150 — charts must not be displayed interactively during menu operation.

* After the user exits the menu, the program must print a plain-text summary report to the
  console listing: the top 3 restaurants by mean rating, the numeric column pair with the highest
  absolute Pearson correlation, and the overall mean and standard deviation of delivery time
  across the full dataset.

'''

# CODE ANSWER :

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. create a dataset and clean data

np.random.seed(42)

restaurants = ['Pizza Palace', 'Burger Hub', 'Tandoori Nights', 'Sushi Express']

df = pd.DataFrame({
    'restaurant': np.random.choice(restaurants, 200),
    'order_value': np.random.randint(150, 800, 200).astype(float),
    'delivery_time': np.random.randint(20, 60, 200).astype(float),
    'rating': np.random.uniform(2.0, 5.0, 200).round(1),
    'distance_km': np.random.uniform(1.0, 10.0, 200).round(1)
})

df.loc[::15, 'order_value'] = np.nan # for generate null values
df.loc[::20, 'delivery_time'] = np.nan # for generate null values


df['order_value'] = df['order_value'].fillna(df['order_value'].mean()) # fill missing null values
df['delivery_time'] = df['delivery_time'].fillna(df['delivery_time'].mean()) # fill mising null values

# Option 1: NumPy Stats
def show_summary_stats():
    print("\n--- SUMMARY STATISTICS ---")
    val_array = df['order_value'].to_numpy()
    print("Order Value Mean:", np.mean(val_array).round(2))
    print("Order Value Std Dev:", np.std(val_array).round(2))
    print("Delivery Time Mean:", np.mean(df['delivery_time'].to_numpy()).round(2))

# Option 2: Matplotlib Chart
def show_distribution():
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    
    axes[0].hist(df['order_value'], bins=10, color='skyblue', edgecolor='black')
    axes[0].set_title('Order Value Distribution')
    
    axes[1].hist(df['delivery_time'], bins=10, color='salmon', edgecolor='black')
    axes[1].set_title('Delivery Time Distribution')
    
    plt.tight_layout()
    plt.savefig('distribution_chart.png', dpi=150)
    plt.close()
    print("\n[Saved] distribution_chart.png file saved.")

# Option 3: Seaborn Heatmap
def show_heatmap():
    plt.figure(figsize=(6, 4))
    numeric_df = df[['order_value', 'delivery_time', 'rating', 'distance_km']]
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
    plt.title('Correlation Heatmap')
    plt.savefig('correlation_heatmap.png', dpi=150)
    plt.close()
    print("\n[Saved] correlation_heatmap.png file saved.")

# Option 4: Pandas GroupBy
def show_restaurant_report():
    print("\n--- RESTAURANT PERFORMANCE ---")
    report = df.groupby('restaurant').agg(
        total_orders=('order_value', 'count'),
        avg_rating=('rating', 'mean'),
        avg_value=('order_value', 'mean')
    )
    print(report.round(2))

# Option 5: Final Summary Report (Exit होने पर)
def print_final_report():
    print("\n" + "="*40)
    print("       FINAL SUMMARY REPORT")
    print("="*40)
    
    # 1. Top 3 Restaurants by Rating
    top3 = df.groupby('restaurant')['rating'].mean().nlargest(3)
    print("\n1. Top 3 Restaurants (by Rating):")
    print(top3.round(2))
    
    # 2. Highest Absolute Correlation Pair
    numeric_df = df[['order_value', 'delivery_time', 'rating', 'distance_km']]
    corr_matrix = numeric_df.corr().abs()
    np.fill_diagonal(corr_matrix.values, 0)
    max_pair = corr_matrix.unstack().idxmax()
    print(f"\n2. Highest Correlation Pair: {max_pair[0]} & {max_pair[1]}")
    
    # 3. Overall Mean and Std Dev of Delivery Time
    dt_mean = df['delivery_time'].mean()
    dt_std = df['delivery_time'].std()
    print(f"\n3. Delivery Time - Mean: {dt_mean:.2f} mins, Std Dev: {dt_std:.2f} mins")
    print("="*40)

# 3. Main Console Loop (Menu)

def main():
    while True:
        print("\n--- FOOD DELIVERY ANALYTICS MENU ---")
        print("1. Summary Statistics")
        print("2. Distribution Analysis")
        print("3. Correlation Heatmap")
        print("4. Restaurant Performance Report")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        
        if choice == '1':
            show_summary_stats()
        elif choice == '2':
            show_distribution()
        elif choice == '3':
            show_heatmap()
        elif choice == '4':
            show_restaurant_report()
        elif choice == '5':
            print_final_report()
            print("\nExiting Program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")

# Main Program Run
if __name__ == '__main__':
    main()