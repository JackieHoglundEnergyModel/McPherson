import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob
import os
from bokeh.plotting import figure
from tkinter import Tk
from tkinter.filedialog import askdirectory
import csv
from dateutil.parser import parse
from datetime import datetime

#contains all the silver Time_slice data
class Time_slice(object):
    name= ''
    data_location = ''
    UC_data = pd.DataFrame()
    UC_plot = figure
    VRE_data = pd.DataFrame()
    VRE_plot = figure
    OPF_data = pd.DataFrame()
    OPF_plot = figure
    line_flow_data = pd.DataFrame()
    

    def __init__(self, name, data_location):
        self.name = name
        self.data_location = data_location

class Scenario(object):
    name= ''
    data_locations = ''
    time_slice = []

    def __init__(self, name, data_location):
        self.name = name
        self.data_locations = data_location
        self.time_slice = []


def is_date(string, fuzzy=False):
    """
    Return whether the string can be interpreted as a date.

    :param string: str, string to check for date
    :param fuzzy: bool, ignore unknown tokens in string if True
    """
    try:
        parse(string, fuzzy=fuzzy)
        return True

    except ValueError:
        return False

#imports OPF results for a Time_slice within a scenario
def import_OPF_results(File_location):

    '''given a file path to a folder containing one silver OPF results file, imports OPF results and returns a pandas dataframe'''
    os.chdir(File_location)
    OPF_results = [i for i in glob.glob('OPF_results_*.csv')]
    header = ["Date"]
    timeseries_rows = []
    generator_stats = []
    
    OPF_df = pd.read_csv(OPF_results[0])
    OPF_df = pd.read_csv(OPF_results[0]).drop(OPF_df.columns[0], axis=1)
    
    # The number of columns dropped
    j = 0
    
    # Drop load and line columns and add Generator columns to header
    for i in range(len(OPF_df.columns)):
        i-=j
        if(OPF_df.columns[i].split('.')[0] == "generator"):
            header.append(OPF_df.iloc[0][i])
        elif (OPF_df.columns[i].split('.')[0] == "load" or OPF_df.columns[i].split('.')[0] == "line"):
            OPF_df = OPF_df.drop(OPF_df.columns[i], axis=1)
            j+=1
            
    # Isolate data sections by iterating through dataframe
    for i, row in OPF_df.iterrows():
        if type(row[0]) != str or not is_date(row[0]):
            generator_stats.append(row.values.tolist())
        elif type(row[0]) == str and is_date(row[0]):
            timeseries_rows.append(row.values.tolist())


    # Create dataframe from second section of rows containing time series data
    timeseries = pd.DataFrame(timeseries_rows, columns=header)

    timeseries['Date'] = pd.to_datetime(timeseries['Date'])
    
    timeseries = timeseries.melt(id_vars=['Date'], value_vars=header[1:-2], var_name='Generator', value_name='OPF_MWh')
    timeseries['OPF_MWh'] = pd.to_numeric(timeseries['OPF_MWh'])
    
    
    # creates dataframe from first section of rows containing generator data then pivots table on Generator to later join with time series data
    header[0] = "Generator"
    
    generator_stats.remove(generator_stats[0])
    generators = pd.DataFrame(generator_stats, columns=header)
    
    generators.set_index('Generator', inplace=True)
    generators = generators.transpose()
    generators.rename_axis('Generator', inplace=True)

    # timeseries.to_csv('Timeseries_Rows.csv')
    # generators.to_csv('Generator_Stats.csv')
    
    # Merge the dataframes
    data = pd.merge(timeseries, generators, how="left", on='Generator')
    
    # Save formatted data of OPF results if desired
    # data.to_csv('OPF_data_merge.csv')

    return data

def import_available_vre_generation(File_location):
    '''given a file path to a folder containing an individual Avalable_VRE_results.csv file, imports results and returns a pandas dataframe'''
    os.chdir(File_location)
    VRE_results = [i for i in glob.glob('Available_VRE_generation*.csv')]
    VRE = pd.read_csv(VRE_results[0])
    VRE = VRE.drop(columns=['Unnamed: 0'])
    VRE.rename(columns={'date':'Date'}, inplace=True)
    VRE = VRE.melt(id_vars=['Date'], value_vars=VRE.columns[1:-1], var_name='generator', value_name='VRE')
    VRE['Date'] = pd.to_datetime(VRE['Date'])
    return VRE

    # TODO add funtionality to get real hour data and not t01 to t0xxx values 
def import_line_flow(File_location):
    '''given a file path to a folder containing an individual line_flow_results.csv file, imports results, adjusts direction to remove negative flow values and returns a pandas dataframe'''
    os.chdir(File_location)
    line_flow_results = [i for i in glob.glob('Line_Flow*.csv')]
    line_flow = pd.read_csv(line_flow_results[0])
    line_flow = line_flow.melt(id_vars=['from','to'], value_vars=line_flow.columns[3:-1], var_name='time', value_name='line_flow')
    direction_corrected = []
    for i, row in line_flow.iterrows():
        if row[3] <0:
            #swap from and to values if line flow is negative
            to = row[1]
            row[1] = row[0]
            row[0] = to
            row[3] = abs(row[3])
            direction_corrected.append(row.values.tolist())
        else:
            direction_corrected.append(row.values.tolist())
    line_flow = pd.DataFrame(direction_corrected, columns=line_flow.columns)
    return line_flow

#imports UC results for a Time_slice within a scenario
def import_UC_results(File_location):
    '''given a file path to a folder containing one silver UC results file, imports UC results and returns a pandas dataframe'''
    os.chdir(File_location)
    UC_results = [i for i in glob.glob('UC_Results_*.csv')]
    header = []
    timeseries_rows = []
    generator_stats = []

    ### ASSUMES ONLY 1 UC RESULTS FILE PER Time_slice folder ### could be changed to store multiple and combine
    with open(UC_results[0], mode='r') as infile:
        csv_reader = csv.reader(infile)
        #get the header g0 - g25 values
        header = next(csv_reader)

        data_flag = 1
        #gathers generator data section of the csv file
        #this is done by reading the file line by line (after the header) until the timeseries data is reached
        while(data_flag == 1):
            test_row = next(csv_reader)
            if(is_date(test_row[0])):
                data_flag = 0
            else:
                generator_stats.append(test_row)

        #Isolates data section and removes bottom values and totals?
        for row in csv_reader:
            if(row[0].isnumeric()):
                continue
            elif(is_date(row[0])):
                timeseries_rows.append(row)
            else:
                continue

    #creates dataframe from first section of rows containing generator data then pivots table on generator ID to later join with time series data
    header[0] = 'Date'
    UC_results = pd.DataFrame(timeseries_rows, columns=header)
    header[0] = 'G_ID'
    UC_data = pd.DataFrame(generator_stats, columns=header)
    UC_data.drop(columns=['Total','dr'] , inplace=True)
    UC_data.set_index('G_ID', inplace=True)
    UC_data = UC_data.transpose()
    UC_data.rename_axis('G_ID', inplace=True)
    
    # UC_data.to_csv('UC_data_transpose.csv')




    #creates dataframe from second section of rows containing time series data
    UC_results['Date'] = pd.to_datetime(UC_results['Date'])
    
    UC_results.drop(columns=['Total','dr'] , inplace=True)
    
    UC_results = UC_results.melt(id_vars=['Date'], value_vars=header[1:-2], var_name='G_ID', value_name='UC_MWh')
    UC_results['UC_MWh'] = pd.to_numeric(UC_results['UC_MWh'])
    #merges the two dataframes into one collumn datasource with each row having a datetime and generator ID + all generator info per row
    #each row has all generator information so each data point in the visualization will have access to generator info 
    
    # UC_results.to_csv('UC_results_pre.csv')
    # UC_data.to_csv('UC_data_pre.csv')
    
    data = pd.merge(UC_results, UC_data, how="left", on='G_ID')
    #save formatted data of UC results if desired
    # data.to_csv('UC_a_test.csv')

    return data

def import_scenarios(data_directory):
    '''imports all the silver scenarios for comparison'''
    silver_scenarios = []
    for i in os.listdir(data_directory):
        if os.path.isdir(data_directory+'/'+i):  
            silver_scenarios.append(Scenario(i, (data_directory+'/'+i)))
    silver_scenarios.sort(key=lambda x: x.name)
    return silver_scenarios

def import_time_slice(data_directory):
    '''imports all the silver time_slice for a scenario'''
    silver_time_slice = []
    for i in os.listdir(data_directory):
        if os.path.isdir(data_directory+'/'+i): 
            silver_time_slice.append(Time_slice(name=i, data_location=data_directory+'/'+i))
    return silver_time_slice

def get_data_directroy():
    '''asks user for the directory containing the silver scenarios for comparison'''
    Tk().withdraw() # we don't want a full GUI, so keep the root window from appearing
    data_directory = askdirectory() # show an "Open" dialog box and return the path to the selected folder
    return data_directory
def get_silver_data(data_directory=None):
    '''accepts a file path to the silver results folder tree or asks user for the directory containing the silver scenarios for comparison then imports all the data into @Time_slice and @scenario objects and returns them as a list of scenarios'''
    if(data_directory == None):
        data_directory = get_data_directroy()
    silver_scenarios = import_scenarios(data_directory)
    for scen in silver_scenarios:
        scen.time_slice = import_time_slice(scen.data_locations)
        for w in scen.time_slice:
            w.OPF_data = import_OPF_results(w.data_location)
            w.UC_data = import_UC_results(w.data_location)
            w.VRE_data = import_available_vre_generation(w.data_location)
            w.line_flow_data = import_line_flow(w.data_location)
            # print(w.UC_data)
            # print()
            # print(w.OPF_data)
    for scen in silver_scenarios:
        #sorts the time_slices by first portion of date in filename, this assumes UC_Results_YYYY-MM-DD_YYYY-MM-DD.csv format
        scen.time_slice.sort(key=lambda date: datetime.strptime(date.name.split('_')[0], "%Y-%m-%d"))
    return silver_scenarios
def main():
    #silver_scen = get_silver_data()
    import_line_flow('C:/Users/evand/Documents/__WORK/Spring COOP/Tamara Visualization/SILVER_UC_Results_TK')
if __name__ == "__main__":
    main()