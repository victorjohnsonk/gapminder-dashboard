from bokeh.io import curdoc
from bokeh.layouts import column, row, Spacer
from bokeh.models import Div, Select, Slider, ColumnDataSource
from bokeh.plotting import figure
from data.load_data import get_gapminder
import pandas as pd

# ----- data -----
df = get_gapminder()

# ----- widgets -----
title = Div(text="<h1 style='text-align:center;'>Gapminder Dashboard</h1>")
info_box = Div(
    text="<p style='text-align:center;color:gray;'>Use filters below to explore global trends in life expectancy, GDP, and population (1952–2007).</p>",
    width=800,
)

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

topn_slider = Slider(start=3, end=20, value=10, step=1, title="Top N Countries by Population")

# ----- KPI boxes -----
avg_life_div = Div(text="<b>Avg Life Exp:</b> 0", width=250, style={'font-size': '14px'})
median_gdp_div = Div(text="<b>Median GDP pc:</b> 0", width=250, style={'font-size': '14px'})
total_pop_div = Div(text="<b>Total Pop:</b> 0", width=250, style={'font-size': '14px'})

# ----- data sources -----
source = ColumnDataSource(data=dict(year=[], lifeExp=[]))
scatter_source = ColumnDataSource(data=dict(gdpPercap=[], lifeExp=[], country=[]))
bar_source = ColumnDataSource(data=dict(country=[], pop=[]))

# ----- line chart -----
plot = figure(height=350, width=700, title="Life Expectancy Over Time")
plot.line("year", "lifeExp", source=source, line_width=2, color="#0072B2")
plot.xaxis.axis_label = "Year"
plot.yaxis.axis_label = "Average Life Expectancy"

# ----- scatter chart -----
scatter = figure(height=350, width=700, title="GDP per Capita vs Life Expectancy")
scatter.circle("gdpPercap", "lifeExp", source=scatter_source, size=8, alpha=0.6, color="#D55E00")
scatter.xaxis.axis_label = "GDP per Capita"
scatter.yaxis.axis_label = "Life Expectancy"

# ----- bar chart -----
bar = figure(height=400, width=700, title="Top N Countries by Population", y_range=[])
bar.hbar(y="country", right="pop", height=0.5, source=bar_source, color="#009E73")
bar.xaxis.axis_label = "Population"
bar.yaxis.axis_label = "Country"

# ----- update functions -----
def update_kpis(data):
    if len(data) == 0:
        avg_life_div.text = "<b>Avg Life Exp:</b> –"
        median_gdp_div.text = "<b>Median GDP pc:</b> –"
        total_pop_div.text = "<b>Total Pop:</b> –"
        return
    avg_life = data["lifeExp"].mean()
    med_gdp = data["gdpPercap"].median()
    total_pop = data["pop"].sum()
    avg_life_div.text = f"<b>Avg Life Exp:</b> {avg_life:,.1f}"
    median_gdp_div.text = f"<b>Median GDP pc:</b> {med_gdp:,.0f}"
    total_pop_div.text = f"<b>Total Pop:</b> {total_pop/1e6:,.1f} M"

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
    update_kpis(year_data)
    update_bar(year_data)

def update_bar(year_data):
    if len(year_data) == 0:
        bar_source.data = dict(country=[], pop=[])
        bar.y_range.factors = []
        return
    topn = topn_slider.value
    top_countries = year_data.nlargest(topn, "pop")[["country", "pop"]]
    bar_source.data = dict(
        country=list(reversed(top_countries["country"])),
        pop=list(reversed(top_countries["pop"]))
    )
    bar.y_range.factors = list(reversed(top_countries["country"]))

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
topn_slider.on_change("value", on_change)

# initial draw
update_data()

# ----- layout -----
kpi_row = row(avg_life_div, median_gdp_div, total_pop_div, Spacer(width=50))
filters_row = row(continent_select, country_select, year_slider)
layout = column(
    title,
    info_box,
    filters_row,
    kpi_row,
    plot,
    scatter,
    topn_slider,
    bar,
    Spacer(height=20)
)

curdoc().add_root(layout)
curdoc().title = "Gapminder Dashboard"
