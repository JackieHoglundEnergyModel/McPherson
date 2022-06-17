from bokeh.layouts import column, row, grid
from bokeh.models import ColumnDataSource, Select, Slider
from bokeh.plotting import Figure, output_file, show, curdoc
from silver_data_imports import *
from visualizations import *
from data_visualizations import *

# output_file("js_on_change.html")

# Scenario_list = get_silver_data()
# plot1 = show_aggregate_OPF(0, 0, Scenario_list)
# plot2 = show_aggregate_OPF(0, 0, Scenario_list)
scenario1 = "Model 1"
scenario2 = "Model 1"
plot_type1 = "Line"
plot_type2 = "Line"

plot1 = plot_data(scenario1, plot_type1)
plot2 = plot_data(scenario2, plot_type2)

def update_plot1(new):
    global plot_type1
    global scenario1
    
    plot_type1 = new
    
    datacallback1(scenario1)

def update_plot2(new):
    global plot_type2
    global scenario2
    
    plot_type2 = new
    
    datacallback2(scenario2)
    
def datacallback1(new):
    global plot1
    global plot_type1
    global scenario1
    global layout
    
    scenario1 = new
    
    # plot1 = show_aggregate_OPF(data_dict[scenario1], plot_type_dict[plot_type1], Scenario_list)
    plot1 = plot_data(scenario1, plot_type1)

    curdoc().remove_root(layout)
    layout = grid([
        [layout.children[0][0], layout.children[1][0]],
        [layout.children[2][0], layout.children[3][0]],
        [plot1, layout.children[5][0]],
    ])
    curdoc().add_root(layout)

def datacallback2(new):
    global plot2
    global plot_type2
    global scenario2
    global layout
    
    scenario2 = new
    
    # plot2 = show_aggregate_OPF(data_dict[scenario2], plot_type_dict[plot_type2], Scenario_list)
    # plot2.add_layout(plot2.legend[0], 'right')
    # plot2.legend.visible=True
    plot2 = plot_data(scenario2, plot_type2)
    
    curdoc().remove_root(layout)
    layout = grid([
        [layout.children[0][0], layout.children[1][0]],
        [layout.children[2][0], layout.children[3][0]],
        [layout.children[4][0], plot2],
    ])
    curdoc().add_root(layout)

data_dict = {
    "Model 1": 0,
    "Model 2": 1,
    "Model 3": 2,
}

plot_type_dict = {
    "Line": 0,
    "Stacked Area": 1,
}

data_select1 = Select(title="Select Model", options=sorted(data_dict.keys()))
data_select2 = Select(title="Select Model", options=sorted(data_dict.keys()))
plot_select1 = Select(title="Select Plot", options=sorted(plot_type_dict.keys()))
plot_select2 = Select(title="Select Plot", options=sorted(plot_type_dict.keys()))

data_select1.on_change('value', lambda attr, old, new: datacallback1(new))
data_select2.on_change('value', lambda attr, old, new: datacallback2(new))
plot_select1.on_change('value', lambda attr, old, new: update_plot1(new))
plot_select2.on_change('value', lambda attr, old, new: update_plot2(new))

# layout = row(column(data_select1, plot_select1, plot1), column(data_select2, plot_select2, plot2))
layout = grid([
    [data_select1, data_select2],
    [plot_select1, plot_select2],
    [plot1, plot2],
])

curdoc().add_root(layout)
# curdoc().add_root(plot1)
# curdoc().add_root(plot2)