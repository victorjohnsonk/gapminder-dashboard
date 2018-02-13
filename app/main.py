from bokeh.io import curdoc
from bokeh.layouts import column
from bokeh.models import Div

title = Div(text="<h1>Gapminder Dashboard</h1>")
msg = Div(text="<p>Placeholder Bokeh app — structure setup only.</p>")

curdoc().add_root(column(title, msg))
