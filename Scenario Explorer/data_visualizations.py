import pandas as pd
from bokeh.plotting import figure
from data_import import *

def plot_data(model, type):
    
    if type == "Line":
        var = "distance"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
        
        return p
    
    elif type == "Stacked Area":
        var = "speed"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
    
    elif type == "mass":
        var = "mass"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
        
        return p

    elif type == "distance":
        var = "distance"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
        
        return p

    elif type == "speed":
        var = "speed"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
    
        return p
    
    elif type == "momentum":
        var = "momentum"
        data = get_data(model, var)
        
        p = figure(title=var, x_axis_label='time', y_axis_label=var)
        p.line(data.index, data.tolist())
        
        return p