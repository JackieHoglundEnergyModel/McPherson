import json
import pandas as pd
from datetime import datetime

# Import data map
f = open('data_map.json')
data_map = json.load(f)
f.close()
data_dict = {}
base_data_dict = {}
aggregate_data_dict = {}

def get_if_aggregate(ST, var):

    # Gets variable information from the data map 
    mapping = data_map[ST][var]

    if 'Aggregate' in mapping.keys():
        return True
    else:
        return False

def get_sec(time):
    '''Returns datetime object as seconds'''
    return time.hour * 360 + time.minute * 60 + time.second
    
def calculate_time_span(ST, tab, num, get_data):
    '''Calculates the timespan of a Scenario type'''

    # Get time data
    time = get_data(ST, tab, num, 'time')

    # Returns the timespan as a range
    return range(time.iloc[0], time.iloc[-1]+1, time.iloc[1] - time.iloc[0])

def calculation(ST, tab, num, mapping, get_data):
    '''Returns calculated variable using the calculation from the data table'''
    vars = [""]
    vars_dict = {}
    # List of opperators that can be used in calculations
    ops = list(set(mapping['Calculation']) & set("+-*/^()"))
    i = 0
    s = mapping['Calculation'].replace(" ", "")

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
    ts = calculate_time_span(ST, tab, num, get_data)
    
    # Gets data for variables needed in the calculation and converts to same time span
    for j in vars:
        if j not in ops:
            data = get_data(ST, tab, num, j)
            if isinstance(data, list) and data == [0]:
                return [0]
            vars_dict[j] = data
            if 'TimeFormat' not in data_map[ST][j].keys():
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
    return pd.DataFrame({'time': get_data(ST, tab, num, 'time'), mapping['Variable']: new_var})[mapping['Variable']]

def get_aggregate_data(ST, tab, num, var):

    # Check if data exists
    if var not in data_map[ST].keys():
        return [0]

    # Gets variable information from the data map 
    mapping = data_map[ST][var]

    # Check if data has been stored
    if ST + "-" + tab + "-" + str(num) + "-" + var not in aggregate_data_dict.keys():
        if mapping['Aggregate'] == 'Average':
            aggregate_data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = aggregate_average()
        elif mapping['Aggregate'] == 'Sum':
            aggregate_data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = aggregate_sum()

    return aggregate_data_dict[ST + "-" + tab + "-" + str(num) + "-" + var]

def aggregate_average():
    ### TODO - FINISH
    return

def aggregate_sum():
    ### TODO - FINISH
    return

def get_data(ST, tab, num, var):
    '''Returns data based on ST and variable using the data table or dictionary'''
    global data_dict
    global base_data_dict

    # Check if data exists
    if var not in data_map[ST].keys():
        return [0]

    # Gets variable information from the data map 
    mapping = data_map[ST][var]
    
    # Check if data has been stored
    if ST + "-" + tab + "-" + str(num) + "-" + var not in data_dict.keys():
        # Store variables returned from base data (base_data_dict will never be modified while data_dict will change with change_data())
        base_data_dict[ST + "-" + var] = data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = get_source_data(ST, tab, num, var)
    if 'Calculation' in mapping.keys():
        # if key exists, there is a calculation
        data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = calculation(ST, tab, num, mapping, get_data)

    # Return variables
    return data_dict[ST + "-" + tab + "-" + str(num) + "-" + var]

def change_data(ST, tab, num, var, new):
    '''Adds the new data to data_dict'''
    global data_dict
    global base_data_dict

    data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = new
    if ST + "-" + var not in base_data_dict.keys():
        base_data_dict[ST + "-" + var] = get_source_data(ST, tab, num, var)

def reset_data(ST):
    '''Resets the data of a Scenario type'''
    global data_dict
    
    for i in data_dict.keys():
        if i.split('-')[0] == ST:
            data_dict[i] = base_data_dict[ST + "-" + i.split('-')[3]]

def get_base_data(ST, tab, num, var):
    '''Gets the original data'''
    global data_dict
    global base_data_dict

    # Check if data exists
    if var not in data_map[ST].keys():
        return [0]

    # Check if it has been stored
    if ST + "-" + var not in base_data_dict.keys():
        # Store variables returned from base data (base_data_dict will never be modified while data_dict will change with change_data())
        base_data_dict[ST + "-" + var] = data_dict[ST + "-" + tab + "-" + str(num) + "-" + var] = get_source_data(ST, tab, num, var)

    # Return variables
    return base_data_dict[ST + "-" + var]

def get_source_data(ST, tab, num, var):
    '''Returns data based on ST and variable using the data table'''
    
    # Check if data exists
    if var not in data_map[ST].keys():
        return [0]

    # Get variable information from data table
    mapping = data_map[ST][var]
    # Get data path from variable information
    path = 'data' + mapping['Path']
    # Get data file from data path
    data = pd.read_csv(path, index_col=False)
    
    # Check if calculation is needed to get variables
    if 'Calculation' in mapping.keys():
        # Return calculated variables
        return calculation(ST, tab, num, mapping, get_base_data)
    elif var == 'time':
        for i in range(len(data[mapping['Variable']])):
            # Could potentially be improved
            data.loc[i, mapping['Variable']] = get_sec(datetime.strptime(data[mapping['Variable']][i], mapping['TimeFormat']))
            
    # Return variables
    return data[mapping['Variable']]