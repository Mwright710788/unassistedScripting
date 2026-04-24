import geopandas as gpd

from shapely.geometry import Point

data = [
    ("Houston", 2304503, -95.36, 29.76),
    ("Austin", 961855, -97.74, 30.26),
    ("Dallas", 1288457, -96.79, 32.77),
    ("Marfa", 1788, -104.02, 30.31),
    ("Lubbock", 257141, -101.85, 33.57)
]

cityList = [{"city": c, "pop": p, "geometry": Point(lon, lat)}
            for c, p, lon, lat in data]

gdf = gpd.GeoDataFrame(cityList, crs = "EPSG:4326")
new_gdf = gdf[(gdf["pop"] > 50000) & (gdf["pop"] < 1000000)]

print(new_gdf)
