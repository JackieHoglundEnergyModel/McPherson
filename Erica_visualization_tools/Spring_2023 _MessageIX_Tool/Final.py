

#importing packages
import pandas as pd
import pyam
import numpy as np
import os
from bokeh.plotting import figure, show
from bokeh.models import TextInput, ColumnDataSource, Legend, Select, Button
from bokeh.palettes import d3
from bokeh.layouts import gridplot, column, row
from function import plotting
from bokeh.models.widgets import Tabs, Panel
from bokeh.io import curdoc
from bokeh.models.callbacks import CustomJS

#getting data and plots
#demand x1
path1="Excel files/MESSAGE_CANADA_output_baseline_v2.csv"
act_total_1, cap_total_1, emis_total_1, d1_c, d1_a, d1_e = plotting(path1)

#demand x 1.15
path2="Excel files/MESSAGE_CANADA_output_demand_1.15_v2.csv"
act_total_115, cap_total_115, emis_total_115, d115_c, d115_a, d115_e = plotting(path2)

#demand x 1.25
path3="Excel files/MESSAGE_CANADA_output_demand_1.25_v2.csv"
act_total_125, cap_total_125, emis_total_125, d125_c, d125_a, d125_e = plotting(path3)

#demand x 1.25
path4="Excel files/MESSAGE_CANADA_output_demand_1.35_v2.csv"
act_total_135, cap_total_135, emis_total_135, d135_c, d135_a, d135_e = plotting(path4)

#making overview plots
#overview activity graph
n=figure(y_range=[0,6000], tooltips=[ ('Year', '@years'),('Activity (GWa)', '@act_total')],title='Total Activity', x_axis_label= 'year', y_axis_label='Total Actvity (GWa)')
source1=ColumnDataSource(data=act_total_1)
n.line(x='years', y='act_total',source=source1, legend_label="Demand x 1",color='red')
source2=ColumnDataSource(data=act_total_115)
n.line(x='years', y='act_total',source=source2, legend_label="Demand x 1.15",color='blue')
source3=ColumnDataSource(data=act_total_125)
n.line(x='years', y='act_total',source=source3, legend_label="Demand x 1.25",color='green')
source4=ColumnDataSource(data=act_total_125)
n.line(x='years', y='act_total',source=source4,legend_label="Demand x 1.35", color='black')
n.add_layout(n.legend[0], 'right')
n.legend.click_policy="hide"

#overview capacity graph
t=figure(y_range=[0,11000],tooltips=[ ('Year', '@years'),('Capacity (GWa)', '@cap_total')], title='Total Capacity', x_axis_label= 'year', y_axis_label='Total Capacity (GWa)')
source5=ColumnDataSource(data=cap_total_1)
t.line(x='years', y='cap_total',source=source5, legend_label="Demand x 1",color='red')
source6=ColumnDataSource(data=cap_total_115)
t.line(x='years', y='cap_total',source=source6, legend_label="Demand x 1.15",color='blue')
source7=ColumnDataSource(data=cap_total_125)
t.line(x='years', y='cap_total',source=source7, legend_label="Demand x 1.25",color='green')
source8=ColumnDataSource(data=cap_total_125)
t.line(x='years', y='cap_total',source=source8,legend_label="Demand x 1.35", color='black')
t.add_layout(t.legend[0], 'right')
t.legend.click_policy="hide"

#overview GHG graph
f=figure(y_range=[0, 2600], tooltips=[ ('Year', '@years'),('Emissions (MtC02)', '@emis_total')], title='Total Emissions', x_axis_label= 'year', y_axis_label='Total Emissions (MtCO2)')
source9=ColumnDataSource(data=emis_total_1)
f.line(x='years', y='emis_total',source=source9, legend_label="Demand x 1",color='red')
source10=ColumnDataSource(data=emis_total_115)
f.line(x='years', y='emis_total',source=source10, legend_label="Demand x 1.15",color='blue')
source11=ColumnDataSource(data=emis_total_125)
f.line(x='years', y='emis_total',source=source11, legend_label="Demand x 1.25",color='green')
source12=ColumnDataSource(data=emis_total_125)
f.line(x='years', y='emis_total',source=source12,legend_label="Demand x 1.35", color='black')
f.add_layout(f.legend[0], 'right')
f.legend.click_policy="hide"


#drop down menu for demand tab
drop = Select(title='Demand', 
options=['Demand x 1', 'Demand x 1.15', 'Demand x 1.25', 'Demand x 1.35' ],
value='Demand x 1',
width=200)

#finding plot we want based on the drop down value function
def find_plot(value):
        if value == 'Demand x 1':
            p1=d1_c
            p2= d1_a        
            p3=d1_e
        elif value == 'Demand x 1.15':
            p1=d115_c
            p2= d115_a      
            p3=d115_e
        elif value=='Demand x 1.25':
            p1=d125_c
            p2= d125_a     
            p3=d125_e
        elif value == 'Demand x 1.35':
            p1=d135_c
            p2= d135_a      
            p3=d135_e
            
        return(p1, p2, p3)


#updating dropdown menu for demand tab
def update_plot(attrname, old, new):
    val=drop.value
    d1_c, d1_a, d1_e=find_plot(val)           
    
    #working
    # layout.children[1]=d1_c
    # layout.children[2]=d1_a             
    # layout.children[3]=d1_e

    #test
    layout.children[1].children[0]=d1_c
    layout.children[1].children[1]=d1_a
    layout.children[2]=d1_e

#drop down menus for comparison tab
drop_scen1 = Select(title='Scenario 1', 
options=['Demand x 1', 'Demand x 1.15', 'Demand x 1.25', 'Demand x 1.35' ],
value='Demand x 1',
width=200)

drop_scen2 = Select(title='Scenario 2', 
options=['Demand x 1', 'Demand x 1.15', 'Demand x 1.25', 'Demand x 1.35' ],
value='Demand x 1.15',
width=200)


#updating dropdown menus for comparison tab
def update_scen1(attrname, old, new):
     val_1=drop_scen1.value
     d1_c, d1_a, d1_e= find_plot(val_1)

     layout_scen.children[1].children[0]=d1_c
     layout_scen.children[2].children[0]=d1_a
     layout_scen.children[3].children[0]=d1_e

def update_scen2(attrname, old, new):
     val_2=drop_scen2.value
     d115_c, d115_a, d115_e= find_plot(val_2)

     layout_scen.children[1].children[1]=d115_c
     layout_scen.children[2].children[1]=d115_a
     layout_scen.children[3].children[1]=d115_e

#making button(s) for overview tab
bt=Button(label='Model Information')

bt_2=Button(label='Scenario Data')

bt_3=Button(label='Input Parameters')

bt_4=Button(label='Run Parameters')

bt_5=Button(label='Assumptions')

#updating button
#model info button
def change_click():
    path='Message.html'
    os.system(path)

#scenario data button
def change_click_2():
     path='scenario_data.pdf'
     os.system(path)

#input parameters button
def change_click_3():
     path='data_CA.xlsx'
     os.system(path)

#run parameters button
def change_click_4():
     path='Message_Canada.pdf'
     os.system(path)

#assuptions button
def change_click_5():
     path='Message_core.html'
     os.system(path)
    


##Updating dropdown and showing platform
drop.on_change("value", update_plot)
drop_scen1.on_change("value", update_scen1)
drop_scen2.on_change("value", update_scen2)
bt.on_click(change_click)
bt_2.on_click(change_click_2)
bt_3.on_click(change_click_3)
bt_4.on_click(change_click_4)
bt_5.on_click(change_click_5)

#layout for overview tab
#plot = gridplot([t,n,f], ncols=2, sizing_mode='stretch_both')   #original, worked
layout_over=column(row(column(bt, bt_2, bt_3, bt_4, bt_5), t, n), f)


#layout for demand tab
layout= column(drop, row(d1_c, d1_a), d1_e)

#layout for camprison tab
layout_scen=column(row(drop_scen1, drop_scen2), row(d1_c, d115_c), row(d1_a, d115_a), row(d1_e, d115_e))
#layout_scen=column(drop_scen1, d1_c, d1_a, d1_e)

#tabs
#tab1=Panel(child=plot, title='Overview')   #original, worked
tab1=Panel(child=layout_over, title='Overview') 
tab2=Panel(child=layout, title='Demand')
tab3=Panel(child=layout_scen, title='Comparison')
tabs_object=Tabs(tabs=[tab1, tab2, tab3])

#curdoc().add_root(layout)
curdoc().add_root(tabs_object)

