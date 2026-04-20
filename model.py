import pandas as pd
from sklearn.linear_model import LinearRegression
import folium

# Load data
data = pd.read_csv("data.csv")

# Create growth score
data['growth_score'] = (
    data['demand'] * 0.4 +
    data['infra_projects'] * 10 +
    data['rent_growth'] * 0.3
)

# Train model
X = data[['price', 'demand', 'infra_projects']]
y = data['growth_score']

model = LinearRegression()
model.fit(X, y)

# ✅ Use stable tile provider (NO BLOCKING)
m = folium.Map(location=[20.5, 78.9], zoom_start=5, tiles=None)

folium.TileLayer(
    tiles="https://tile.openstreetmap.de/{z}/{x}/{y}.png",
    attr="© OpenStreetMap contributors"
).add_to(m)

# Add markers
for _, row in data.iterrows():
    color = "red" if row['growth_score'] > 60 else "green"

    folium.CircleMarker(
        location=[row['lat'], row['lng']],
        radius=10,
        popup=f"""
        <b>{row['area']}</b><br>
        Growth Score: {round(row['growth_score'],2)}<br>
        Demand: {row['demand']}<br>
        Projects: {row['infra_projects']}
        """,
        color=color,
        fill=True,
        fill_opacity=0.7
    ).add_to(m)

legend_html = """
<div style="
position: fixed; 
bottom: 50px; left: 50px; width: 150px; height: 90px; 
background-color: white; z-index:9999; font-size:14px;
border:2px solid grey; padding: 10px;">
<b>Growth Legend</b><br>
<span style="color:red;">●</span> High Growth<br>
<span style="color:green;">●</span> Low Growth
</div>
"""
m.get_root().html.add_child(folium.Element(legend_html))
# Save map
m.save("map.html")

print("Map created successfully!")