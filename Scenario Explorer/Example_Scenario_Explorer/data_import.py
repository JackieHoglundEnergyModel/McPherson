import pandas as pd
from datetime import datetime

# Import data map
data_map = pd.read_excel('data_map.xlsx', index_col=0)
data_dict = {}
base_data_dict = {}

def get_sec(time):
    return time.hour * 360 + time.minute * 60 + time.second
    
def calculate_time_span(model, get_data):
    # Get time information from data table
    mapping = tuple(map(str, data_map[model].loc['time'].split(', ')))
    # Get time data
    time = get_data(model, 'time')

    return range(time[time.index[0]], time[time.index[len(time)-1]]+1, time[time.index[1]] - time[time.index[0]])

def calculation(model, mapping, get_data):
    '''Returns calculated variable using the calculation from the data table'''
    vars = [""]
    vars_dict = {}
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
    ts = calculate_time_span(model, get_data)
    
    # Gets data for variables needed in the calculation and converts to same time span
    for j in vars:
        if j not in ops:
            vars_dict[j] = get_data(model, j)
            if len(tuple(map(str, data_map[model].loc[j].split(', ')))) <= 3:
                var_list = []
                for i in ts:
                    var_list.append(vars_dict[j].values[0])
                vars_dict[j] = pd.Series(var_list, [int(i/ts.step) for i in ts])
                
    new_var = []

    for i in ts:
        i = int(i/ts.step)
        equation = ""
        for j in vars:
            if j in ops:
                equation += j
            else:
                equation += "vars_dict[\"" + j + "\"][" + str(i) + "]"
        new_var.append(eval(equation))

    return pd.DataFrame({'time': get_data(model, 'time'), mapping[0]: new_var})[mapping[0]]

def get_data(model, var):
    '''Returns data based on model and variable using the data table or dictionary'''
    global data_dict
    global base_data_dict

    mapping = tuple(map(str, data_map[model].loc[var].split(', ')))

    # Check if data has been stored
    ### TODO - or is because if data has been updated, calculated data needs to be updated, find a better way to check if data needs to be updated
    if model + "-" + var not in data_dict.keys():
        # Store variables returned from base data
        base_data_dict[model + "-" + var] = data_dict[model + "-" + var] = get_source_data(model, var)
    elif len(mapping) > 4:
        data_dict[model + "-" + var] = calculation(model, mapping, get_data)

    # Return variables
    return data_dict[model + "-" + var]

def change_data(model, var, new):

    global data_dict
    data_dict[model + "-" + var] = new
    
    return

def get_base_data(model, var):
    if model + "-" + var in base_data_dict.keys():
        # Return variables
        return base_data_dict[model + "-" + var]
    else:
        return get_data(model, var)

def get_source_data(model, var):
    '''Returns data based on model and variable using the data table'''
    # Get variable information from data table
    mapping = tuple(map(str, data_map[model].loc[var].split(', ')))
    # Get data path from variable information
    path = 'data' + mapping[1]
    # Get data file from data path
    data = pd.read_csv(path, index_col=False)
    
    # Check if calculation is needed to get variables
    if len(mapping) > 4:
        # Return calculated variables
        return calculation(model, mapping, get_base_data)
    elif var == 'time':
        for i in range(len(data[mapping[0]])):
            # Could potentially be improved
            data.loc[i, mapping[0]] = get_sec(datetime.strptime(data[mapping[0]][i], mapping[3]))
            
    # Return variables
    return data[mapping[0]]