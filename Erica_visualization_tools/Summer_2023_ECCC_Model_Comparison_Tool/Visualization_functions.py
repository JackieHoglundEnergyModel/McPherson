#importing libraries
import pandas as pd
from bokeh.plotting import figure, show
from bokeh.models import TextInput, ColumnDataSource, Legend
from bokeh.models import Title, NumeralTickFormatter, BasicTickFormatter, PrintfTickFormatter, HoverTool
from bokeh.palettes import d3, Spectral4
from bokeh.io import output_file, save
import openpyxl
from openpyxl import load_workbook
import panel as pn
from panel.interact import interact, interactive, fixed, interact_manual
from panel import widgets
import os

#Figure 1: Canada's Generation Capacity per year, broken down by energy source
#x axis: year, y axis: total capacity (GW), legend: energy sources
#Assumped applicable model: COPPER

def canada_generation_capacity(data, sname):
    ran = 500  #ran is the y axis limit. replace this with code that calculates the approporiate y axis limit

    source = ColumnDataSource(data)

    #year and regions below is still in post processing world. Can we remove this somehow and pass it in? how "data" looks affects below
    year = source.data['Year'].tolist()   #confirm this is making a list of the years included for the plot. otherwise remove
    regions = data.columns.tolist()       #confirm this corresponds to the data and aggregates regions

    colours = ['#22577A', '#EB2F06', '#CF6A87', '#B71540', '#78E08F', '#95AFC0', '#535C68',  '#079992', '#F6B93B', '#F6793B', '#8de4d3']
    p = figure(title=f"Canada Generation Capacity", x_range=year, y_range=[0,ran], plot_height=550, plot_width=750, toolbar_location=None, tools="")  
    p.vbar_stack(regions, x = 'Year', width=0.5, color=colours, source=source, legend_label=['Hydro', 'Nuclear', 'Coal', 'Diesel', 'Biomass', 'Natural Gas CC', 'Natural Gas SC', 'Wind', 'Solar', 'Lithium Battery', 'Pump Hydro Storage'])
    #how can we map colors to specific technology so they are consistant?
    #legend labels need to correspond to "data". maybe we can pull them directly from there?

    title = Title(text=f"Scenario: {sname} baseline demand")
    p.add_layout(title, 'above')
    p.legend.label_text_font_size = '10pt'
    p.add_layout(p.legend[0], 'right')
    p.legend[0].items.reverse()   #why do we reverese the order of the legend?
    p.legend.click_policy="hide"
    p.xaxis.axis_label = 'Year'
    p.yaxis.axis_label = 'Total Capacity (GW)'
    p.yaxis.formatter = NumeralTickFormatter(format='0,0')
    p.xgrid.visible = False
    p.ygrid.visible = False
    p.axis.axis_label_text_font_style = 'bold'
    TOOLTIPS = [( 'Hydro', '@hydro'), ('Nuclear', '@nuclear'), ('Coal', '@coal'), ('Diesel', '@diesel'), ('Biomass', '@biomass'), ('Natural Gas CC', '@gasCC'), ('Natural Gas SC', '@gasSC'), ('Wind', '@wind'), ('Solar', '@solar'), ('Lithium Battery', '@LB'), ('Pump Hydro Storage', '@PHS')] #this needs to correspond to 'data'
    plot.add_tools(HoverTool(tooltips=TOOLTIPS))

    return p

#Figure 2: Provincial Generation Capacity, broken down per energy source 
#x axis: province, y axis: total capacity (GW), legend: energy sources, needed dropdown: year
#Assumped applicable model: COPPER

#year may be in "data" but need it somewhere
def prov_generation_capacity(data, sname, year):
    ran=160 #replace with function to calculate appropriate y axis limit

    source = ColumnDataSource(data)

    #province and regions below is still in post processing world. Can we remove this somehow and pass it in? how "data" looks affects below
    regions = data.columns.tolist()
    province = source.data['Province'].tolist()

    colours = ['#22577A', '#EB2F06', '#CF6A87', '#B71540', '#78E08F', '#95AFC0', '#535C68',  '#079992', '#F6B93B', '#F6793B', '#8de4d3']
    p = figure(title=f"Total Generation Capacity", x_range=province, y_range=[0,ran], plot_height=550, plot_width=1500, toolbar_location=None, tools="")
    p.vbar_stack(regions, x = 'Province', width=0.5, color=colours, source=source, legend_label=['Hydro', 'Nuclear', 'Coal', 'Diesel', 'Biomass', 'Natural Gas CC', 'Natural Gas SC', 'Wind', 'Solar', 'Lithium Battery', 'Pump Hydro Storage'])
    #how can we map colors to specific technology so they are consistant?
    #legend labels need to correspond to "data". maybe we can pull them directly from there?

    p.add_layout(Title(text=f"Scenario: {sname} baseline demand"), 'above')
    p.add_layout(Title(text=f"Year: {year}"), 'above')
    p.legend.label_text_font_size = '10pt'
    p.add_layout(p.legend[0], 'right')
    p.legend[0].items.reverse()     #why?
    p.legend.click_policy="hide"
    p.xaxis.axis_label = 'Province'
    p.yaxis.axis_label = 'Total Capacity (GW)'
    p.yaxis.formatter = NumeralTickFormatter(format='0,0')
    p.xgrid.visible = False
    p.ygrid.visible = False
    p.axis.axis_label_text_font_style = 'bold'
    TOOLTIPS = [( 'Hydro', '@hydro'), ('Nuclear', '@nuclear'), ('Coal', '@coal'), ('Diesel', '@diesel'), ('Biomass', '@biomass'), ('Natural Gas CC', '@gasCC'), ('Natural Gas SC', '@gasSC'), ('Wind', '@wind'), ('Solar', '@solar'), ('Lithium Battery', '@LB'), ('Pump Hydro Storage', '@PHS')] #this needs to correspond to 'data'
    p.add_tools(HoverTool(tooltips=TOOLTIPS))

    return p

#Figure 3: New Installed Generation Capcity per province, broken down by energy source
#x axis: province, y axis: new installed capacity (GW), legend: energy sources, needed dropdown: year
#Assumped applicable model: COPPER

def new_installed_capacity_prov(data, sname, year):
    ran=160 #replace with function to calculate appropriate y axis limit

    source = ColumnDataSource(data)

    #province and regions below is still in post processing world. Can we remove this somehow and pass it in? how "data" looks affects below
    regions = data.columns.tolist()
    province = source.data['Province'].tolist()

    colours = ['#22577A', '#EB2F06', '#CF6A87', '#B71540', '#78E08F', '#95AFC0', '#535C68',  '#079992', '#F6B93B', '#F6793B', '#8de4d3']
    p = figure(title=f"Canada New Installed Generation Capacity Per Province", x_range=province, y_range=[0,ran], plot_height=550, plot_width=1500, toolbar_location=None, tools="")
    p.vbar_stack(regions, x = 'Province', width=0.5, color=colours, source=source, legend_label=['Hydro', 'Nuclear', 'Coal', 'Diesel', 'Biomass', 'Natural Gas CC', 'Natural Gas SC', 'Wind', 'Solar', 'Lithium Battery', 'Pump Hydro Storage'])
    #how can we map colors to specific technology so they are consistant?
    #legend labels need to correspond to "data". maybe we can pull them directly from there?

    p.add_layout(Title(text=f"Scenario: {sname} baseline demand"), 'above')
    p.add_layout(Title(text=f"Year: {year}"), 'above')
    p.legend.label_text_font_size = '10pt'
    p.add_layout(p.legend[0], 'right')
    p.legend[0].items.reverse()     #why?
    p.legend.click_policy="hide"
    p.xaxis.axis_label = 'Province'
    p.yaxis.axis_label = 'New Installed Capacity (GW)'
    p.yaxis.formatter = NumeralTickFormatter(format='0,0')
    p.xgrid.visible = False
    p.ygrid.visible = False
    p.axis.axis_label_text_font_style = 'bold'
    TOOLTIPS = [( 'Hydro', '@hydro'), ('Nuclear', '@nuclear'), ('Coal', '@coal'), ('Diesel', '@diesel'), ('Biomass', '@biomass'), ('Natural Gas CC', '@gasCC'), ('Natural Gas SC', '@gasSC'), ('Wind', '@wind'), ('Solar', '@solar'), ('Lithium Battery', '@LB'), ('Pump Hydro Storage', '@PHS')] #this needs to correspond to 'data'
    p.add_tools(HoverTool(tooltips=TOOLTIPS))

    return p


#Figure 4: New Installed Generation Capcity per year, broken down by energy source
#x axis: year, y axis: new installed capacity (GW), legend: energy sources, needed dropdown: province
#Assumped applicable model: COPPER

def new_installed_capacity_year(data, sname):
    ran=160 #replace with function to calculate appropriate y axis limit

    source = ColumnDataSource(data)

    #update when "data" is known
    regions = data.columns.tolist()
    year = source.data['Year'].tolist()

    colours = ['#22577A', '#EB2F06', '#CF6A87', '#B71540', '#78E08F', '#95AFC0', '#535C68',  '#079992', '#F6B93B', '#F6793B', '#8de4d3']
    p = figure(title=f"Canada New Installed Generation Capacity", x_range=year, y_range=[0,ran], plot_height=550, plot_width=750, toolbar_location=None, tools="")
    p.vbar_stack(regions, x = 'Year', width=0.5, color=colours, source=source, legend_label=['Hydro', 'Nuclear', 'Coal', 'Diesel', 'Biomass', 'Natural Gas CC', 'Natural Gas SC', 'Wind', 'Solar', 'Lithium Battery', 'Pump Hydro Storage'])
    #how can we map colors to specific technology so they are consistant?
    #legend labels need to correspond to "data". maybe we can pull them directly from there?

    p.add_layout(Title(text=f"Scenario: {sname} baseline demand"), 'above')
    p.legend.label_text_font_size = '10pt'
    p.add_layout(p.legend[0], 'right')
    p.legend[0].items.reverse()    #why
    p.legend.click_policy="hide"
    p.xaxis.axis_label = 'Year'
    p.yaxis.axis_label = 'New Installed Capacity (GW)'
    p.yaxis.formatter = NumeralTickFormatter(format='0,0')
    p.xgrid.visible = False
    p.ygrid.visible = False
    p.axis.axis_label_text_font_style = 'bold'
    TOOLTIPS = [( 'Hydro', '@hydro'), ('Nuclear', '@nuclear'), ('Coal', '@coal'), ('Diesel', '@diesel'), ('Biomass', '@biomass'), ('Natural Gas CC', '@gasCC'), ('Natural Gas SC', '@gasSC'), ('Wind', '@wind'), ('Solar', '@solar'), ('Lithium Battery', '@LB'), ('Pump Hydro Storage', '@PHS')]
    #above needs to match "data"
    p.add_tools(HoverTool(tooltips=TOOLTIPS))

    return p
