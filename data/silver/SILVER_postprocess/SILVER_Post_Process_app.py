import streamlit as st
import urllib
from query_SILVER import import_UC_results,total_generation, dispatch_stack, dispatch_stack_plot,total_generation_plot

st.header("SILVER OUTPUT DATA VIEWER")
expander = st.beta_expander("FAQ")
expander.write("Here you could put in some really, really long explanations...")


options = ['AB','BC','MN','NB','NL','NS','ON','PE','QB','SK']

scenario_1 = st.sidebar.selectbox('Province 1', options)
scenario_2 = st.sidebar.selectbox('Province 2', options)

@st.cache
def get_data(scenario):
    Generators, Map = import_UC_results(scenario)
    return(Generators, Map)

try:
    def plot_dispatch_stack(scenario):
        Generators, Map = get_data(scenario)
        gen_type = dispatch_stack(Generators, Map)
        p = dispatch_stack_plot(gen_type)
        return(st.bokeh_chart(p, use_container_width=True))

    def plot_total_gen(scenario):
        Generators, Map = get_data(scenario)
        total_gen = total_generation(Generators, Map)
        p = total_generation_plot(total_gen)
        return (st.bokeh_chart(p, use_container_width=True))

    def total_gen_table(scenario):
        Generators, Map = get_data(scenario)
        total_gen = total_generation(Generators, Map)
        return(total_gen)

    #write to the app
    st.write('Hourly Dispatch Stack')
    st.write(scenario_1)
    plot_dispatch_stack(scenario_1)
    st.write(scenario_2)
    plot_dispatch_stack(scenario_2)

    total_gen_1 = total_gen_table(scenario_1)
    total_gen_2 = total_gen_table(scenario_2)
    st.write('Total Generation (MWH)')

    col1, col2, col3 = st.beta_columns(3)
    with col1:
        st.write(scenario_1)
        #st.dataframe(total_gen_1)
        plot_total_gen(scenario_1)
    with col2:
        st.write(scenario_2)
        st.dataframe(total_gen_2)

except urllib.error.URLError as e:
    st.error(
        """
        **This webapp requires internet access.**

        Connection error: %s
    """
        % e.reason
    )







