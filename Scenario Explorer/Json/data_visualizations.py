from bokeh.models import ColumnDataSource, Panel
from bokeh.layouts import gridplot, column
from bokeh.plotting import figure
from data_import import *

def plot_data(ST1, ST2, var):
    '''Plots comparison data and returns the plot'''

    mode = 0

    if var == "distance":
        data1 = get_data(ST1, var, 1, var)
        data2 = get_data(ST2, var, 2, var)
        time1 = get_data(ST1, var, 1, 'time')
        time2 = get_data(ST2, var, 2, 'time')

        p = figure(title=var, x_axis_label='time', y_axis_label=var)

        if not isinstance(data1, list):
            source1 = ColumnDataSource({'time': time1.tolist(), var: data1.tolist()})
            p.line(x='time', y=var, source=source1, name=ST1)
            mode = 1
        if not isinstance(data2, list):
            source2 = ColumnDataSource({'time': time2.tolist(), var: data2.tolist()})
            p.line(x='time', y=var, source=source2, name=ST2)
            if mode == 0:
                mode = 2
            elif mode == 1:
                mode = 3
        
        if mode == 0:
            return (0, p)
        elif mode == 1:
            return (mode, p, source1, data1, time1)
        elif mode == 2:
            return (mode, p, source2, data2, time2)
        elif mode == 3:
            return (mode, p, [source1, source2], [data1, data2], [time1, time2])

    elif var == "speed":
        data1 = get_data(ST1, var, 1, var)
        data2 = get_data(ST2, var, 2, var)
        time1 = get_data(ST1, var, 1, 'time')
        time2 = get_data(ST2, var, 2, 'time')

        p = figure(title=var, x_axis_label='time', y_axis_label=var)

        if not isinstance(data1, list):
            source1 = ColumnDataSource({'time': time1.tolist(), var: data1.tolist()})
            p.line(x='time', y=var, source=source1, name=ST1)
            mode = 1
        if not isinstance(data2, list):
            source2 = ColumnDataSource({'time': time2.tolist(), var: data2.tolist()})
            p.line(x='time', y=var, source=source2, name=ST2)
            if mode == 0:
                mode = 2
            elif mode == 1:
                mode = 3
        
        if mode == 0:
            return (0, p)
        elif mode == 1:
            return (mode, p, source1, data1, time1)
        elif mode == 2:
            return (mode, p, source2, data2, time2)
        elif mode == 3:
            return (mode, p, [source1, source2], [data1, data2], [time1, time2])
    
    elif var == "momentum":
        data1 = get_data(ST1, var, 1, var)
        data2 = get_data(ST2, var, 2, var)
        time1 = get_data(ST1, var, 1, 'time')
        time2 = get_data(ST2, var, 2, 'time')

        p = figure(title=var, x_axis_label='time', y_axis_label=var)

        if not isinstance(data1, list):
            source1 = ColumnDataSource({'time': time1.tolist(), var: data1.tolist()})
            p.line(x='time', y=var, source=source1, name=ST1)
            mode = 1
        if not isinstance(data2, list):
            source2 = ColumnDataSource({'time': time2.tolist(), var: data2.tolist()})
            p.line(x='time', y=var, source=source2, name=ST2)
            if mode == 0:
                mode = 2
            elif mode == 1:
                mode = 3
        
        if mode == 0:
            return (0, p)
        elif mode == 1:
            return (mode, p, source1, data1, time1)
        elif mode == 2:
            return (mode, p, source2, data2, time2)
        elif mode == 3:
            return (mode, p, [source1, source2], [data1, data2], [time1, time2])

def plot_tabs(time_span_sliders, mass_sliders, ST1, ST2, types):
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
        p = plot_data(ST1, ST2, types[s])
        columnL.append(p[1])

        if p[0] == 1 or p[0] == 2:
            sources.append(p[2])

            if p[0] == 1:
                ST = ST1
            elif p[0] == 2:
                ST = ST2

            start = p[4].iloc[0]
            end = p[4].iloc[-1]
            step = calculate_time_span(ST, types[s], p[0], get_data).step
        elif p[0] == 3:
            sources.append((p[2][0], p[2][1]))
            # Gets start, end, and step using both time datas
            start = min(p[4][0].iloc[0], p[4][1].iloc[0])
            end = max(p[4][0].iloc[-1], p[4][1].iloc[-1])
            step = max(calculate_time_span(ST1, types[s], 1, get_data).step, calculate_time_span(ST2, types[s], 2, get_data).step)

        if types[s] == "momentum":
            if p[0] == 1:
                columnR.append(mass_sliders[0])
            elif p[0] == 2:
                columnR.append(mass_sliders[1])
            elif p[0] == 3:
                columnR.append(mass_sliders[0])
                columnR.append(mass_sliders[1])

        if p[0] != 0:
            time_span_sliders[s].start = start
            time_span_sliders[s].end = end
            time_span_sliders[s].step = step
            time_span_sliders[s].value = (start,end)
            columnL.append(time_span_sliders[s])
        
        ### columnR will create EMPTY_LAYOUT warning for tabs have no sliders added
        grid = gridplot([[column(columnL), column(columnR)]]) 
        tabs.append(Panel(child=grid, title=types[s]))
        
    # Returns the tabs and the source data for each tab
    return (tabs, sources)

