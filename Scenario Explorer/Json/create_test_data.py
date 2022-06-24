from asyncio.windows_events import NULL
import pandas as pd
import json
from datetime import time
import random

varlist = ["mass", "distance", "speed", "acceleration"]
d_list = []
v_list = [0]

for i in range(1,6):
    data_dict = {}
    model = "Scenario Type " + str(i)
    f = open('data_map.json')
    data_map = json.load(f)
    f.close()
    
    inc = random.randint(1,10)

    # length = 60 * 60 * inc
    length = 10 * inc

    time_list = [time(second=0)]

    time_inc = random.randint(1,10)

    for j in range(length):
            s = (j+1)*time_inc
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
        if var in data_map[model].keys():
            mapping = data_map[model][var]
            
            path = "data" + mapping['Path']
            
            time_format = NULL
            if 'TimeFormat' in mapping:
                time_format = mapping['TimeFormat']

            data_list = [0]
            
            if var == "mass":
                pd.DataFrame(data={mapping['Variable']: [random.randint(1,15)]}).to_csv(path, index=False)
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

                data_dict[mapping['Variable']] = data_list
            
    pd.DataFrame(data=data_dict).to_csv(path, index=False)
        
        