from bokeh.io import curdoc
from bokeh.layouts import column, row
from bokeh.models import Div, Select, Slider, ColumnDataSource
from bokeh.plotting import figure
from data.load_data import get_gapminder
import pandas as pd

df = get_gapminder()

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

source = ColumnDataSource(data=dict(year=[], lifeExp=[]))

plot = figure(height=350, width=700, title="Life Expectancy Over Time")
plot.line("year", "lifeExp", source=source, line_width=2)

def update_data():
    data = df.copy()
    if continent_select.value != "All":
        data = data[data["continent"] == continent_select.value]
    if country_select.value != "All":
        data = data[data["country"] == country_select.value]
    data = data[data["year"] <= year_slider.value]
    grouped = data.groupby("year")["lifeExp"].mean().reset_index()
    source.data = grouped

def on_change(attr, old, new):
    update_data()

continent_select.on_change("value", on_change)
country_select.on_change("value", on_change)
year_slider.on_change("value", on_change)

update_data()

layout = column(
    title,
    row(continent_select, country_select, year_slider),
    plot
)

curdoc().add_root(layout)
curdoc().title = "Gapminder Dashboard"
