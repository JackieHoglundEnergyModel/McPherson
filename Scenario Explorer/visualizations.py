import numpy as np
from bokeh.models import ColumnDataSource, HoverTool, LabelSet, Label, Panel, Tabs, Legend
from bokeh.palettes import *
from bokeh.plotting import figure, show, save
from bokeh.transform import cumsum
from matplotlib.style import available
from silver_data_imports import *
from bokeh.layouts import gridplot
from bokeh.io import output_file, show, save
import pathlib as pl

def get_max_OPF(Scenario_list):
    max_OPF = 0
    for s in Scenario_list:
        for w in s.time_slice:
            test = w.OPF_data.groupby(['Date']).sum().reset_index()
            test = test['OPF_MWh'].max()
            if(test>max_OPF):
                max_OPF = test
    return max_OPF
    
def get_max_Line_OPF(Scenario_list):
    max_OPF = 0
    for s in Scenario_list:
        for w in s.time_slice:
            test = w.OPF_data['OPF_MWh'].max()
            if(test>max_OPF):
                max_OPF = test
    return max_OPF


def create_OPF(OPF_data, time_name, scenario_name, max_OPF):
    '''given OPF_data and output_folder, creates a plot of the OPF results by fuel type OPF per hour, RETURNS a bokeh plot'''
    #get unique categories of fuel to assign color values to each category
    fuel_types = list(OPF_data.kind.unique())
    N = len(fuel_types)
    #DYNAMICALLY assign a color to each fuel type FLEXIBLE
    colors = d3['Category20'][N]
    if(N>20):
        print("ERROR: Explected less than 21 fuel types as max color palette count is 20, found {}".format(N))  
     

    #pivot data to be grouped OPF data and fuel types
    time = OPF_data.groupby(['Date', 'kind']).sum().reset_index()
    time = time.pivot(index='Date', columns='kind', values='MWh')
    time['sum'] = time.sum(axis=1)
    source = ColumnDataSource(time)
    

    #TODO add hover tool
    #TODO remove extra space in x axis
    
    
    #CREATES INDIVIDUAL PLOTS
    #you can adjust plot_width and plot_height to change the dimensions of each plot
    p = figure(x_axis_type="datetime", plot_width=600, y_range=(0,max_OPF+100), plot_height=400, tools = "pan,wheel_zoom,box_zoom,reset,save")

    p.grid.minor_grid_line_color = '#eeeeee'
    #adds stacked area graph
    p.varea_stack(stackers=fuel_types, x='Date', color=colors, legend_label=fuel_types, source=source)
    #adds sum line for tooltip, stacked area doesnt work with tooltip
    p.line(y='sum', x='Date', line_width=100, line_alpha=0.0, source=source)
    # p.legend.orientation = "horizontal"
    # p.legend.location = "top_left"
    # p.legend.background_fill_alpha = 0.2
    p.title.text = scenario_name + " OPF in MWh for " + time_name
    p.legend.visible=False
    #Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total OPF", "@sum")]
    for i in range(len(fuel_types)):
        tips.append((fuel_types[i], "@"+str(fuel_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p
    
def create_Line(data , time_name, scenario_name, max):
    '''given data, creates a line plot of the results by fuel type MW per hour, RETURNS a bokeh plot'''
    #get unique categories of fuel to assign color values to each category
    fuel_types = list(data.kind.unique())
    N = len(fuel_types)
    #DYNAMICALLY assign a color to each fuel type FLEXIBLE
    colors = d3['Category20'][N]
    if(N>20):
        print("ERROR: Explected less than 21 fuel types as max color palette count is 20, found {}".format(N))  
    
    # pivot data to be grouped OPF data and fuel types
    time = data.groupby(['Date', 'kind']).sum().reset_index()
    time = time.pivot(index='Date', columns='kind', values='MWh')
    time['sum'] = time.sum(axis=1)
    source = ColumnDataSource(time)
    
    # Create figure
    p = figure(x_axis_type="datetime", plot_width=600, y_range=(0,max+10), plot_height=400, tools = "pan,wheel_zoom,box_zoom,reset,save")
    
    # Add lines by fuel type
    for i in range(len(fuel_types)):
        p.line(x='Date', y=fuel_types[i], legend_label=fuel_types[i], color=colors[i], line_width=2, source=source)
        
    p.title.text = scenario_name + " MWh for " + time_name
    p.legend.visible=False
    
    # Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total MWh", "@sum")]
    for i in range(len(fuel_types)):
        tips.append((fuel_types[i], "@"+str(fuel_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p
    
def show_aggregate_OPF(scenario_num, plot_num, Scenario_list=None):
    if(Scenario_list==None):
        Scenario_list = get_silver_data()
    # print(Scenario_list)
    # Organize data frame by hour and kind
    aggregate_df = Scenario_list[0].time_slice[0].OPF_data.groupby(['Date', 'kind']).sum().reset_index()
    aggregate_df.rename(columns = {'OPF_MWh': 'MWh'}, inplace = True)
    if "Count" not in aggregate_df.columns:
        aggregate_df.insert(len(aggregate_df.columns), "Count", 0)
    aggregate_df = aggregate_df.assign(MWh = 0)
    
    # Sum all MWh by hour and kind, and count how many have been added (Counts each spevifically, could also be good to count total) 
    s = Scenario_list[scenario_num]
    for w in s.time_slice:
        if "Count" not in w.OPF_data.columns:
            w.OPF_data.insert(len(aggregate_df.columns), "Count", 1)
        w.OPF_data.rename(columns = {'OPF_MWh': 'MWh'}, inplace = True)
        aggregate_df = pd.concat([aggregate_df, w.OPF_data]).groupby(['Date', 'kind']).sum().reset_index()
    
    # Find the max sum
    test = aggregate_df.groupby(['Date']).sum().reset_index()
    max_OPF = test['MWh'].max()
    
    # Find the max average
    max_Line_OPF = aggregate_df['MWh'].max()
    
    # plot Aggregated Total 
    aggregate_plot = figure
    if(plot_num == 1):
        aggregate_plot = create_OPF(aggregate_df , "Time", "Total Aggregate", max_OPF)
    elif(plot_num == 0):
        aggregate_plot = create_Line(aggregate_df , "Time", "Total Aggregate", max_Line_OPF)
    
    return aggregate_plot
    