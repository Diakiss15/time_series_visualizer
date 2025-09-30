# This entrypoint file to be used in development. Start by reading README.md
import time_series_visualizer
from unittest import main

#Q1
df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'], index_col='date')
df

#Q2
low = df['value'].quantile(0.025)
high = df['value'].quantile(0.975)
df = df[(df['value'] >= low) & (df['value'] <= high)]

df = df[(df['value'] >= df['value'].quantile(0.025)) & (df['value'] <= df['value'].quantile(0.975))]


# Test your function by calling it here
time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()

# Run unit tests automatically
main(module='test_module', exit=False)