import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import matplotlib.path as mpath
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
import requests, os, datetime
import ipywidgets as widgets
from IPython.display import display, clear_output
from scipy.interpolate import griddata
from scipy.ndimage import gaussian_filter, zoom

def generate_atlas(selected_date):
    date_str = selected_date.strftime('%Y-%m-%d')
    cities = {
        "Dhaka": (23.81, 90.41), "Rajshahi": (24.37, 88.60), "Rangpur": (25.74, 89.27),
        "Sylhet": (24.89, 91.86), "Khulna": (22.84, 89.54), "Barishal": (22.70, 90.35),
        "Chattogram": (22.35, 91.78), "Tetulia": (26.33, 88.55), "Nikli": (24.31, 90.93),
        "Srimangal": (24.30, 91.73), "Cox's Bazar": (21.43, 92.01), "Chuadanga": (23.64, 88.85),
        "Pabna": (24.01, 89.25), "Dinajpur": (25.62, 88.65), "Bogura": (24.84, 89.37),
        "Jessore": (23.16, 89.21), "Comilla": (23.46, 91.18), "Bhola": (22.17, 90.71),
        "Tangail": (24.25, 89.92), "Mymensingh": (24.75, 90.42)
    }
    
    rows = []
    for name, (lat, lon) in cities.items():
        try:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_min&start_date={date_str}&end_date={date_str}&timezone=auto"
            res = requests.get(url, timeout=10).json()
            rows.append({"name": name, "lat": lat, "lon": lon, "tmin": res['daily']['temperature_2m_min'][0]})
        except: continue
    
    pts = pd.DataFrame(rows)
    coldest, warmest = pts.loc[pts['tmin'].idxmin()], pts.loc[pts['tmin'].idxmax()]
    # Interpolation and map rendering logic follows here...
