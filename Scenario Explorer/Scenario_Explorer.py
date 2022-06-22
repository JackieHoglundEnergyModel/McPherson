from turtle import mode
from bokeh.models import Tabs, Select, Slider, RangeSlider
from bokeh.layouts import column
from bokeh.io import curdoc
from data_visualizations import *
from data_import import *

# Scenario types to use from data map
STs = ["Scenario Type 1", "Scenario Type 2", "Scenario Type 3"]
# Types which translates to tabs (Will be changed to the different tabs wanted with the correct visualizations)
types = ["distance", "speed", "momentum"]
# Modes to view the plots (Will be automated for each plot depending on if the data is available)
modes = ["Stand-alone", "Comparison"]

# The initial Scenarios
ST1 = "Scenario Type 1"
ST2 = "Scenario Type 2"

# The initial mode to view the plots
plot_mode = "Stand-alone"

def change_time_span(new):
    '''Changes the time span of the plot based on the time span slider'''

    # Sets the new start and end of the time span
    start = int(new[0]/step)
    end = int(new[1]/step)+1

    # cols is the number of tabs
    cols=len(types)

    # Changes the time data to the selected time span using the base data
    global timedata1
    timedata1 = get_base_data(ST1, 'time')
    timedata1 = timedata1.iloc[start:end]
    change_data(ST1, 'time', timedata1)

    # If in comparison mode repeat for 2nd Scenario type
    if plot_mode == "Comparison":
        global timedata2
        timedata2 = get_base_data(ST2, 'time')
        timedata2 = timedata2.iloc[start:end]
        change_data(ST2, 'time', timedata2)

    for s in range(cols):
        # Changes each tabs plot data to the selected time span
        change_data(ST1, types[s], pd.Series(data=get_base_data(ST1, types[s])[start:end]))
        if plot_mode == "Comparison":
            change_data(ST2, types[s], pd.Series(data=get_base_data(ST2, types[s])[start:end]))

    # Modify the data on the plots
    update_plots()

def change_mass(num, new):
    '''Changes the mass for a chosen Scenario type based on the mass slider'''

    # Set the Scenario type based on which mass slider was changed
    if num == 1:
        ST = ST1
    elif num == 2:
        ST = ST2

    # Change the mass value for the chosen senario type
    change_data(ST, "mass", pd.Series(new))
    
    # Modify the data on the plots
    update_plots()

def change_ST(num, new):
    '''Changes the Scenario type based on the data select selection options (data_select1 and data_select2))'''

    global step
    
    # Change the Scenario type based on which data select was changed
    if num == 1:
        global ST1
        global timedata1
        ST1 = new

        # Update the mass slider for the new Scenario type
        mass_slider1.update(start=1,end=15, value=get_data(ST1, "mass")[0], step=.5, title="Mass")

        # Set the timedata to the new Scenario's time data
        timedata1 = get_data(ST1, "time")
        
    elif num == 2:
        global ST2
        global timedata2
        ST2 = new

        # Update the mass slider for the new Scenario type
        mass_slider2.update(start=1,end=15, value=get_data(ST2, "mass")[0], step=.5, title="Mass")

        # Set the timedata to the new Scenario's time data
        timedata2 = get_data(ST2, "time")

    # Find the new start, end, and step based using the new Scenario type
    start = min(timedata1[0], timedata2[0])
    end = max(timedata1[len(timedata1)-1], timedata2[len(timedata2)-1])
    step = max(calculate_time_span(ST1, get_data).step, calculate_time_span(ST2, get_data).step)

    # Update the time span slider with the new start, end, and step
    time_span_slider.update(start=start, end=end, value=(start,end), step=step, title="Time Span")

    # Modify the data on the plots
    update_plots()

def change_mode(new):
    '''Changes the mode and updates the plots'''

    global plot_mode
    global plots
    global layout
    
    # Change the plot_mode
    plot_mode = new

    # Create the tabs for the new mode
    plots = plot_tabs(time_span_slider, [mass_slider1, mass_slider2], ST1, ST2, types, plot_mode)

    # Reset the layout using the new tabs
    curdoc().remove_root(layout)
    layout = column(data1_select, data2_select, mode_select, Tabs(tabs=plots[0]))
    curdoc().add_root(layout)

def update_plots():
    '''Updates the data in the plots'''

    global plots
    # cols is the number of tabs
    cols=len(types)

    # Change data of plots in each tab
    for s in range(cols):
        # If in Stand-alone mode modify the one Scenario type
        if plot_mode == "Stand-alone":
            p = plot_data(ST1, types[s])
            plots[1][s].data = {'time': p[2].index, types[s]: p[2].tolist()}
        elif plot_mode == "Comparison":
            # If in Comparison mode modify both Scenario types
            p = plot_comparison(ST1, ST2, types[s])
            plots[1][s][0].data = {'time': p[3].index, types[s]: p[3].tolist()}
            plots[1][s][1].data = {'time': p[4].index, types[s]: p[4].tolist()}

# Data selection for first Scenario type
data1_select = Select(title="Select Scenario Type", value="Scenario Type 1", options=sorted(STs))
data1_select.on_change('value', lambda attr, old, new: change_ST(1, new))

# Data selection for second Scenario type
data2_select = Select(title="Select Scenario Type", value="Scenario Type 2", options=sorted(STs))
data2_select.on_change('value', lambda attr, old, new: change_ST(2, new))

# Mode selection
mode_select = Select(title="Select Mode", value="Stand-alone", options=modes)
mode_select.on_change('value', lambda attr, old, new: change_mode(new))

# Mass slider for first Scenario type
mass_slider1 = Slider(start=1, end=15, value=get_data(ST1, "mass")[0], step=.5, title="Mass")
mass_slider1.on_change('value', lambda attr, old, new: change_mass(1, new))

# Mass slider for second Scenario type
mass_slider2 = Slider(start=1, end=15, value=get_data(ST2, "mass")[0], step=.5, title="Mass")
mass_slider2.on_change('value', lambda attr, old, new: change_mass(2, new))


# Time data for each Scenario type
timedata1 = get_data(ST1, "time")
timedata2 = get_data(ST2, "time")

# Gets start, end, and step using both time datas
start = min(timedata1[0], timedata2[0])
end = max(timedata1[len(timedata1)-1], timedata2[len(timedata2)-1])
step = max(calculate_time_span(ST1, get_data).step, calculate_time_span(ST2, get_data).step)

### Currently Causes error when Sliders overplap (ie value=(x,x) instead of value=(x,y)) or just when the timespan of a Scenario type is 0
# Timespan slider for all plots
time_span_slider = RangeSlider(start=start, end=end, value=(start,end), step=step, title="Time Span")
time_span_slider.on_change('value', lambda attr, old, new: change_time_span(new))

# Creates layout for each tab and returns tabs and source data
plots = plot_tabs(time_span_slider, [mass_slider1, mass_slider2], ST1, ST2, types, plot_mode)

# Creates the layout and adds it to the root
layout = column(data1_select, data2_select, mode_select, Tabs(tabs=plots[0]))
curdoc().add_root(layout)