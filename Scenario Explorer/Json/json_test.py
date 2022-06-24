import json

f = open('data_map.json')
data_map = json.load(f)
for i in data_map:
    print(i)
    for j in data_map[i]:
        print(j)
        print(data_map[i][j])
    print()

f.close()