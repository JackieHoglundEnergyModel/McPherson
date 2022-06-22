from datetime import timedelta
from turtle import mode
from bokeh.models import Tabs, Select, Slider, RangeSlider
from bokeh.layouts import column
from bokeh.io import curdoc
from data_visualizations import *
from data_import import *

models = ["Model 1", "Model 2", "Model 3"]
types = ["distance", "speed", "momentum"]
modes = ["Single", "Comparison"]

model1 = "Model 1"
model2 = "Model 2"

plot_mode = "Single"

def change_time_span(new):
    
    start = int(new[0]/step)
    end = int(new[1]/step)+1

    global plots
    cols=len(types)

    global timedata
    timedata = get_base_data(model1, 'time')
    timedata = timedata.iloc[start:end]
    change_data(model1, 'time', timedata)
    if plot_mode == "Comparison":
        change_data(model2, 'time', timedata)

    for s in range(cols):
        change_data(model1, types[s], pd.Series(data=get_base_data(model1, types[s])[start:end]))
        if plot_mode == "Single":
            p = plot_data(model1, types[s])
            plots[1][s].data = {'time': p[2].index, types[s]: p[2].tolist()}
        elif plot_mode == "Comparison":
            change_data(model1, types[s], pd.Series(data=get_base_data(model1, types[s])[start:end]))
            p = plot_comparison(model1, model2, types[s])
            plots[1][s][0].data = {'time': p[3].index, types[s]: p[3].tolist()}
            plots[1][s][1].data = {'time': p[4].index, types[s]: p[4].tolist()}

        
    return compare_plots()

def change_mass(new):
    change_data(model1, "mass", pd.Series(new))
    
    return compare_plots()
    
def change_model1(new):
    global model1
    global step
    model1 = new

    mass_slider.update(start=1,end=15, value=get_data(model1, "mass")[0], step=.5, title="Mass")

    timedata = get_data(model1, "time")
    start = timedata[0]
    end = timedata[len(timedata)-1]
    step = calculate_time_span(model1, get_data).step

    time_span_slider.update(start=start, end=end, value=(start,end), step=step, title="Time Span")

    return compare_plots()

def change_model2(new):
    global model2
    global step
    model2 = new

    mass_slider.update(start=1,end=15, value=get_data(model2, "mass")[0], step=.5, title="Mass")

    timedata = get_data(model2, "time")
    start = timedata[0]
    end = timedata[len(timedata)-1]
    step = calculate_time_span(model2, get_data).step

    time_span_slider.update(start=start, end=end, value=(start,end), step=step, title="Time Span")

    return compare_plots()

def change_mode(new):
    global plot_mode
    global plots
    global layout
    
    plot_mode = new
    plots = plot_tabs(time_span_slider, mass_slider, model1, model2, types, plot_mode)

    curdoc().remove_root(layout)
    layout = column(data1_select, data2_select, mode_select, Tabs(tabs=plots[0]))
    curdoc().add_root(layout)
    
    return compare_plots()

def compare_plots():
    global plots
    cols=len(types)

    for s in range(cols):
        if plot_mode == "Single":
            p = plot_data(model1, types[s])
            plots[1][s].data = {'time': p[2].index, types[s]: p[2].tolist()}
        elif plot_mode == "Comparison":
            p = plot_comparison(model1, model2, types[s])
            plots[1][s][0].data = {'time': p[3].index, types[s]: p[3].tolist()}
            plots[1][s][1].data = {'time': p[4].index, types[s]: p[4].tolist()}
          
    return

data1_select = Select(title="Select Model", value="Model 1", options=sorted(models))
data1_select.on_change('value', lambda attr, old, new: change_model1(new))

data2_select = Select(title="Select Model", value="Model 2", options=sorted(models))
data2_select.on_change('value', lambda attr, old, new: change_model2(new))

mode_select = Select(title="Select Mode", value="Single", options=modes)
mode_select.on_change('value', lambda attr, old, new: change_mode(new))

mass_slider = Slider(start=1, end=15, value=get_data(model1, "mass")[0], step=.5, title="Mass")
mass_slider.on_change('value', lambda attr, old, new: change_mass(new))

timedata = get_data(model1, "time")
start = timedata[0]
end = timedata[len(timedata)-1]
step = calculate_time_span(model1, get_data).step

# Currently Causes error when Sliders overplap (ie value=(x,x) instead of value=(x,y))
time_span_slider = RangeSlider(start=start, end=end, value=(start,end), step=step, title="Time Span")
time_span_slider.on_change('value', lambda attr, old, new: change_time_span(new))

plots = plot_tabs(time_span_slider, mass_slider, model1, model2, types, plot_mode)

layout = column(data1_select, data2_select, mode_select, Tabs(tabs=plots[0]))
curdoc().add_root(layout)