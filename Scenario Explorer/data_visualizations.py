from bokeh.models import ColumnDataSource, Panel
from bokeh.layouts import gridplot, column
from bokeh.plotting import figure
from data_import import *

def plot_data(ST, types):
    '''Plots data and returns the plot'''
    ### TODO - Combine with plot_comparison

    if types == "mass":
        var = "mass"
        data = get_data(ST, var)
        source = ColumnDataSource({'time': get_data(ST, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

    elif types == "distance":
        var = "distance"
        data = get_data(ST, var)
        source = ColumnDataSource({'time': get_data(ST, 'time'), var: data.tolist()})

        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

    elif types == "speed":
        var = "speed"
        data = get_data(ST, var)
        source = ColumnDataSource({'time': get_data(ST, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)

        return (p, source, data)
    
    elif types == "momentum":
        var = "momentum"
        data = get_data(ST, var)
        source = ColumnDataSource({'time': get_data(ST, 'time'), var: data.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source)
        
        return (p, source, data)

def plot_comparison(ST1, ST2, types):
    '''Plots comparison data and returns the plot'''
    ### TODO - Combine with plot_comparison

    if types == "mass":
        var = "mass"
        data1 = get_data(ST1, var)
        data2 = get_data(ST2, var)
        source1 = ColumnDataSource({'time': get_data(ST1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(ST2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

    elif types == "distance":
        var = "distance"
        data1 = get_data(ST1, var)
        data2 = get_data(ST2, var)
        source1 = ColumnDataSource({'time': get_data(ST1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(ST2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

    elif types == "speed":
        var = "speed"
        data1 = get_data(ST1, var)
        data2 = get_data(ST2, var)
        source1 = ColumnDataSource({'time': get_data(ST1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(ST2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)
    
    elif types == "momentum":
        var = "momentum"
        data1 = get_data(ST1, var)
        data2 = get_data(ST2, var)
        source1 = ColumnDataSource({'time': get_data(ST1, 'time'), var: data1.tolist()})
        source2 = ColumnDataSource({'time': get_data(ST2, 'time'), var: data2.tolist()})
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(x='time', y=var, source=source1)
        p.line(x='time', y=var, source=source2)
        
        return (p, source1, source2, data1, data2)

def plot_tabs(time_span_slider, mass_sliders, ST1, ST2, types, plot_mode):
    '''Creates the layout with tabs, and creates the plot for each tab'''

    tabs=[]
    sources=[]
    # cols is the number of tabs
    cols=len(types)

    # Creates layout of each tab
    for s in range(cols):
        columnL=[]
        columnR=[]
        grid=[]
        # Check mode and add correct plots for each tab
        ### - TODO combine plot_data and plot_comparison and move check to function by passing mode as a parameter
        if plot_mode == "Stand-alone":
            p = plot_data(ST1, types[s])
            columnL.append(p[0])
            sources.append(p[1])
            if types[s] == "momentum":
                columnR.append(mass_sliders[0])
        elif plot_mode == "Comparison":
            p = plot_comparison(ST1, ST2, types[s])
            columnL.append(p[0])
            sources.append((p[1], p[2]))
            if types[s] == "momentum":
                for mass_slider in mass_sliders:
                    columnR.append(mass_slider)
        columnL.append(time_span_slider)
        
        ### columnR will create EMPTY_LAYOUT warning for tabs have no sliders added
        grid = gridplot([[column(columnL), column(columnR)]]) 
        tabs.append(Panel(child=grid, title=types[s]))
        
    # Returns the tabs and the source data for each tab
    return (tabs, sources)

