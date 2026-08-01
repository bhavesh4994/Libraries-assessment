'''
SCENARIO 1
You are building a delivery fee calculator for a food delivery platform. You have a NumPy
array of 50,000 order distances (in km) and need to compute a delivery fee for every
order simultaneously. A teammate suggests iterating over the array using a Python
for-loop and appending results to a list.

Question: 

Explain why NumPy vectorisation is a technically superior approach to the for-loop
suggestion. In your answer, describe what broadcasting allows when a single scalar fee rate
(e.g., Rs 5 per km) is applied to the entire array, and identify one scenario where a Python loop
would still be necessary despite NumPy being available.

Answer :

==>NumPy vectorisation is superior because a Python for loop overhead with 50,000 elements is slow due to dynamic type-checking and append operations.
==>NumPy performs the calculation in continuous memory at the C-level using SIMD instructions.
==>Broadcasting allows us to directly multiply the entire 50,000 distance array by a single scalar rate of Rs 5 without duplicating the scalar in memory.
==>Finally, a Python loop would still be required if our calculation has sequential dependencies—meaning order N depends on order N-1—or if we need to make external API calls for each individual order."

'