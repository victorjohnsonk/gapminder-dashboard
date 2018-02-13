from bokeh.io import curdoc
from bokeh.layouts import column, row
from bokeh.models import Div, Select, Slider, ColumnDataSource
from bokeh.plotting import figure
from data.load_data import get_gapminder
import pandas as pd

# load data
df = get_gapminder()

# ----- widgets -----
title = Div(text="<h1>Gapminder Dashboard</h1>")

continent_select = Select(
    title="Continent:",
    value="All",
    options=["All"] + sorted(df["continent"].unique().tolist())
)

country_select = Select(
    title="Country:",
    value="All",
    options=["All"] + sorted(df["country"].unique().tolist())
)

year_slider = Slider(
    start=df["year"].min(),
    end=df["year"].max(),
    value=df["year"].max(),
    step=5,
    title="Year"
)

# ----- data sources -----
source = ColumnDataSource(data=dict(year=[], lifeExp=[]))
scatter_source = ColumnDataSource(data=dict(gdpPercap=[], lifeExp=[], country=[]))

# ----- line chart -----
plot = figure(height=350, width=700, title="Life Expectancy Over Time")
plot.line("year", "lifeExp", source=source, line_width=2)
plot.xaxis.axis_label = "Year"
plot.yaxis.axis_label = "Average Life Expectancy"

# ----- scatter chart -----
scatter = figure(height=350, width=700, title="GDP per Capita vs Life Expectancy")
scatter.circle("gdpPercap", "lifeExp", source=scatter_source, size=8, alpha=0.6)
scatter.xaxis.axis_label = "GDP per Capita"
scatter.yaxis.axis_label = "Life Expectancy"

# ----- update functions -----
def update_scatter():
    data = df.copy()
    if continent_select.value != "All":
        data = data[data["continent"] == continent_select.value]
    if country_select.value != "All":
        data = data[data["country"] == country_select.value]
    year_data = data[data["year"] == year_slider.value]
    scatter_source.data = dict(
        gdpPercap=year_data["gdpPercap"],
        lifeExp=year_data["lifeExp"],
        country=year_data["country"]
    )

def update_data():
    data = df.copy()
    if continent_select.value != "All":
        data = data[data["continent"] == continent_select.value]
    if country_select.value != "All":
        data = data[data["country"] == country_select.value]
    data = data[data["year"] <= year_slider.value]
    grouped = data.groupby("year")["lifeExp"].mean().reset_index()
    source.data = grouped
    update_scatter()

def on_change(attr, old, new):
    update_data()

continent_select.on_change("value", on_change)
country_select.on_change("value", on_change)
year_slider.on_change("value", on_change)

# initial draw
update_data()

# ----- layout -----
layout = column(
    title,
    row(continent_select, country_select, year_slider),
    plot,
    scatter
)

curdoc().add_root(layout)
curdoc().title = "Gapminder Dashboard"
