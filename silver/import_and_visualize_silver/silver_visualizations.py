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

output_folder = './'

def get_max_OPF(Scenario_list):
    max_OPF = 0
    for s in Scenario_list:
        for w in s.time_slice:
            test = w.OPF_data.groupby(['Date']).sum().reset_index()
            test = test['OPF_MWh'].max()
            if(test>max_OPF):
                max_OPF = test
    return max_OPF

def get_max_UC(Scenario_list):
    max_UC = 0
    for s in Scenario_list:
        for w in s.time_slice:
            test = w.UC_data.groupby(['Date']).sum().reset_index()
            test = test['UC_MWh'].max()
            if(test>max_UC):
                max_UC = test
    return max_UC
    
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
    time = time.pivot(index='Date', columns='kind', values='OPF_MWh')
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
    p.legend.orientation = "horizontal"
    p.legend.location = "top_left"
    p.legend.background_fill_alpha = 0.2
    p.title.text = scenario_name + " OPF in MWh for " + time_name
    p.legend.visible=False
    #Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total OPF", "@sum")]
    for i in range(len(fuel_types)):
        tips.append((fuel_types[i], "@"+str(fuel_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p

def create_VRE(VRE_data):
    '''given UC_data and output_folder, creates a plot of the UC results by fuel type UC per hour, RETURNS a bokeh plot'''
    #get unique categories of fuel to assign color values to each category
    gen_types = list(VRE_data.generator.unique())
    N = len(gen_types)
    #DYNAMICALLY assign a color to each fuel type FLEXIBLE
    colors = d3['Category20'][N]
    if(N>20):
        print("ERROR: Explected less than 21 fuel types as max color palette count is 20, found {}".format(N))  
     

    #pivot data to be grouped UC data and fuel types
    time = VRE_data.groupby(['Date', 'generator']).sum().reset_index()
    time = time.pivot(index='Date', columns='generator', values='VRE')
    time['sum'] = time.sum(axis=1)
    source = ColumnDataSource(time)

    #TODO add hover tool
    #TODO remove extra space in x axis
    
    
    #CREATES INDIVIDUAL PLOTS
    #you can adjust plot_width and plot_height to change the dimensions of each plot
    p = figure(x_axis_type="datetime", plot_width=600, plot_height=400, tools = "pan,wheel_zoom,box_zoom,reset,save")

    p.grid.minor_grid_line_color = '#eeeeee'
    #adds stacked area graph
    p.varea_stack(stackers=gen_types, x='Date', color=colors, legend_label=gen_types, source=source)
    #adds sum line for tooltip, stacked area doesnt work with tooltip
    p.line(y='sum', x='Date', line_width=100, line_alpha=0.0, source=source)
    p.legend.orientation = "horizontal"
    p.legend.location = "top_left"
    p.legend.background_fill_alpha = 0.2
    p.title.text = "Available VRE Generation"
    p.legend.visible=False
    #Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total VRE", "@sum")]
    for i in range(len(gen_types)):
        tips.append((gen_types[i], "@"+str(gen_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p



def create_UC(UC_data, time_name, scenario_name, max_UC):
    '''given UC_data and output_folder, creates a plot of the UC results by fuel type UC per hour, RETURNS a bokeh plot'''
    #get unique categories of fuel to assign color values to each category
    fuel_types = list(UC_data.kind.unique())
    N = len(fuel_types)
    #DYNAMICALLY assign a color to each fuel type FLEXIBLE
    colors = d3['Category20'][N]
    if(N>20):
        print("ERROR: Explected less than 21 fuel types as max color palette count is 20, found {}".format(N))  
     

    #pivot data to be grouped UC data and fuel types
    time = UC_data.groupby(['Date', 'kind']).sum().reset_index()
    time = time.pivot(index='Date', columns='kind', values='UC_MWh')
    time['sum'] = time.sum(axis=1)
    source = ColumnDataSource(time)

    #TODO add hover tool
    #TODO remove extra space in x axis
    
    
    #CREATES INDIVIDUAL PLOTS
    #you can adjust plot_width and plot_height to change the dimensions of each plot
    p = figure(x_axis_type="datetime", plot_width=600, y_range=(0,max_UC+100), plot_height=400, tools = "pan,wheel_zoom,box_zoom,reset,save")

    p.grid.minor_grid_line_color = '#eeeeee'
    #adds stacked area graph
    p.varea_stack(stackers=fuel_types, x='Date', color=colors, legend_label=fuel_types, source=source)
    #adds sum line for tooltip, stacked area doesnt work with tooltip
    p.line(y='sum', x='Date', line_width=100, line_alpha=0.0, source=source)
    p.legend.orientation = "horizontal"
    p.legend.location = "top_left"
    p.legend.background_fill_alpha = 0.2
    p.title.text = scenario_name + " Unit Commitment in MWh for " + time_name
    p.legend.visible=False
    #Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total UC", "@sum")]
    for i in range(len(fuel_types)):
        tips.append((fuel_types[i], "@"+str(fuel_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p

# todo add more specific name for this function
def create_Line(OPF_data , time_name, scenario_name, max_OPF):
    
    '''given OPF_data and output_folder, creates a plot of the OPF results by fuel type OPF per hour, RETURNS a bokeh plot'''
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
    
    # Dynamically assigns tooltip labels to each fuel type
    tips = [("Date", "@Date{%F}"), ("Total MWh", "@sum")]
    for i in range(len(fuel_types)):
        tips.append((fuel_types[i], "@"+str(fuel_types[i])))
    TOOLTIPS = tips
    p.add_tools(HoverTool(tooltips=TOOLTIPS,formatters={"@Date":"datetime"}, attachment = 'above', line_policy='nearest'))
    
    return p

def create_pie(data , time_name, scenario_name):
    '''given data, creates a plot of the results by fuel type MW per hour, RETURNS a bokeh plot'''
    #get unique categories of fuel to assign color values to each category
    fuel_types = list(data.kind.unique())
    N = len(fuel_types)
    #DYNAMICALLY assign a color to each fuel type FLEXIBLE
    colors = d3['Category20'][N]
    if(N>20):
        print("ERROR: Explected less than 21 fuel types as max color palette count is 20, found {}".format(N))  
    
    # Calculate MWh percentage and convert to radians per fuel type
    time = data.drop('Date', axis=1).groupby(['kind']).sum().reset_index()
    sum = time['MWh'].sum()
    time['percentage'] = time['MWh'].apply(lambda x: (x / sum)*100)
    time['angle'] = time['percentage'].apply(lambda x: math.radians(x * 3.6))
    time['colors'] = colors
    
    # Create figure
    p = figure(plot_width=600, plot_height=400, tools = "pan,wheel_zoom,box_zoom,reset,save")
    
    # Add slices to the pie chart
    p.wedge(x=0, y=1, radius=0.6,
        start_angle=cumsum('angle', include_zero=True), end_angle=cumsum('angle'),
        line_color="white", fill_color='colors', legend_field='kind', source=time)
    
    # Set up label data
    time["percentage"] = time["percentage"].round(2)
    time["percentage"] = time["percentage"].astype(str) + '%'
    time["percentage"].loc[time["percentage"] == "0.0%"] = ""
    time["percentage"] = time["percentage"].str.pad(29, side = "both")
    time['anglesum'] = np.cumsum(time['angle'])
    time['anglesum'] = [time['anglesum'][i] - time['angle'][i]/2 for i in range(len(time['anglesum']))]
    source = ColumnDataSource(time)
    
    # Add title, label, hide axis, add tooltips (lables can be set in the middle or at the edge)
    p.title.text = scenario_name + " MWh for " + time_name
    labels = LabelSet(x=0, y=1, text="percentage",
        angle='anglesum', source=source, render_mode='canvas')
    # labels = LabelSet(x=0, y=1, text='percentage',
        # angle=cumsum('angle', include_zero=True), source=source, render_mode='canvas')
    p.add_layout(labels)
    p.axis.axis_label = None
    p.axis.visible = False
    p.grid.grid_line_color = None
    p.add_tools(HoverTool(tooltips=[('Type', '@kind'), ("MWh", "@MWh{0.00}"), ("%", "@percentage{0.00}"+"%")], attachment = 'above'))
    
    return p

def compare_plots_OPF(scenario_list):
    '''given a list of scenarios, creates a plot with tabs for each time slice and scenario so to show comparison of the OPF results'''
    grid=[]
    tabs=[]
    cols=len(scenario_list)
    rows=len(scenario_list[0].time_slice)
    #creates a tab for each week observed
    
    for s in range(cols):    
        for w in range(rows):
            p = scenario_list[s].time_slice[w].OPF_plot
            grid.append(p)
        # exposes the first legend, this works to show only one legend per tab in all scenarios and weeks except for the first in the
        # list of scenarios and time_slices as these contain all graphs with legends that are being spread to the other tabs this is 
        # a compromise as legends cant be created and removed dynamically, the graphs are not being created dynamically, theyre are 
        # just being referenced multiple times
        grid[0].legend.visible=True
        grid = gridplot(grid, ncols=2)    
        tabs.append(Panel(child=grid, title=scenario_list[s].name))
        grid=[]

    for w in range(rows):    
        for s in range(cols):
            p = scenario_list[s].time_slice[w].OPF_plot
            grid.append(p)
        grid[0].legend.visible=True
        grid = gridplot(grid, ncols=2)    
        tabs.append(Panel(child=grid, title=scenario_list[s].time_slice[w].name))
        grid=[]

    #TO DO add saving options for the plots add file names and path options
    
    #Uncomment if you want to see scenarios pop up in browser, good for development purposes
    show(Tabs(tabs=tabs))
   
    #stores the plot in the parent folder containing all scenarios
    # output_folder = pl.Path(scenario_list[0].data_locations)
    # output_file(str(output_folder.parent) + '/OPF_results.html')
    # save(Tabs(tabs=tabs))

    return

def compare_plots(scenario_list):
    '''given a list of scenarios, creates a plot with tabs for each time slice and scenario so to show comparison of the UC results'''
    grid=[]
    tabs=[]
    cols=len(scenario_list)
    rows=len(scenario_list[0].time_slice)
    #creates a tab for each week observed
    
    for s in range(cols):    
        for w in range(rows):
            p = scenario_list[s].time_slice[w].UC_plot
            grid.append(p)
        # exposes the first legend, this works to show only one legend per tab in all scenarios and weeks except for the first in the
        # list of scenarios and time_slices as these contain all graphs with legends that are being spread to the other tabs this is 
        # a compromise as legends cant be created and removed dynamically, the graphs are not being created dynamically, theyre are 
        # just being referenced multiple times
        grid[0].legend.visible=True
        grid = gridplot(grid, ncols=2)    
        tabs.append(Panel(child=grid, title=scenario_list[s].name))
        grid=[]

    for w in range(rows):    
        for s in range(cols):
            p = scenario_list[s].time_slice[w].UC_plot
            grid.append(p)
        grid[0].legend.visible=True
        grid = gridplot(grid, ncols=2)    
        tabs.append(Panel(child=grid, title=scenario_list[s].time_slice[w].name))
        grid=[]

    #TO DO add saving options for the plots add file names and path options
    
    #Uncomment if you want to see scenarios pop up in browser, good for development purposes
    show(Tabs(tabs=tabs))
   
    #stores the plot in the parent folder containing all scenarios
    # output_folder = pl.Path(scenario_list[0].data_locations)
    # output_file(str(output_folder.parent) + '/UC_results.html')
    # save(Tabs(tabs=tabs))

    return
 
def show_OPF(Scenario_list=None):
    
    if(Scenario_list==None):
        Scenario_list = get_silver_data()

    max_OPF = get_max_OPF(Scenario_list)
    for s in Scenario_list:
        for w in s.time_slice:
            w.OPF_plot = create_OPF(w.OPF_data , w.name, s.name, max_OPF)
    compare_plots_OPF(Scenario_list)
    return Scenario_list

def show_UC(Scenario_list=None):
    
    if(Scenario_list==None):
        Scenario_list = get_silver_data()

    max_UC = get_max_UC(Scenario_list)
    for s in Scenario_list:
        for w in s.time_slice:
            w.UC_plot = create_UC(w.UC_data , w.name, s.name, max_UC)
    compare_plots(Scenario_list)
    return Scenario_list
    
def line_OPF(Scenario_list=None):
    if(Scenario_list==None):
        Scenario_list = get_silver_data()

    max_OPF = get_max_Line_OPF(Scenario_list)
    for s in Scenario_list:
        for w in s.time_slice:
            w.OPF_data.rename(columns = {'OPF_MWh': 'MWh'}, inplace = True)
            w.OPF_plot = create_Line(w.OPF_data , w.name, s.name, max_OPF)
    compare_plots_OPF(Scenario_list)
    return Scenario_list



def show_aggregate_OPF(Scenario_list=None):
    if(Scenario_list==None):
        Scenario_list = get_silver_data()
    #TODO update to accept file path and generate individual plot like other show funtions, instead of using first entry in scenario list and timeslice
    # Organize data frame by hour and kind
    aggregate_df = Scenario_list[0].time_slice[0].OPF_data.groupby(['Date', 'kind']).sum().reset_index()
    aggregate_df.insert(len(aggregate_df.columns), "Count", 0)
    aggregate_df = aggregate_df.assign(OPF_MWh = 0)
    
    # Sum all MWh by hour and kind, and count how many have been added (Counts each specifically, could also be good to count total) 
    for s in Scenario_list:
        for w in s.time_slice:
            w.OPF_data.insert(len(aggregate_df.columns), "Count", 1)
            aggregate_df = pd.concat([aggregate_df, w.OPF_data]).groupby(['Date', 'kind']).sum().reset_index()
    
    # for testing
    # aggregate_df.to_csv('Aggregate_Data.csv')
    
    # Combine days
    daily_aggregate_df = aggregate_df.copy()
    daily_aggregate_df["Date"] = daily_aggregate_df["Date"].dt.date
    daily_aggregate_df = daily_aggregate_df.groupby(['Date', 'kind']).sum().reset_index()
    
    # Find the max sum
    test = aggregate_df.groupby(['Date']).sum().reset_index()
    max_OPF = test['OPF_MWh'].max()
    
    # Find the max average
    max_Line_OPF = aggregate_df['OPF_MWh'].max()
    
    # plot Aggregated Total 
    aggregate_plot = figure
    aggregate_plot = create_OPF(aggregate_df , "Time", "Total Aggregate", max_OPF)
    show(aggregate_plot)
    aggregate_plot = create_Line(aggregate_df , "Time", "Total Aggregate", max_Line_OPF)
    show(aggregate_plot)
    
    daily_aggregate_df.to_csv('daily_total_aggregate.csv')
    
    # Find the max sum of daily aggregate
    test = daily_aggregate_df.groupby(['Date']).sum().reset_index()
    max_OPF = test['OPF_MWh'].max()
    
    # Find the max average of daily aggregate
    max_Line_OPF = daily_aggregate_df['OPF_MWh'].max()
    
    # plot Aggregated Total per day
    daily_aggregate_plot = figure
    daily_aggregate_df_total = daily_aggregate_df.drop('Count', axis=1)
    daily_aggregate_plot = create_OPF(daily_aggregate_df_total , "Time", "Total Aggregate per Date", max_OPF)
    show(daily_aggregate_plot)
    daily_aggregate_plot = create_Line(daily_aggregate_df_total , "Time", "Total Aggregate per Date", max_Line_OPF)
    show(daily_aggregate_plot)
    
    aggregate_df = aggregate_df.assign(OPF_MWh=lambda x: x.OPF_MWh / x.Count)
    daily_aggregate_df = daily_aggregate_df.assign(OPF_MWh=lambda x: x.OPF_MWh / x.Count)
    
    # Find the max average sum
    test = aggregate_df.groupby(['Date']).sum().reset_index()
    max_OPF = test['OPF_MWh'].max()
    
    # Find the max average
    max_Line_OPF = aggregate_df['OPF_MWh'].max()
    
    # plot Aggregated Average 
    aggregate_plot = figure
    aggregate_plot = create_OPF(aggregate_df , "Time", "Average Aggregate", max_OPF)
    show(aggregate_plot)
    aggregate_plot = create_Line(aggregate_df , "Time", "Average Aggregate", max_Line_OPF)
    show(aggregate_plot)
    
    # Find the max average sum of daily aggregate
    test = daily_aggregate_df.groupby(['Date']).sum().reset_index()
    max_OPF = test['OPF_MWh'].max()
    
    # Find the max average of daily aggregate
    max_Line_OPF = daily_aggregate_df['OPF_MWh'].max()
    
    # plot Aggregated Average per day
    daily_aggregate_plot = figure
    daily_aggregate_df_total = daily_aggregate_df.drop('Count', axis=1)
    daily_aggregate_plot = create_OPF(daily_aggregate_df_total , "Time", "Average Aggregate per Date", max_OPF)
    show(daily_aggregate_plot)
    daily_aggregate_plot = create_Line(daily_aggregate_df_total , "Time", "Average Aggregate per Date", max_Line_OPF)
    show(daily_aggregate_plot)
    
    #TO DO: Seperate different plot
    
    return
    
def show_composition_OPF(Scenario_list=None):
    if(Scenario_list==None):
        Scenario_list = get_silver_data()

    for s in Scenario_list:
        for w in s.time_slice:
            w.OPF_data.rename(columns = {'OPF_MWh': 'MWh'}, inplace = True)
            w.OPF_plot = create_pie(w.OPF_data , w.name, s.name)
    compare_plots_OPF(Scenario_list)
    return Scenario_list

def main():
    #these two lines will gather data and visualize UC results

    #Option 1 pass filepath variable
    #filepath = Insert_filepath_variable
    #Scenario_list = get_silver_data(filepath)
    
    #Option 2 pass hardcoded filepath
    #Scenario_list = get_silver_data("C:/Users/evand/Documents/__WORK/Sydney Hoffman/SILVER_Results_SH")
    
    #Option 3 pass no variable and ask for user input
    Scenario_list = get_silver_data()
    show_UC(Scenario_list)
    show_OPF(Scenario_list)
    line_OPF(Scenario_list)
    show_aggregate_OPF(Scenario_list)
    show_composition_OPF(Scenario_list)
    
    # VRE_data = import_available_vre_generation("C:/Users/evand/Documents/__WORK/Tamara Visualization/BC/")
    # show(create_VRE(VRE_data))
if __name__ == "__main__":
    main()