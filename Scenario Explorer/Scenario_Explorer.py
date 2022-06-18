from datetime import timedelta
from bokeh.models import Tabs, Select, Slider, RangeSlider
from bokeh.layouts import column
from bokeh.io import curdoc
from data_visualizations import *
from data_import import *

models = ["Model 1", "Model 2", "Model 3"]
types = ["distance", "speed", "momentum"]

model = "Model 1"

def change_time_span(new):
    
    start = int(new[0]/step)
    end = int(new[1]/step)+1

    global plots
    cols=len(types)

    global timedata
    timedata = get_base_data(model, 'time')
    timedata = timedata.iloc[start:end]
    change_data(model, 'time', timedata)

    for s in range(cols):
        change_data(model, types[s], pd.Series(data=get_base_data(model, types[s])[start:end]))
        p = plot_data(model, types[s])
        plots[1][s].data = {'time': p[2].index, types[s]: p[2].tolist()}
        
    return compare_plots()

def change_time(new):
    global plots
    cols=len(types)

    for s in range(cols):
        print("Change Time")
        print(plots[1][s])
    
    return compare_plots()

def change_mass(new):
    change_data(model, "mass", pd.Series(new))
    
    return compare_plots()
    
def change_model(new):
    global model
    global step
    model = new

    mass_slider.update(start=1,end=15, value=get_data(model, "mass")[0], step=.5, title="Mass")

    timedata = get_data(model, "time")
    start = timedata[0]
    end = timedata[len(timedata)-1]
    step = calculate_time_span(model, get_data).step

    time_span_slider.update(start=start, end=end, value=(start,end), step=step, title="Time Span")
    time_slider.update(start=start, end=end, value=end, step=1, title="Time")

    return compare_plots()

def compare_plots():
    global plots
    cols=len(types)

    for s in range(cols):
        p = plot_data(model, types[s])
        plots[1][s].data = {'time': p[2].index, types[s]: p[2].tolist()}
        
    return

data_select = Select(title="Select Model", options=sorted(models))
data_select.on_change('value', lambda attr, old, new: change_model(new))

mass_slider = Slider(start=1, end=15, value=get_data(model, "mass")[0], step=.5, title="Mass")
mass_slider.on_change('value', lambda attr, old, new: change_mass(new))

timedata = get_data(model, "time")
start = timedata[0]
end = timedata[len(timedata)-1]
step = calculate_time_span(model, get_data).step

# Currently Causes error when Sliders overplap (ie value=(x,x) instead of value=(x,y))
time_span_slider = RangeSlider(start=start, end=end, value=(start,end), step=step, title="Time Span")
time_span_slider.on_change('value', lambda attr, old, new: change_time_span(new))

time_slider = Slider(start=start, end=end, value=end, step=1, title="Time")
time_slider.on_change('value', lambda attr, old, new: change_time(new))

plots = plot_tabs(time_span_slider, time_slider, mass_slider, model, types)

layout = column(data_select, Tabs(tabs=plots[0]))
curdoc().add_root(layout)