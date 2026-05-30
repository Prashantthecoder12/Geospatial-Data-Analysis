import pandas as pd
import folium

# 1. Dataset Load Karna (Dummy Data for Demo)
print("Loading Geospatial Sales Data...")
data = {
    'City': ['Delhi', 'Mumbai', 'Bangalore', 'Lucknow', 'Jaipur'],
    'Latitude': [28.6139, 19.0760, 12.9716, 26.8467, 26.9124],
    'Longitude': [77.2090, 72.8777, 77.5946, 80.9462, 75.7873],
    'Demand_Score': [85, 90, 88, 75, 80],  # 100 me se demand kitni hai
    'Current_Stores': [10, 12, 8, 1, 2]    # Abhi wahan kitne stores hain
}
df = pd.DataFrame(data)

print("\n--- Sales Data Overview ---")
print(df)

# 2. Optimal Areas for Expansion (Naye store kholne ki best jagah)
print("\n--- Identifying Optimal Areas for Expansion ---")
# Hum wo jagah dhoondh rahe hain jahan Demand > 70 ho aur Stores < 3 hon
expansion_areas = df[(df['Demand_Score'] > 70) & (df['Current_Stores'] < 3)]
print(expansion_areas[['City', 'Demand_Score', 'Current_Stores']])
print("\nInsight: Lucknow aur Jaipur best cities hain naye stores kholne ke liye, kyunki wahan demand high hai par stores kam hain.")

# 3. Visualizing on a Map (Map banakar uspar dikhana)
print("\n--- Generating Map Visualization ---")
# Base map set karna (India ke map par)
m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

for index, row in df.iterrows():
    # Agar wo naye store wali jagah hai toh wahan Laal (Red) marker lagayenge, warna Neela (Blue)
    if row['City'] in expansion_areas['City'].values:
        marker_color = 'red'
    else:
        marker_color = 'blue'
        
    folium.Marker(
        [row['Latitude'], row['Longitude']],
        popup=f"City: {row['City']} | Demand: {row['Demand_Score']}",
        icon=folium.Icon(color=marker_color)
    ).add_to(m)

# Map ko save karna
m.save('business_expansion_map.html')
print("\nMap saved successfully as 'business_expansion_map.html'.")
print("Geospatial Data Analysis Complete!")
