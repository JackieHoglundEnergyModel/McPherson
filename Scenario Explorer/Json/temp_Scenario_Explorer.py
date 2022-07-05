import json
from bokeh.models import Tabs, Select, Slider, RangeSlider
from bokeh.layouts import column
from bokeh.io import curdoc
from data_visualizations import *
from data_import import *

# Scenario types to use from data map
f = open('data_map.json')
data_map = json.load(f)
STs = list(data_map.keys())
f.close()
# Types which translates to tabs (Will be changed to the different tabs wanted with the correct visualizations)
types = ["distance", "speed", "momentum"]
modes = [3, 3, 3]
data_view = "Native"

# The initial Scenarios
ST1 = STs[0]
ST2 = STs[1]

def change_time_span(new):
    '''Changes the time span of the plot based on the time span slider'''
    for s in range(len(time_span_sliders)):
        if new == time_span_sliders[s].value:
            if modes[s] == 1:
                step = calculate_time_span(ST1, types[s], 1, get_data).step
                # Sets the new start and end of the time span
                start = int(time_span_sliders[s].value[0]/step)
                end = int(time_span_sliders[s].value[1]/step)+1

                timedata1 = get_base_data(ST1, types[s], 1, 'time')
                timedata1 = timedata1.iloc[start:end]
                change_data(ST1, types[s], 1, 'time', timedata1)
                change_data(ST1, types[s], 1, types[s], pd.Series(data=get_base_data(ST1, types[s], 1, types[s])[start:end]))
            elif modes[s] == 2:
                step = calculate_time_span(ST2, types[s], 2, get_data).step
                # Sets the new start and end of the time span
                start = int(time_span_sliders[s].value[0]/step)
                end = int(time_span_sliders[s].value[1]/step)+1
                
                timedata2 = get_base_data(ST2, types[s], 2, 'time')
                timedata2 = timedata2.iloc[start:end]
                change_data(ST2, types[s], 2, 'time', timedata2)
                change_data(ST2, types[s], 2, types[s], pd.Series(data=get_base_data(ST2, types[s], 2, types[s])[start:end]))
            elif modes[s] == 3:
                step1 = calculate_time_span(ST1, types[s], 1, get_data).step
                step2 = calculate_time_span(ST2, types[s], 2, get_data).step
                # Sets the new start and end of the time span
                start1 = int(time_span_sliders[s].value[0]/step1)
                end1 = int(time_span_sliders[s].value[1]/step1)+1
                start2 = int(time_span_sliders[s].value[0]/step2)
                end2 = int(time_span_sliders[s].value[1]/step2)+1

                timedata1 = get_base_data(ST1, types[s], 1, 'time')
                timedata1 = timedata1.iloc[start1:end1]
                change_data(ST1, types[s], 1, 'time', timedata1)
                timedata2 = get_base_data(ST2, types[s], 2, 'time')
                timedata2 = timedata2.iloc[start2:end2]
                change_data(ST2, types[s], 2, 'time', timedata2)
                change_data(ST1, types[s], 1, types[s], pd.Series(data=get_base_data(ST1, types[s], 1, types[s])[start1:end1]))
                change_data(ST2, types[s], 2, types[s], pd.Series(data=get_base_data(ST2, types[s], 2, types[s])[start2:end2]))

            # Modify the data on the plot specified
            update_plot(types[s])

def change_mass(num, new):
    '''Changes the mass for a chosen Scenario type based on the mass slider'''
    
    # Set the Scenario type based on which mass slider was changed
    if num == 0:
        ST = ST1
    elif num == 1:
        ST = ST2

    # Change the mass value for the chosen senario type
    change_data(ST, "momentum", num+1, "mass", pd.Series(new))
    
    # Modify the data on the plot specified
    update_plot("momentum")

def change_data_view(new):

    global data_view
    data_view = new

    for var in types:
        update_plot(var)

def change_ST(num, new):
    '''Changes the Scenario type based on the data select selection options (data_select1 and data_select2))'''

    global plots
    global layout
    global ST1
    global ST2

    # Change the Scenario type based on which data select was changed
    if num == 0:
        ST1 = new

    elif num == 1:
        ST2 = new

    # Reset the data
    reset_data(ST1)
    reset_data(ST2)

    # Timespan sliders for all plots
    global time_span_sliders
    time_span_sliders = []
    for i in range(len(types)):
        time_span_sliders.append(RangeSlider(start=0, end=1, value=(0,1), step=1, title="Time Span"))
        
    # Create the tabs with the new Scenario type
    plots = plot_tabs(time_span_sliders, mass_sliders, aggregate_select, ST1, ST2, types, data_view)

    for i in range(len(types)):
        time_span_sliders[i].on_change('value', lambda attr, old, new: change_time_span(new))

    # Update the mass sliders
    val1 = get_data(ST1, "momentum", 1, "mass")[0]
    val2 = get_data(ST2, "momentum", 2, "mass")[0]
    mass_sliders[0].update(start=1,end=15, value=val1, step=.5, title="Mass")
    mass_sliders[1].update(start=1,end=15, value=val2, step=.5, title="Mass")

    # Reset the layout using the new tabs
    curdoc().remove_root(layout)
    layout = column(data1_select, data2_select, Tabs(tabs=plots[0]))
    curdoc().add_root(layout)

def update_plot(var):
    '''Updates the data in the plot specified'''

    global plots
    s = types.index(var)

    # Change data of plots in each tab
    p = plot_data(ST1, ST2, var, data_view)
    modes[s] = p[0]
    if p[0] == 1 or p[0] == 2:
        plots[1][s].data = {'time': p[4].tolist(), types[s]: p[3].tolist()}
    elif p[0] == 3:
        plots[1][s][0].data = {'time': p[4][0].tolist(), types[s]: p[3][0].tolist()}
        plots[1][s][1].data = {'time': p[4][1].tolist(), types[s]: p[3][1].tolist()}

# Data selection for first Scenario type
data1_select = Select(title="Select Scenario Type", value="Scenario Type 1", options=sorted(STs))
data1_select.on_change('value', lambda attr, old, new: change_ST(0, new))

# Data selection for second Scenario type
data2_select = Select(title="Select Scenario Type", value="Scenario Type 2", options=sorted(STs))
data2_select.on_change('value', lambda attr, old, new: change_ST(1, new))

# Mass sliders
mass_sliders = [Slider(start=1, end=15, value=get_data(ST1, "momentum", 1, "mass")[0], step=.5, title="Mass"), Slider(start=1, end=15, value=get_data(ST2, "momentum", 2, "mass")[0], step=.5, title="Mass")]
mass_sliders[0].on_change('value', lambda attr, old, new: change_mass(0, new))
mass_sliders[1].on_change('value', lambda attr, old, new: change_mass(1, new))

# Select whether to view the data in native or aligned
aggregate_select = Select(title="Data View", value=data_view, options=["Native", "Aligned"])
aggregate_select.on_change('value', lambda attr, old, new: change_data_view(new))

### Currently Causes error when Sliders overplap (ie value=(x,x) instead of value=(x,y)) or just when the timespan of a Scenario type is 0
# Timespan sliders for all plots
time_span_sliders = []
for i in range(len(types)):
    time_span_sliders.append(RangeSlider(start=0, end=1, value=(0,1), step=1, title="Time Span"))
    
# Creates layout for each tab and returns tabs and source data
plots = plot_tabs(time_span_sliders, mass_sliders, aggregate_select, ST1, ST2, types, data_view)

for i in range(len(types)):
    time_span_sliders[i].on_change('value', lambda attr, old, new: change_time_span(new))

# Creates the layout and adds it to the root
layout = column(data1_select, data2_select, Tabs(tabs=plots[0]))
curdoc().add_root(layout)