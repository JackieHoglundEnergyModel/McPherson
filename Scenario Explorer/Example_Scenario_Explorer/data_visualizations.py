from bokeh.models import ColumnDataSource, Panel
from bokeh.layouts import gridplot, column
from bokeh.plotting import figure
from data_import import *

def plot_data(model, types):
    
    if types == "mass":
        var = "mass"
        data = get_data(model, var)
        source = ColumnDataSource({'time': get_data(model, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

    elif types == "distance":
        var = "distance"
        data = get_data(model, var)
        source = ColumnDataSource({'time': get_data(model, 'time'), var: data.tolist()})

        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

    elif types == "speed":
        var = "speed"
        data = get_data(model, var)
        source = ColumnDataSource({'time': get_data(model, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)

        return (p, source, data)
    
    elif types == "momentum":
        var = "momentum"
        data = get_data(model, var)
        source = ColumnDataSource({'time': get_data(model, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

def plot_comparison(model1, model2, types):
    
    if types == "mass":
        var = "mass"
        data1 = get_data(model1, var)
        data2 = get_data(model2, var)
        source1 = ColumnDataSource({'time': get_data(model1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(model2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

    elif types == "distance":
        var = "distance"
        data1 = get_data(model1, var)
        data2 = get_data(model2, var)
        source1 = ColumnDataSource({'time': get_data(model1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(model2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

    elif types == "speed":
        var = "speed"
        data1 = get_data(model1, var)
        data2 = get_data(model2, var)
        source1 = ColumnDataSource({'time': get_data(model1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(model2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)
    
    elif types == "momentum":
        var = "momentum"
        data1 = get_data(model1, var)
        data2 = get_data(model2, var)
        source1 = ColumnDataSource({'time': get_data(model1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(model2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

def plot_tabs(time_span_slider, mass_slider, model1, model2, types, plot_mode):
    tabs=[]
    sources=[]
    cols=len(types)

    for s in range(cols):
        columnL=[]
        columnR=[]
        grid=[]
        if plot_mode == "Single":
            p = plot_data(model1, types[s])
            columnL.append(p[0])
            sources.append(p[1])
        elif plot_mode == "Comparison":
            p = plot_comparison(model1, model2, types[s])
            columnL.append(p[0])
            sources.append((p[1], p[2]))
        columnL.append(time_span_slider)
        if types[s] == "momentum":
            columnR.append(mass_slider)
        # columnR will create EMPTY_LAYOUT warning for tabs have no sliders added
        grid = gridplot([[column(columnL), column(columnR)]]) 
        tabs.append(Panel(child=grid, title=types[s]))
        
    return (tabs, sources)

