'''
Task 1 : Delivery Fee Array Calculator (NumPy) :

Build a NumPy-based program that computes and analyses delivery fees for a batch of food
orders using vectorised operations — no Python loops.'''


'''* Generate a 1D NumPy array of 25 random delivery distances between 1.0 km and 15.0 km using
np.random.uniform() with a fixed seed of 42.'''

import numpy as np

np.random.seed(42)
distances = np.random.uniform(low=1.0, high=15.0, size=25)
print("Generated distances(in km):")
print(distances)

'''* Compute the delivery fee for every order using the formula: fee = Rs 20 + Rs 5 × distance —
applied as a single vectorised expression, not a loop.'''

fees = 20 + 5 * distances
print("calculated delivery fees:")
print(fees)

'''* Use boolean indexing to extract and print all orders where the delivery fee exceeds Rs 60,
showing both the distance and the fee for each qualifying order.'''

high_fee_mask = fees > 60
high_fee_distances = distances[high_fee_mask]
high_fee_values = fees[high_fee_mask]
print("order with delivery fees > 60 :")
print(high_fee_mask)
print(high_fee_distances)
print(high_fee_values)

'''* Print the minimum, maximum, mean, and standard deviation of the complete fee array using
NumPy statistical functions.'''

min_fee = np.min(fees)
max_fee = np.max(fees)
mean_fee = np.mean(fees)
std_fee = np.std(fees)

print(min_fee)
print(max_fee)
print(mean_fee)
print(std_fee)