
from bokeh.models import ColumnDataSource, HoverTool, Label, Panel, Tabs, Legend
from bokeh.palettes import *
from bokeh.plotting import figure, show, save
from matplotlib.style import available
from silver.import_and_visualize_silver.silver_data_imports import *
from silver.import_and_visualize_silver.silver_visualizations import *


output_folder = './plots'



def main():
    silver_data = get_silver_data()
    
if __name__ == "__main__":
    main()