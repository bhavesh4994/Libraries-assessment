'''
SCENARIO 2
You are working on a reporting pipeline for a food delivery platform. You have a Pandas
DataFrame with columns: order_id, restaurant_name, city, order_value,
delivery_time_mins, and rating. A colleague proposes filtering the DataFrame in a
for-loop once per restaurant and computing averages manually inside the loop.

Question :

Explain why groupby() combined with agg() is the correct approach instead of the
for-loop strategy. Describe the specific method chain you would write to compute average order
value, average delivery time, and average rating per restaurant in a single operation, and
explain what the resulting DataFrame's index represents after the operation.

Answer :

==>Performance & Speed: Using a Python for-loop to filter a DataFrame repeatedly creates significant memory overhead and slow execution times.
   Pandas' groupby() uses the optimized "split-apply-combine" paradigm implemented in C/Cython, performing vectorised aggregations across groups much faster.
==>Code Readability & Maintainability: Instead of writing complex, multi-line loop logic to manually filter 
   data and maintain lists, groupby() combined with agg() achieves the entire operation in a single line of code.
==>The method chain to calculate the average order value, average delivery time, and average rating per restaurant simultaneously is:
    df.groupby('restaurant_name')[['order_value', 'delivery_time_mins', 'rating']].agg('mean')
==>After the groupby operation, the index of the resulting DataFrame represents the unique values of the 'restaurant_name' column. 
==>The original numerical index is replaced, and each row index label now corresponds to a specific restaurant.

'''