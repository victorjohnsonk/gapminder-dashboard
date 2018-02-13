from bokeh.io import curdoc
from bokeh.layouts import column
from bokeh.models import Div
from data.load_data import get_gapminder

df = get_gapminder()

title = Div(text="<h1>Gapminder Dashboard</h1>")
msg = Div(text="<p>Placeholder Bokeh app — structure setup only.</p>")
msg = Div(text=f"<p>Loaded {len(df)} records from Gapminder dataset.</p>")
curdoc().add_root(column(title, msg))
