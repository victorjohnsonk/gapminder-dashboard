from bokeh.io import curdoc
from bokeh.layouts import column, row
from bokeh.models import Div, Select, Slider
from data.load_data import get_gapminder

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

placeholder = Div(text="<p>Charts will appear here.</p>")

layout = column(
    title,
    row(continent_select, country_select, year_slider),
    placeholder
)

curdoc().add_root(layout)
curdoc().title = "Gapminder Dashboard"
