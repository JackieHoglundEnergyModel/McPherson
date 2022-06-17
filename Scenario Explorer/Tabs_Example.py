from bokeh.models import ColumnDataSource, HoverTool, LabelSet, Label, Panel, Tabs, Legend
from bokeh.layouts import gridplot
from bokeh.io import output_file, show, save
from data_visualizations import *

models = ["Model 1", "Model 2", "Model 3"]
type = ["distance", "speed", "momentum"]

def compare_plots():
    '''given a list of scenarios, creates a plot with tabs for each time slice and scenario so to show comparison of the UC results'''
    grid=[]
    tabs=[]
    cols=len(models)
    rows=len(type)
    
    for s in range(cols):    
        for w in range(rows):
            # plot_data gets figure for each model and type
            p = plot_data(models[s], type[w])
            grid.append(p)
        # exposes the first legend, this works to show only one legend per tab in all scenarios and weeks except for the first in the
        # list of scenarios and time_slices as these contain all graphs with legends that are being spread to the other tabs this is 
        # a compromise as legends cant be created and removed dynamically, the graphs are not being created dynamically, theyre are 
        # just being referenced multiple times
        grid[0].legend.visible=True
        grid = gridplot(grid, ncols=2)    
        tabs.append(Panel(child=grid, title=models[s]))
        grid=[]

    ### This is for reversing the cols and rows
    # for w in range(rows):    
    #     for s in range(cols):
    #         p = plot_data(models[s], type[w])
    #         grid.append(p)
    #     grid[0].legend.visible=True
    #     grid = gridplot(grid, ncols=2)    
    #     tabs.append(Panel(child=grid, title=type[w]))
    #     grid=[]

    show(Tabs(tabs=tabs))

    return

compare_plots()