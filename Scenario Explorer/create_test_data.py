from asyncio.windows_events import NULL
import pandas as pd
import os
from datetime import time
import random

from pyparsing import null_debug_action

varlist = ["mass", "distance", "speed", "acceleration"]
d_list = []
v_list = [0]

for i in range(1,4):
    data_dict = {}
    model = "Model " + str(i)
    data_map = pd.read_excel('data_map.xlsx', index_col=0)
    
    inc = random.randint(1,3)

    # length = 60 * 60 * inc
    length = 10 * inc

    time_list = [time(second=0)]

    time_inc = random.randint(1,5)

    for j in range(length):
            s = (j+1)*inc
            s = s % (24 * 3600)
            h = s // 3600
            s %= 3600
            m = s // 60
            s %= 60
            t = time(hour = h, minute = m, second = s)
            time_list.append(t)

    data_dict["time"] = time_list
    
    inc = random.randint(1,7)

    for var in varlist:
        mapping = tuple(map(str, data_map[model].loc[var].split(', ')))
        
        path = "data" + mapping[1]
        
        time_format = NULL
        if len(mapping) > 3:
            time_format = mapping[3]

        data_list = [0]
        
        if var == "mass":
            pd.DataFrame(data={mapping[0]: [random.randint(1,15)]}).to_csv(path, index=False)
        else:
            for j in range(length):
                if var == "distance":
                    delta = random.randint(-5,5)
                    data_list.append(data_list[j] + inc + delta)
                    d_list.append(inc + delta)
                elif var == "speed":
                    data_list.append(d_list[j]/time_inc)
                    v_list.append(d_list[j]/time_inc)
                elif var == "acceleration":
                    data_list.append((v_list[j+1]-v_list[j])/time_inc)

            data_dict[mapping[0]] = data_list
        
    pd.DataFrame(data=data_dict).to_csv(path, index=False)
        
        