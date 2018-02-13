import os
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), "gapminder.csv")
SOURCE_URL = "https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv"

def get_gapminder():
    if not os.path.exists(DATA_PATH):
        df = pd.read_csv(SOURCE_URL)
        df.to_csv(DATA_PATH, index=False)
    else:
        df = pd.read_csv(DATA_PATH)
    return df
