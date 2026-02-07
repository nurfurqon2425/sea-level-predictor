import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    # print(df.info())

    # Create scatter plot
    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']
    plt.scatter(x, y)

    # Create first line of best fit
    slope, intercept, r_value, p_value, std_err = linregress(x, y)
    x_next = pd.concat([x, pd.Series(np.arange(37) + 2014)])
    # print(x_next)
    plt.plot(x_next, slope * x_next + intercept, color='red')

    # Create second line of best fit
    x_second = df.loc[df['Year'] >= 2000, 'Year']
    y_second = df.loc[df['Year'] >= 2000, 'CSIRO Adjusted Sea Level']
    slope_second, intercept_second, r_value_second, p_value_second, std_err_second = linregress(x_second, y_second)
    x_second_next = pd.concat([x_second, pd.Series(np.arange(37) + 2014)])
    plt.plot(x_second_next, slope_second * x_second_next + intercept_second, color='green')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')

    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()

draw_plot()