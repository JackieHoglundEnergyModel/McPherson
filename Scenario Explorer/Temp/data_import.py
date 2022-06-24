from email.mime import base
import pandas as pd
import math
from datetime import datetime

# Import data map
data_map = pd.read_excel('data_map.xlsx', index_col=0)
data_dict = {}
base_data_dict = {}

def get_sec(time):
    '''Returns datetime object as seconds'''
    return time.hour * 360 + time.minute * 60 + time.second
    
def calculate_time_span(ST, tab, get_data):
    '''Calculates the timespan of a Scenario type'''

    # Get time information from data map
    mapping = tuple(map(str, data_map[ST].loc['time'].split(', ')))
    # Get time data
    time = get_data(ST, tab, 'time')

    # Returns the timespan as a range
    return range(time.iloc[0], time.iloc[-1]+1, time.iloc[1] - time.iloc[0])

def calculation(ST, tab, mapping, get_data):
    '''Returns calculated variable using the calculation from the data table'''
    vars = [""]
    vars_dict = {}
    # List of opperators that can be used in calculations
    ops = list(set(mapping[4]) & set("+-*/^()"))
    i = 0
    s = mapping[4].replace(" ", "")

    # Create list of operations and variables needed for the calculation
    for j in range(len(s)):
        if s[j] not in ops:
            vars[i] += s[j]
        else:
            if vars[i] == "":
                vars[i] = s[j]
                i += 1
            else:
                vars.append(s[j])
                i += 2

            if j < len(s)-1:
                vars.append("")
    
    # Get time span
    ts = calculate_time_span(ST, tab, get_data)
    
    # Gets data for variables needed in the calculation and converts to same time span
    for j in vars:
        if j not in ops:
            data = get_data(ST, tab, j)
            if isinstance(data, list) and data == [0]:
                return [0]
            vars_dict[j] = data
            if len(tuple(map(str, data_map[ST].loc[j].split(', ')))) <= 3:
                var_list = []
                for i in ts:
                    var_list.append(vars_dict[j].values[0])
                vars_dict[j] = pd.Series(var_list, [int(i/ts.step) for i in ts])
                
    new_var = []

    # Creates equations with the variable dictionary, evaluates them, and adds them to the new variables list
    for i in ts:
        i = int(i/ts.step)
        equation = ""
        for j in vars:
            if j in ops:
                equation += j
            else:
                equation += "vars_dict[\"" + j + "\"][" + str(i) + "]"
        new_var.append(eval(equation))

    # Returns the new variable as a data frame
    return pd.DataFrame({'time': get_data(ST, tab, 'time'), mapping[0]: new_var})[mapping[0]]

def get_data(ST, tab, var):
    '''Returns data based on ST and variable using the data table or dictionary'''
    global data_dict
    global base_data_dict

    # Check if data exists
    if not isinstance(data_map[ST].loc[var], str) and math.isnan(data_map[ST].loc[var]):
        return [0]

    # Gets variable information from the data map 
    mapping = tuple(map(str, data_map[ST].loc[var].split(', ')))
    
    # Check if data has been stored
    if ST + "-" + tab + "-" + var not in data_dict.keys():
        # Store variables returned from base data (base_data_dict will never be modified while data_dict will change with change_data())
        base_data_dict[ST + "-" + var] = data_dict[ST + "-" + tab + "-" + var] = get_source_data(ST, tab, var)
    if len(mapping) > 4: ### TODO - Check if mapping[4] has a calculation instead (Need to create a consistant format)
        # if len > 4, there is a calculation, and it may need to be updated as variables used in the calculation could have been updated
        data_dict[ST + "-" + tab + "-" + var] = calculation(ST, tab, mapping, get_data)

    # Return variables
    return data_dict[ST + "-" + tab + "-" + var]

def change_data(ST, tab, var, new):
    '''Adds the new data to data_dict'''
    global data_dict
    global base_data_dict

    data_dict[ST + "-" + tab + "-" + var] = new
    if ST + "-" + var not in base_data_dict.keys():
        base_data_dict[ST + "-" + var] = get_source_data(ST, tab, var)

def reset_data(ST):
    '''Resets the data of a Scenario type'''
    global data_dict
    
    for i in data_dict.keys():
        if i.split('-')[0] == ST:
            data_dict[i] = base_data_dict[ST + "-" + i.split('-')[2]]

def get_base_data(ST, tab, var):
    '''Gets the original data'''
    global data_dict
    global base_data_dict

    # Check if data exists
    if not isinstance(data_map[ST].loc[var], str) and math.isnan(data_map[ST].loc[var]):
        return [0]

    # Check if it has been stored
    if ST + "-" + var not in base_data_dict.keys():
        # Store variables returned from base data (base_data_dict will never be modified while data_dict will change with change_data())
        base_data_dict[ST + "-" + var] = data_dict[ST + "-" + tab + "-" + var] = get_source_data(ST, tab, var)

    # Return variables
    return base_data_dict[ST + "-" + var]

def get_source_data(ST, tab, var):
    '''Returns data based on ST and variable using the data table'''
    
    # Check if data exists
    if not isinstance(data_map[ST].loc[var], str) and math.isnan(data_map[ST].loc[var]):
        return [0]

    # Get variable information from data table
    mapping = tuple(map(str, data_map[ST].loc[var].split(', ')))
    # Get data path from variable information
    path = 'data' + mapping[1]
    # Get data file from data path
    data = pd.read_csv(path, index_col=False)
    
    # Check if calculation is needed to get variables
    if len(mapping) > 4:
        # Return calculated variables
        return calculation(ST, tab, mapping, get_base_data)
    elif var == 'time':
        for i in range(len(data[mapping[0]])):
            # Could potentially be improved
            data.loc[i, mapping[0]] = get_sec(datetime.strptime(data[mapping[0]][i], mapping[3]))
            
    # Return variables
    return data[mapping[0]]