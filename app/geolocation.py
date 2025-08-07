import folium
from folium.plugins import MarkerCluster
import requests

# IP-based Geolocation
def get_location():
    try:
        res = requests.get("https://ipinfo.io/json")
        data = res.json()
        loc = data['loc'].split(',')
        return float(loc[0]), float(loc[1])
    except Exception:
        return 17.3850, 78.4867  # Default to Hyderabad if error

# Static Mapping of Area Coordinates
city_area_map = {
    "Hyderabad": {
        "Kompally": (17.5372, 78.4678),
        "Maisammaguda": (17.6028, 78.4786),
        "Secunderabad": (17.4557, 78.5150),
        "Miyapur": (17.4933, 78.3915),
        "Gachibowli": (17.4421, 78.3489)
    },
    "Mumbai": {
        "Andheri": (19.1197, 72.8468),
        "Bandra": (19.0606, 72.8363),
        "Borivali": (19.2288, 72.8541)
    },
    "Delhi": {
        "Rohini": (28.7383, 77.0822),
        "Dwarka": (28.5897, 77.0320),
        "Karol Bagh": (28.6519, 77.1907)
    },
    "Bangalore": {
        "Whitefield": (12.9698, 77.7499),
        "Electronic City": (12.8390, 77.6770),
        "Koramangala": (12.9352, 77.6245)
    },
    "Chennai": {
        "T. Nagar": (13.0421, 80.2337),
        "Adyar": (13.0068, 80.2570),
        "Velachery": (12.9766, 80.2211)
    }
}

def get_area_coordinates(city, area):
    city = city.strip().title()
    area = area.strip().title()
    if city in city_area_map and area in city_area_map[city]:
        return city_area_map[city][area]
    else:
        # fallback: return center of the city
        fallback = {
            "Hyderabad": (17.3850, 78.4867),
            "Mumbai": (19.0760, 72.8777),
            "Delhi": (28.6139, 77.2090),
            "Bangalore": (12.9716, 77.5946),
            "Chennai": (13.0827, 80.2707)
        }
        return fallback.get(city, (17.3850, 78.4867))  # default: Hyderabad

# Create Folium Map
def create_map(lat, lon, label):
    m = folium.Map(location=[lat, lon], zoom_start=14)
    marker_cluster = MarkerCluster().add_to(m)
    folium.Marker(
        location=[lat, lon],
        popup=f"Detected: {label}",
        icon=folium.Icon(color="green", icon="trash", prefix='fa')
    ).add_to(marker_cluster)
    map_path = "static/map.html"
    m.save(map_path)
    return map_path
