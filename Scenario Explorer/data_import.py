import pandas as pd
from datetime import datetime

# Import data map
data_map = pd.read_excel('data_map.xlsx', index_col=0)

def get_sec(time):
    return time.hour * 360 + time.minute * 60 + time.second
    
def calculate_time_span(model):
    # Get time information from data table
    mapping = tuple(map(str, data_map[model].loc['time'].split(', ')))
    # Get data path from variable information
    path = 'data' + mapping[1]
    # Get data file from data path
    time_data = pd.read_csv(path, index_col=False)
    # Get time data
    time = time_data[mapping[0]]

    # Check if variable has timespan, and return timespan in seconds
    if len(mapping) > 3:
        return int((get_sec(datetime.strptime(time[len(time)-1], mapping[3])) - get_sec(datetime.strptime(time[0], mapping[3]))) / (get_sec(datetime.strptime(time[1], mapping[3])) - get_sec(datetime.strptime(time[0], mapping[3]))))
    else:
        return 0

def calculation(model, mapping):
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
    ts = calculate_time_span(model)
    
    # Gets data for variables needed in the calculation and converts to same time span
    for j in vars:
        if j not in ops:
            vars_dict[j] = get_data(model, j)
            if len(tuple(map(str, data_map[model].loc[j].split(', ')))) <= 3:
                var_list = []
                for i in range(ts+1):
                     var_list.append(vars_dict[j][0])
                vars_dict[j] = var_list
            
    new_var = []

    for i in range(ts+1):
        equation = ""
        for j in vars:
            if j in ops:
                equation += j
            else:
                equation += "vars_dict[\"" + j + "\"][" + str(i) + "]"
        new_var.append(eval(equation))

    return pd.DataFrame({'time': get_data(model, 'time'), mapping[0]: new_var})[mapping[0]]

def get_data(model, var):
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
        return calculation(model, mapping)
    elif var == 'time':
        for i in range(len(data[mapping[0]])):
            # Could potentially be improved
            data[mapping[0]][i] = get_sec(datetime.strptime(data[mapping[0]][i], mapping[3]))

    # Return variables
    return data[mapping[0]]

# print(get_data("Model 1", "momentum"))