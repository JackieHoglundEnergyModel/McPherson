import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import glob
import os
import bokeh.plotting as bp
from bokeh.palettes import brewer
from bokeh.plotting import figure, output_file, show
from bokeh.palettes import Spectral
from bokeh.models import NumeralTickFormatter


def map_generators():
    from bokeh.io import show
    from bokeh.models import ColumnDataSource
    from bokeh.tile_providers import CARTODBPOSITRON, get_provider
    from pyproj import Proj, transform
    from bokeh.palettes import Spectral
    from bokeh.transform import factor_cmap
    #from pyproj import Transformer

    #https://coderzcolumn.com/tutorials/data-science/plotting-maps-using-bokeh
    #todo: update with this new version of pyproj
    # transformer = Transformer.from_crs('epsg:3857', 'epsg:4326')
    # world_lon1, world_lat1 = transformer.transform(-180, -85)
    # world_lon2, world_lat2 = transformer.transform(180, 85)
    title = "MAP TITLE"
    TOOLTIPS = [("Note", "@Note"),("(Long, Lat)", "(@Longitude, @Latitude)")]

    inProj = Proj(init='epsg:3857')
    outProj = Proj(init='epsg:4326')

    #set start postion of map on north america
    world_lon1, world_lat1 = transform(outProj, inProj, -150, 30)
    world_lon2, world_lat2 = transform(outProj, inProj, -50, 80)

    tile_provider = get_provider(CARTODBPOSITRON)
    p = figure(x_range=(world_lon1, world_lon2), y_range=(world_lat1, world_lat2),
               x_axis_type="mercator", y_axis_type="mercator",
               x_axis_label='Longitude', y_axis_label='Latitude',
               title=title, toolbar_location="left", tooltips=TOOLTIPS,
               tools="pan, wheel_zoom, lasso_select, hover, crosshair, reset", active_scroll="wheel_zoom")
    p.add_tile(tile_provider)

    data = {"Latitude":[48.461797, 48.424476, 48.463957],
                "Longitude":[-123.295421, -123.366674, -123.314182],
                "Note":["Home","Work","School"],
                "Hours_Per_Day":[22,2,0]}

    point_data = pd.DataFrame(data,columns=["Longitude","Latitude","Note","Hours_Per_Day"])
    print(point_data)

    lons, lats = [], []

    for lon, lat in list(zip(point_data["Longitude"], point_data["Latitude"])):
        x, y = transform(outProj, inProj, lon, lat)
        lons.append(x)
        lats.append(y)

    point_data["MercatorX"] = lons
    point_data["MercatorY"] = lats
    print(point_data)
    #todo try this https://github.com/bokeh/bokeh/issues/5112
    #colours = factor_cmap('Hours_Per_Day', palette=Spectral[len(point_data)], factors=factors)
    #https://medium.com/y-data-stories/python-and-bokeh-part-iii-tutorial-116aa2e873eb
    #https://thedatafrog.com/en/articles/show-data-google-map-python/
    p.circle(x="MercatorX", y="MercatorY", size=15, fill_color="blue", fill_alpha=0.8, source=point_data)

    #line_data = point_data[["MercatorX",'MercatorY']]
    #print(line_data)
    #line_data_mercator = line_data.values.tolist()
    #print(line_data_mercator)
    #source = ColumnDataSource(line_data)

    #p.multi_line(line_data_mercator, color=["firebrick", "navy","navy"], line_width=4)
    #p.multi_line([[-13725183.482862288,-13733115.330539783,-13727271.947829062],[6184028.160964645,6177765.293110732,6184390.773277934]], color=["firebrick", "navy", "navy"], line_width=4)
    #p.multi_line(source=source)
    x = [-1.372518e+07, -1.373312e+07, -1.372727e+07]
    y = [6.184028e+06, 6.177765e+06, 6.184391e+06]
    x1 = [-1.373312e+07, -1.372727e+07, -1.372518e+07]
    y1 = [6.177765e+06, 6.184391e+06, 6.184028e+06]
    p.multi_line([x, y], [x1, y1], color="red", alpha=0.8, line_width=10)
    show(p)

def map_generators_BCtest():
    from bokeh.plotting import save
    from bokeh.io import show
    from bokeh.models import ColumnDataSource
    from bokeh.tile_providers import CARTODBPOSITRON, get_provider
    from pyproj import Proj, transform
    from bokeh.palettes import Spectral
    from bokeh.transform import factor_cmap

    title = "BC Generators"
    TOOLTIPS = [("Project Name", "@Project_Name"),("Owner", "@Owner"),("(Long, Lat)", "(@Longitude, @Latitude)")]

    inProj = Proj(init='epsg:3857')
    outProj = Proj(init='epsg:4326')

    #set start postion of map on north america
    world_lon1, world_lat1 = transform(outProj, inProj, -150, 30)
    world_lon2, world_lat2 = transform(outProj, inProj, -50, 80)

    tile_provider = get_provider(CARTODBPOSITRON)
    p = figure(x_range=(world_lon1, world_lon2), y_range=(world_lat1, world_lat2),
               x_axis_type="mercator", y_axis_type="mercator",
               x_axis_label='Longitude', y_axis_label='Latitude',
               title=title, toolbar_location="left", tooltips=TOOLTIPS,
               tools="pan, wheel_zoom, lasso_select, hover, crosshair, reset", active_scroll="wheel_zoom",
               plot_width=700, plot_height=700,)
    p.add_tile(tile_provider)

    data = pd.read_csv("BC_Generation.csv")

    point_data = pd.DataFrame(data, columns=["Project_Name", "Owner", "Longitude", "Latitude",])
    print(point_data)

    lons, lats = [], []

    for lon, lat in list(zip(point_data["Longitude"], point_data["Latitude"])):
        x, y = transform(outProj, inProj, lon, lat)
        lons.append(x)
        lats.append(y)

    point_data["MercatorX"] = lons
    point_data["MercatorY"] = lats

    p.circle(x="MercatorX", y="MercatorY", size=15, fill_color="blue", fill_alpha=0.8, source=point_data)

    #show(p)
    #output_file("BC_Generators.html")
    #save(p)
    return(p)


# ----------------------------------------------------------------------------------------------------------------------
def main():
    map_generators()
    plot = map_generators_BCtest()
    show(plot)


if __name__ == "__main__":
    main()