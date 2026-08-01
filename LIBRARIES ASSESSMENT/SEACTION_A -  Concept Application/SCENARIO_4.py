
'''
SCENARIO 4
You are optimising a Matplotlib line chart that shows daily order volume for a food
delivery app over a 90-day period. The chart renders correctly but stakeholders keep
asking 'which day had the spike?' during every review meeting. The spike is the single
highest-value day in the array.

Question :
 
Describe how you would use plt.annotate() to programmatically identify and mark
the maximum order day with an arrow pointing to the peak and a text label showing the day
number and volume. Name at least two specific parameters you would pass to plt.annotate()
and explain what each one controls in the rendered chart.

Answer :

1. Programmatically Finding the Peak:
First, identify the maximum order volume and its corresponding day index using NumPy functions:
- max_volume = orders.max()
- max_day = orders.argmax()

2. Using plt.annotate() with Parameters:
To point an arrow to the highest point with a text label,
plt.annotate(
    text=f'Peak: Day {max_day} ({max_volume} orders)',
    xy=(max_day, max_volume),
    xytext=(max_day + 5, max_volume - 50),
    arrowprops=dict(facecolor='red', shrink=0.05)
)

3. The main parameters are : 
xy : Specifies the coordinates of the target point (the actual peak data point where the arrow points).
xytext : Specifies where the text string will be placed.
arrowprops : Defines the style, color, and properties of the pointing arrow.

'''