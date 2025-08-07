# app/location_data.py

# Sample city and area coordinates
location_data = {
    "Hyderabad": {
        "Miyapur": (17.4933, 78.3915),
        "Kukatpally": (17.4931, 78.3995),
        "Gachibowli": (17.4401, 78.3489)
    },
    "Bangalore": {
        "Whitefield": (12.9698, 77.7499),
        "Koramangala": (12.9352, 77.6245),
        "Indiranagar": (12.9716, 77.6412)
    },
    "Delhi": {
        "Rohini": (28.7533, 77.0504),
        "Dwarka": (28.5733, 77.0124),
        "Saket": (28.5222, 77.2082)
    }
}

def get_coordinates(city, area):
    try:
        return location_data[city][area]
    except KeyError:
        return None
