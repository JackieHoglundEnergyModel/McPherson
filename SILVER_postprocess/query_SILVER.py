import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob
import os
import bokeh.plotting as bp
from bokeh.palettes import brewer
from bokeh.plotting import figure, output_file, show
from bokeh.palettes import Spectral

def import_UC_results():
    # import all csv files from silver results folder
    owd = os.getcwd()
    os.chdir('SILVER_results_AB')
    all_filenames = [i for i in glob.glob('UC_Results_*.csv')]
    combined_csv = pd.concat([pd.read_csv(f,skiprows=[i for i in range(1,30)],index_col=0,skipfooter=749) for f in all_filenames])
    combined_csv.index = pd.to_datetime(combined_csv.index)
    combined_csv = combined_csv.drop(columns=['Total','dr'])
    os.chdir(owd)
    combined_csv.to_csv("combined_csv.csv", index=False, encoding='utf-8-sig')

    #get data about each generator from the first UC_Results CSV file
    os.chdir('SILVER_results_AB')
    map_filename = all_filenames[0]
    UC_Map = pd.read_csv(map_filename, index_col=0, skipfooter=1469)
    UC_Map = UC_Map.drop(columns=['Total', 'dr'])
    UC_Map_Transpose = UC_Map.transpose()

    os.chdir(owd)
    return combined_csv, UC_Map_Transpose

def import_data():
    #todo: parse and combine the other outputs like we did with UC_results. holeing them here for testing for now

    path = "C:/Users/joelg/Documents/0_School/4B/CIVE 499/visualizations/SILVER_postprocess"

    Line_Flow = pd.read_csv(path + "/SILVER_results_AB/Line_Flow_2012-01-01_2012-01-31.csv")

    Available_VRE_generation = pd.read_csv(
        path + "/SILVER_results_AB/Available_VRE_generation-2012-01-01_2012-01-31.csv")

    Energy_Storage = pd.read_csv(path + "/SILVER_results_AB/Energy_Storage_2012-01-01_2012-01-31.csv")

    return Line_Flow, Available_VRE_generation, Energy_Storage

def total_generation(UC_Results,UC_Map):
    # take UC results as a dataframe and sum the generation by generator type.

    # make a dictonary with generator type and rename the columns
    dict_UC_Map = UC_Map['kind'].to_dict()
    UC_Results = UC_Results.rename(columns=dict_UC_Map)

    # add up generation by generator kind
    total_gen = UC_Results.sum(axis=0, skipna=True)
    total_gen_1 = total_gen.groupby(level=0).sum().to_frame()
    print(total_gen_1)
    return total_gen_1

def total_generation_plot(gen):
    #transpose the dataframe and create stacked bar chart
    print(gen.dtypes)
    gen.T.plot.bar(stacked=True)
    plt.show()

def dispatch_stack(UC_Results,UC_Map):
    # take UC results and convert to dispatch stack format with datetime index

    # make a dictonary with generator type and rename the columns
    dict_UC_Map = UC_Map['kind'].to_dict()
    UC_Results = UC_Results.rename(columns=dict_UC_Map)

    # group generation by generator kind
    gen_type = UC_Results.groupby(level=0,axis=1).sum()

    return gen_type

def dispatch_stack_plot(gen):
    print(gen)
    # tool setup
    TOOLTIPS = [("hour", "$index"),
                ("Load", "($y)"), ]
    output_file('stacked_area.html')
    width = 1500
    height = 500
    title = 'Click on legend entries to hide the corresponding lines'
    p = figure(plot_width=width, plot_height=height, x_axis_type='datetime', x_axis_label='Time', y_axis_label='MWH',
               title=title, tooltips=TOOLTIPS, toolbar_location="left")
    p.grid.minor_grid_line_color = '#eeeeee'

    # data source
    gen = gen.rename_axis('Time')
    mySource = bp.ColumnDataSource(gen)

    # the order of the names list changes the order of the stack
    #names = plot_dictionary[scenario]["titles"]
    names = list(gen.columns.values)
    
    # create plots
    p.varea_stack(stackers=names, x='Time', color=Spectral[len(names)], legend_label=names, source=mySource)
    #p.line(gen.index, gen['Demand'], color='black', line_width=2, legend_label='Load')

    # reverse and move the legend entries to match the stacked order
    p.legend.items.reverse()
    p.legend.location = 'top_left'
    p.legend.click_policy = 'hide'

    show(p)

    #return(p)
# ----------------------------------------------------------------------------------------------------------------------

def main():
    Generators, Map = import_UC_results()
    #Generators, Map, Lines, VRE, Storage = import_data()
    #total_gen = total_generation(Generators, Map)
    gen_type = dispatch_stack(Generators, Map)
    dispatch_stack_plot(gen_type)
    #total_generation_plot(total_gen)
if __name__ == "__main__":
    main()
