import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob
import os

def combine_data():
    # import all csv files from silver results folder
    # todo: parse the dates to combine into a single dataframe
    #print(os.getcwd())
    owd = os.getcwd()
    os.chdir('SILVER_results_AB')
    #print(os.getcwd())
    all_filenames = [i for i in glob.glob('UC_Results_*.csv')] # do this https://www.freecodecamp.org/news/how-to-combine-multiple-csv-files-with-8-lines-of-code-265183e0854/
                                                            #or this https://pandasninja.com/2019/04/how-to-read-lots-of-csv-files-easily-into-pandas/
    print(all_filenames)
    combined_csv = pd.concat([pd.read_csv(f,skiprows=[i for i in range(1,30)],skipfooter=749) for f in all_filenames])
    os.chdir(owd)
    combined_csv.to_csv("combined_csv.csv", index=False, encoding='utf-8-sig')
    #sort combined .csv jsut in case
    
    print(os.getcwd())


def import_data():

    path = "C:/Users/joelg/Documents/0_School/4B/CIVE 499/visualizations/SILVER_postprocess"
    # date range string inputs heregit

    UC_Results = pd.read_csv(
        path + '/SILVER_results_AB/UC_Results_2012-01-31_2012-03-01.csv',index_col=0, skiprows=[i for i in range(1,30)],skipfooter=749)
    #UC_Results_Combined = pd.concat([pd.read_csv(f) for f in all_filenames])
    #print(UC_Results)

    UC_Map = pd.read_csv(
        path + '/SILVER_results_AB/UC_Results_2012-01-31_2012-03-01.csv',index_col=0,skipfooter=(1469))
    UC_Map_Transpose = UC_Map.transpose()

    Line_Flow = pd.read_csv(path + "/SILVER_results_AB/Line_Flow_2012-01-01_2012-01-31.csv")

    Available_VRE_generation = pd.read_csv(
        path + "/SILVER_results_AB/Available_VRE_generation-2012-01-01_2012-01-31.csv")

    Energy_Storage = pd.read_csv(path + "/SILVER_results_AB/Energy_Storage_2012-01-01_2012-01-31.csv")

    return UC_Results, UC_Map_Transpose, Line_Flow, Available_VRE_generation, Energy_Storage

def total_generation(UC_Results,UC_Map):
    # take UC results as a dataframe and sum the generation by generator type.

    # make a dictonary with generator type and rename the columns
    dict_UC_Map = UC_Map['kind'].to_dict()
    UC_Results = UC_Results.rename(columns=dict_UC_Map)

    # add up generation b generator kind
    total_gen = UC_Results.sum(axis=0, skipna=True)
    #print(total_gen)
    total_gen_1 = total_gen.groupby(level=0).sum().to_frame()

    return total_gen_1

def total_generation_plot(gen):
    #transpose the dataframe and create stacked bar chart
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
    gen.plot()
    plt.show()


# ----------------------------------------------------------------------------------------------------------------------

def main():
    combine_data()
    Generators, Map, Lines, VRE, Storage = import_data()
    total_gen = total_generation(Generators, Map)
    gen_type = dispatch_stack(Generators, Map)
    dispatch_stack_plot(gen_type)
    total_generation_plot(total_gen)
    x=1+1
    print(x)
if __name__ == "__main__":
    main()
