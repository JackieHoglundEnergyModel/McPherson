# Silver Visualization Tool 
This python script is used to compare silver results from different model scenrios and time frame runs. The csv output files from silver are visualized as a grid of area charts. the script can be run from any directory on your computer, once run a file system window will pop up and the user will be asked to select the directory where the silver output files are located. 

### Currently, for the script to run the comparisons correctly the files must be in the following tree format:
.

└── Folder containing various model scenarios/  
    ├── Model_Scenario_A/  
    │   ├── time_slice_1/  
    │   │   ├── UC_Results_<dates_start_end>.csv  
    │   │   └── other_results- etc...  
    │   ├── time_slice_2/  
    │   │   └── UC_Results_<dates_start_end>.csv  
    │   └── time_slice_3/  
    │       └── UC_Results_<dates_start_end>.csv  
    └── Model_Scenario_B/  
        ├── time_slice_1/  
        │   └── UC_Results_<dates_start_end>.csv  
        ├── time_slice_2/  
        │   └── UC_Results_<dates_start_end>.csv  
        └── time_slice_3/  
            └── UC_Results_<dates_start_end>.csv  

The folder names can be whatever you desire and there can be as many scenarios and time slices as you desire. However, for the comparisons between scenarios and time slices to work correctly, the names for the folders must match exactly. That is, date format appended to the UC_Results.csv file must match exactly across diferent scenarios. The names of the folder should refelect the scenario and time slice accordingly. the result file names must be in the format of silver output for example:
UC_Results_*.csv

## silver_data_imports.py
This python file contains callable functions to import the data from the silver output files and organizes it into a pandas dataframe.

## silver_visualizations.py
This python file contains the functions to run if you want to visualize silver results. It visualizes the data in the pandas dataframe from data_import.py and generates a grid of area charts visual of UC results.
The visual should automitically open in a browser window. it will also be saved to an html file in the same directory as the python script.

# to run the script:

1. Install requirements:

```
pip install -r requirements.txt
```

3. cd to script location:

```
cd ./compare_silver
```

3. Run script or import the library and use the functions within:

```
Python visualize_UC.py
```

4. Select the directory in popup where the scenarios and timeslices containing silver output files are located:

```
