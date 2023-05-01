#this function imports and aggregates the data and produces 3 plots
import pyam
import numpy as np 
import pandas as pd
from bokeh.plotting import figure, show
from bokeh.models import TextInput, ColumnDataSource, Legend
from bokeh.palettes import d3
from bokeh.layouts import gridplot

def plotting(path):
    #aggregating and importing data
    #import data
    data=pd.read_csv(path)

    #make pyam dataframe
    pyam_df=pyam.IamDataFrame(data)

    #copy data for activity, capacity and emissions
    act=pyam_df.copy()
    cap=pyam_df.copy()
    emis=pyam_df.copy()

    #define aggregations
    #activity aggregations
    biomass = ['Primary Energy|biomass|land_use_biomass|M1']

    lng = ['Primary Energy|LNG|LNG_prod|M1']

    coal = ['Primary Energy|coal|coal_extr_ch4|M1', 'Primary Energy|coal|coal_extr|M1', 'Primary Energy|coal|lignite_extr|M1']

    gas = ['Primary Energy|gas|coal_extr_ch4|M1',
            'Primary Energy|gas|gas_extr_1|M1',
            'Primary Energy|gas|gas_extr_2|M1',
            'Primary Energy|gas|gas_extr_3|M1',
            'Primary Energy|gas|gas_extr_4|M1',
            'Primary Energy|gas|gas_extr_5|M1',
            'Primary Energy|gas|gas_extr_6|M1',
            'Primary Energy|gas|oil_extr_1_ch4|M1'
            'Primary Energy|gas|oil_extr_2_ch4|M1'
        'Primary Energy|gas|oil_extr_3_ch4|M1'
        'Primary Energy|gas|oil_extr_4_ch4|M1'
        ]

    oil = ['Primary Energy|crudeoil|oil_extr_1_ch4|M1',
                'Primary Energy|crudeoil|oil_extr_1|M1',
            'Primary Energy|crudeoil|oil_extr_2_ch4|M1',
                'Primary Energy|crudeoil|oil_extr_2|M1',
            'Primary Energy|crudeoil|oil_extr_3_ch4|M1',
                'Primary Energy|crudeoil|oil_extr_3|M1',
                'Primary Energy|crudeoil|oil_extr_4_ch4|M1',
                'Primary Energy|crudeoil|oil_extr_4|M1',
                'Primary Energy|crudeoil|oil_extr_5|M1',
                'Primary Energy|crudeoil|oil_extr_6|M1',
                'Primary Energy|crudeoil|oil_extr_7|M1']

    hydro = ['Primary Energy|renewable|hydro|hydro_hc|M1',  'Primary Energy|renewable|hydro|hydro_lc|M1']

    biomass_renew = ['Primary Energy|renewable|biomass|land_use_biomass|M1']

    solar = ['Primary Energy|renewable|solar_pv|solar_pv_ppl|M1' , 
                'Primary Energy|renewable|solar_th|solar_rc|M1']


    wind = ['Primary Energy|renewable|wind_offshore|wind_ppf|M1', 'Primary Energy|renewable|wind_onshore|wind_ppl|M1']

    lh2 = ['Primary Energy|lh2|h2_liq|M1']

    methanol = ['Primary Energy|methanol|meth_coal_ccs|M1',  'Primary Energy|methanol|meth_coal|M1', 'Primary Energy|methanol|meth_ng_ccs|M1','Primary Energy|methanol|meth_ng|M1' ]

    ethanol = ['Primary Energy|ethanol|eth_bio_ccs|M1', 'Primary Energy|ethanol|eth_bio|M1','Primary Energy|ethanol|liq_bio_ccs|M1','Primary Energy|ethanol|liq_bio|M1']
        
    #Capacity Aggregations
    cap_LNG = ['capacity|LNG_exp']

    cap_biomass = ['capacity|bio_hpl', 'capacity|bio_hpl__air', 'capacity|bio_hpl__cl_fresh', 
                    'capacity|bio_hpl__ot_fresh', 'capacity|bio_hpl__ot_saline', 'capacity|bio_istig',
                    'capacity|bio_istig__air', 'capacity|bio_istig__cl_fresh', 'capacity|bio_istig__ot_fresh', 
                    'capacity|bio_istig__ot_saline', 'capacity|bio_istig_ccs','capacity|bio_istig_ccs__cl_fresh', 
                    'capacity|bio_istig_ccs__ot_fresh', 'capacity|bio_istig_ccs__ot_saline', 'capacity|bio_ppl', 
                    'capacity|bio_ppl__air', 'capacity|bio_ppl__cl_fresh', 'capacity|bio_ppl__ot_fresh', 
                    'capacity|bio_ppl__ot_saline', 'capacity|bio_ppl_co2scr', 'capacity|biomass_i']

    cap_coal = ['capacity|coal_adv', 'capacity|coal_adv__air', 'capacity|coal_adv__cl_fresh',
                    'capacity|coal_adv__ot_fresh', 'capacity|coal_adv__ot_saline', 'capacity|coal_adv_ccs',
                    'capacity|coal_adv_ccs__cl_fresh', 'capacity|coal_adv_ccs__ot_fresh', 'capacity|coal_adv_ccs__ot_saline',
                    'capacity|coal_exp', 'capacity|coal_extr', 'capacity|coal_extr_ch4', 'capacity|coal_gas', 
                    'capacity|coal_hpl', 'capacity|coal_i', 'capacity|coal_ppl', 'capacity|coal_ppl__air', 
                    'capacity|coal_ppl__ot_fresh','capacity|coal_ppl__cl_fresh', 'capacity|coal_ppl__ot_saline', 'capacity|coal_ppl_u',
                    'capacity|coal_ppl_u__air', 'capacity|coal_ppl_u__cl_fresh', 'capacity|coal_ppl_u__ot_fresh',
                    'capacity|coal_ppl_u__ot_saline']

    cap_gas = ['capacity|gas_cc', 'capacity|gas_cc__air', 'capacity|gas_cc__cl_fresh', 'capacity|gas_cc__ot_fresh',
                'capacity|gas_cc__ot_saline', 'capacity|gas_cc_ccs', 'capacity|gas_cc_ccs__cl_fresh', 
                'capacity|gas_cc_ccs__ot_fresh', 'capacity|gas_cc_ccs__ot_saline', 'capacity|gas_ct', 'capacity|gas_exp',
                'capacity|gas_extr_1', 'capacity|gas_extr_2', 'capacity|gas_extr_3', 'capacity|gas_extr_4',
                'capacity|gas_extr_5', 'capacity|gas_extr_6', 'capacity|gas_hpl', 'capacity|gas_hpl__air',
                'capacity|gas_hpl__cl_fresh', 'capacity|gas_hpl__ot_fresh', 'capacity|gas_hpl__ot_saline',
                'capacity|gas_i', 'capacity|gas_ppl', 'capacity|gas_ppl__air', 'capacity|gas_ppl__cl_fresh',
                'capacity|gas_ppl__ot_fresh', 'capacity|gas_ppl__ot_saline', 'capacity|gas_t_d', 
                'capacity|gas_t_d_ch4']

    cap_oil = ['capacity|loil_cc', 'capacity|loil_cc__air', 'capacity|loil_cc__cl_fresh', 'capacity|loil_cc__ot_fresh',
                'capacity|loil_cc__ot_saline', 'capacity|loil_exp', 'capacity|loil_i', 'capacity|loil_ppl', 
                'capacity|loil_ppl__air', 'capacity|loil_ppl__cl_fresh', 'capacity|loil_ppl__ot_fresh',
                'capacity|loil_ppl__ot_saline', 'capacity|oil_exp', 'capacity|oil_extr_1', 'capacity|oil_extr_1_ch4',
                'capacity|oil_extr_2', 'capacity|oil_extr_2_ch4', 'capacity|oil_extr_3', 'capacity|oil_extr_3_ch4',
                'capacity|oil_extr_4', 'capacity|oil_extr_4_ch4', 'capacity|oil_extr_5', 'capacity|oil_extr_6', 
                'capacity|oil_extr_7']

    cap_hydro = ['capacity|hydro_hc', 'capacity|hydro_lc']


    cap_solar = ['capacity|solar_cv1', 'capacity|solar_cv2', 'capacity|solar_cv3', 'capacity|solar_cv4', 
                'capacity|solar_i', 'capacity|solar_pv_ppl', 'capacity|solar_th_ppl', 'capacity|solar_th_ppl__air',
                'capacity|solar_th_ppl__cl_fresh', 'capacity|solar_th_ppl__ot_fresh', 'capacity|solar_th_ppl__ot_saline',
                ]

    cap_wind = ['capacity|wind_cv1', 'capacity|wind_cv2', 'capacity|wind_cv3', 'capacity|wind_cv4', 
                'capacity|wind_ppf', 'capacity|wind_ppl']

    cap_nuclear = ['capacity|nuc_hc', 'capacity|nuc_hc__cl_fresh', 'capacity|nuc_hc__ot_fresh',
                'capacity|nuc_hc__ot_saline', 'capacity|nuc_lc', 'capacity|nuc_lc__cl_fresh', 
                'capacity|nuc_lc__ot_fresh', 'capacity|nuc_lc__ot_saline'] 

    cap_hydrogen = ['capacity|h2_bio', 'capacity|h2_bio_ccs', 'capacity|h2_coal', 'capacity|h2_coal_ccs',
                'capacity|h2_elec', 'capacity|h2_fc_I', 'capacity|h2_fc_RC', 'capacity|h2_fc_trp',
                'capacity|h2_i', 'capacity|h2_liq', 'capacity|h2_smr', 'capacity|h2_smr_ccs', 'capacity|h2_t_d']
    #aggregate variables
    #aggregate activity
    a=act.aggregate(
        "Primary Energy|coal",
        components=coal,
        #append=True
    ).timeseries()

    b=act.aggregate(
        "Primary Energy|renewable|solar",
        components=solar,
        #append=True
    ).timeseries()

    c=act.aggregate(
        "Primary Energy|renewable|hydro",
        components=hydro,
        #append=True
    ).timeseries()

    d=act.aggregate(
        "Primary Energy|ethanol",
        components=ethanol,
        #append=True
    ).timeseries()

    e=act.aggregate(
        "Primary Energy|methanol",
        components=methanol,
        #append=True
    ).timeseries()
        
    f=act.aggregate(
        "Primary Energy|Liq. Hydrogen",
        components=lh2,
        #append=True
    ).timeseries()
        
    g=act.aggregate(
        "Primary Energy|renewable|wind",
        components=wind,
        #append=True
    ).timeseries()

    h=act.aggregate(
        "Primary Energy|renewable|biomass",
        components= biomass_renew,
        #append=True
    ).timeseries()

    i=act.aggregate(
        "Primary Energy|biomass",
        components= biomass,
        #append=True
    ).timeseries()

    j=act.aggregate(
        "Primary Energy|oil",
        components=oil,
        #append=True
    ).timeseries()

    k=act.aggregate(
        "Primary Energy|gas",
        components=gas,
        #append=True
    ).timeseries()

    l=act.aggregate(
        "Primary Energy|LNG",
        components=lng,
    #     append=True
    ).timeseries()

    act_data=pd.concat([a,b,c,d,e,f,g,h,i,j,k,l])

    #turning the act_data back into a pyam dataframe and removing years 1950-2015
    plotyrs = [2020,2025,2030,2035,2040,2045,2050,2055,2060]
    act_data=pyam.IamDataFrame(act_data)
    act_tech = ["Primary Energy|renewable|solar", "Primary Energy|LNG", "Primary Energy|gas", 
                    "Primary Energy|oil", "Primary Energy|biomass", "Primary Energy|renewable|wind",
                    "Primary Energy|Liq. Hydrogen", "Primary Energy|methanol", "Primary Energy|ethanol",
                    "Primary Energy|renewable|hydro", "Primary Energy|renewable|biomass", "Primary Energy|methanol",
                    "Primary Energy|coal"]
    act_data=act_data.filter(variable = act_tech, year=plotyrs).timeseries()

    #making a pivot table for act data
    act_data_pyam = pyam.IamDataFrame(act_data)
    act_df = act_data_pyam.as_pandas()
    act_pivot = act_df.pivot(index='variable', columns='year', values='value')

    #calculating total activity per year
    act_total_2020 = act_data[2020].sum()
    act_total_2025= act_data[2025].sum()
    act_total_2030=act_data[2030].sum()
    act_total_2035=act_data[2035].sum()
    act_total_2040=act_data[2040].sum()
    act_total_2045=act_data[2045].sum()
    act_total_2050=act_data[2050].sum()
    act_total_2055=act_data[2055].sum()
    act_total_2060=act_data[2060].sum()

    act_total=[act_total_2020,act_total_2025,act_total_2030, act_total_2035, act_total_2040, act_total_2045, act_total_2050, act_total_2055, act_total_2060]

    act_total= {
        'years': plotyrs,
        'act_total': act_total
    }

    #aggregate capacity
    m=cap.aggregate(
        "Capacity|LNG",
        components=cap_LNG,
        #append=True
    ).timeseries()

    n=cap.aggregate(
        "Capacity|biomass",
        components=cap_biomass,
        #append=True
    ).timeseries()

    o=cap.aggregate(
        "Capacity|coal",
        components=cap_coal,
        #append=True
    ).timeseries()  

    p=cap.aggregate(
        "Capacity|oil",
        components=cap_oil,
        #append=True
    ).timeseries()

    q=cap.aggregate(
        "Capacity|gas",
        components=cap_gas,
        #append=True
    ).timeseries()

    r=cap.aggregate(
        "Capacity|hydro",
        components=cap_hydro,
        #append=True
    ).timeseries()

    s=cap.aggregate(
        "Capacity|solar",
        components=cap_solar,
        #append=True
    ).timeseries()

    t=cap.aggregate(
        "Capacity|hydrogen",
        components=cap_hydrogen,
        #append=True
    ).timeseries()

    u=cap.aggregate(
        "Capacity|wind_",
        components=cap_wind
        #method=np.sum,
        #append=True
    ).timeseries()

    v=cap.aggregate(
        "Capacity|nuclear",
        components=cap_nuclear,
        #append=True
    ).timeseries()

    cap_data=pd.concat([m,n,o,p,q,r,s,t,u,v])

    #turning the cap_data back into a pyam dataframe and removing years 1950-2015
    cap_data=pyam.IamDataFrame(cap_data)
    cap_tech = ['Capacity|LNG', 'Capacity|biomass', 'Capacity|coal','Capacity|oil',
                    'Capacity|gas', 'Capacity|hydro', 'Capacity|solar', 'Capacity|hydrogen',
                    'Capacity|wind', 'Capacity|nuclear']
    cap_data=cap_data.filter(variable = cap_tech, year=plotyrs).timeseries()

    #making a pivot table for cap data
    cap_data_pyam = pyam.IamDataFrame(cap_data)
    cap_df = cap_data_pyam.as_pandas()
    cap_pivot = cap_df.pivot(index='variable', columns='year', values='value')

    #calcualting total capacity per year
    cap_total_2020 = cap_data[2020].sum()
    cap_total_2025= cap_data[2025].sum()
    cap_total_2030=cap_data[2030].sum()
    cap_total_2035=cap_data[2035].sum()
    cap_total_2040=cap_data[2040].sum()
    cap_total_2045=cap_data[2045].sum()
    cap_total_2050=cap_data[2050].sum()
    cap_total_2055=cap_data[2055].sum()
    cap_total_2060=cap_data[2060].sum()

    cap_total=[cap_total_2020,cap_total_2025,cap_total_2030, cap_total_2035, cap_total_2040, cap_total_2045, cap_total_2050, cap_total_2055, cap_total_2060]

    cap_total= {
        'years': plotyrs,
        'cap_total': cap_total
    }

    #emissions data
    emis_data = emis.filter(variable = 'Emissions|TCE_CO2|CO2_TCE|M1', year = plotyrs).timeseries()
    emis_data_pyam = pyam.IamDataFrame(emis_data)
    emis_df = emis_data_pyam.as_pandas()
    emis_values = emis_df['value'].tolist()

    #total emissions for overview plot
    emis_total={
        'years': plotyrs,
        'emis_total':emis_values
    }

    #turning pivot table into directory 
    for i in range(len(plotyrs)):
        plotyrs[i] = str(plotyrs[i])

    #for cap data
    data_dict_cap = dict()
    data_dict_cap.update({'years':plotyrs})

    data_values_list = cap_pivot.values.tolist()

    for i in range(len(cap_pivot.index)):
        tech = cap_pivot.index[i]
        values = data_values_list[i]

        data_dict_cap.update({tech:values})
        
    #for act data
    data_dict_act = dict()
    data_dict_act.update({'years':plotyrs})

    data_values_list = act_pivot.values.tolist()

    for i in range(len(act_pivot.index)):
        tech = act_pivot.index[i]
        values = data_values_list[i]

        data_dict_act.update({tech:values})

    #Plotting
    #capacity plot

    colors=d3['Category20'][10]      
    p=figure(x_range=plotyrs, height=250, title="Capacity", x_axis_label='year', y_axis_label='Capacity (GWa)')
    source_a=ColumnDataSource(data_dict_cap)
    p.vbar_stack(cap_tech, x='years', width=0.9, source=source_a,color=colors, legend_label=[x.split("|")[-1] for x in cap_tech])
    p.add_layout(p.legend[0], 'right')

    #activity plot
    colors=d3['Category20'][13]
            
    f=figure(x_range=plotyrs, height=250, title="Activity", x_axis_label='year', y_axis_label='Activity (GWa)')
    source_b=ColumnDataSource(data_dict_act)
    f.vbar_stack(act_tech, x='years', width=0.9, source=source_b,color=colors, legend_label=[x.split("|")[-1] for x in act_tech])
    f.add_layout(f.legend[0], 'right')

    #emissions plot
    TCE = {
        'years': plotyrs,
        'TCE': emis_values
    }

    n=figure(y_range=[0,2600], tooltips=[ ('Year', '@years'),('Emissions (MtC02)', '@TCE')], title='Emissions', x_axis_label= 'year', y_axis_label='Total Carbon Emissions (MtCO2)')
    source_c=ColumnDataSource(data=TCE)
    n.line(x='years', y='TCE',source=source_c)

    return(act_total, cap_total, emis_total, p, f, n)