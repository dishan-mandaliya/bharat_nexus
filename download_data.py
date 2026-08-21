import json
import os
import random

DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# Central coordinates for Gandhinagar Sectors
BASE_LAT, BASE_LON = 23.2230, 72.6492

def save_geojson(filename: str, features: list):
    geojson = {"type": "FeatureCollection", "features": features}
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(geojson, f, indent=2)
    print(f"✔ Successfully saved {len(features)} features to data/{filename}")

# 1. Primary & Arterial Roads (CH-Road, GH-Road, SG Highway corridors)
roads = [
    {
        "type": "Feature",
        "properties": {"id": "ROAD-CH0", "name": "CH Road (Central Axis)", "highway": "primary", "width_m": 30},
        "geometry": {
            "type": "LineString",
            "coordinates": [[72.6200, 23.2000], [72.6400, 23.2200], [72.6600, 23.2400], [72.6800, 23.2600]]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "ROAD-GH", "name": "GH Road Corridor", "highway": "primary", "width_m": 24},
        "geometry": {
            "type": "LineString",
            "coordinates": [[72.6300, 23.2600], [72.6450, 23.2300], [72.6600, 23.2000]]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "ROAD-SGHWY", "name": "Gandhinagar-Ahmedabad Arterial", "highway": "trunk", "width_m": 45},
        "geometry": {
            "type": "LineString",
            "coordinates": [[72.6000, 23.1800], [72.6200, 23.2200], [72.6400, 23.2700]]
        }
    }
]
save_geojson("roads.geojson", roads)

# 2. Water Bodies (Sabarmati River Corridor & Narmada Main Canal)
water_bodies = [
    {
        "type": "Feature",
        "properties": {"id": "WATER-SABARMATI", "name": "Sabarmati River Corridor", "waterway": "river"},
        "geometry": {
            "type": "LineString",
            "coordinates": [[72.6650, 23.1800], [72.6600, 23.2100], [72.6550, 23.2400], [72.6500, 23.2700]]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "WATER-NARMADA-CANAL", "name": "Narmada Main Branch Canal", "waterway": "canal"},
        "geometry": {
            "type": "LineString",
            "coordinates": [[72.6050, 23.2600], [72.6350, 23.2450], [72.6750, 23.2300]]
        }
    }
]
save_geojson("water_bodies.geojson", water_bodies)

# 3. Environmental & Eco-Sensitive Zones (Indroda Nature Park & Forest Reserves)
env_zones = [
    {
        "type": "Feature",
        "properties": {"id": "ENV-INDRODA", "name": "Indroda Nature & Dinosaur Park", "leisure": "nature_reserve"},
        "geometry": {
            "type": "Polygon",
            "coordinates": [[
                [72.6650, 23.1950],
                [72.6850, 23.1950],
                [72.6850, 23.2150],
                [72.6650, 23.2150],
                [72.6650, 23.1950]
            ]]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "ENV-CAPITAL-GREEN", "name": "Sector 1 Forest Conservation Belt", "leisure": "park"},
        "geometry": {
            "type": "Polygon",
            "coordinates": [[
                [72.6300, 23.2050],
                [72.6450, 23.2050],
                [72.6450, 23.2150],
                [72.6300, 23.2150],
                [72.6300, 23.2050]
            ]]
        }
    }
]
save_geojson("environmental_zones.geojson", env_zones)

# 4. Existing Healthcare POIs (Civil Hospital Gandhinagar & Primary Clinics)
hospitals = [
    {
        "type": "Feature",
        "properties": {"id": "HOSP-CIVIL-GNR", "name": "GMERS Civil Hospital Gandhinagar", "amenity": "hospital"},
        "geometry": {
            "type": "Point",
            "coordinates": [72.6420, 23.2250]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "HOSP-SEC21-CH", "name": "Sector 21 Community Health Centre", "amenity": "hospital"},
        "geometry": {
            "type": "Point",
            "coordinates": [72.6510, 23.2380]
        }
    },
    {
        "type": "Feature",
        "properties": {"id": "HOSP-SEC2-CLINIC", "name": "Urban Health Center Sector 2", "amenity": "clinic"},
        "geometry": {
            "type": "Point",
            "coordinates": [72.6310, 23.2120]
        }
    }
]
save_geojson("hospitals_existing.geojson", hospitals)

# 5. Cadastral Land Parcels (TPS & FP Land Records)
parcels = []
for i in range(1, 31):
    lat = BASE_LAT + random.uniform(-0.04, 0.04)
    lon = BASE_LON + random.uniform(-0.04, 0.04)
    delta = 0.0018
    
    poly = [
        [lon, lat],
        [lon + delta, lat],
        [lon + delta, lat + delta],
        [lon, lat + delta],
        [lon, lat]
    ]
    
    parcels.append({
        "type": "Feature",
        "properties": {
            "parcel_id": f"GNR-TPS{random.randint(1,18)}-FP{random.randint(100,999)}",
            "area_sqm": random.choice([3500, 5200, 8500, 12000, 18500]),
            "ownership": random.choice(["Government (Vacant)", "Government (Education Dept)", "Government (Irrigation Dept)", "Clear Private Title"]),
            "zone_type": random.choice(["Public / Semi-Public", "Residential_R1", "Special Infrastructure"])
        },
        "geometry": {
            "type": "Polygon",
            "coordinates": [poly]
        }
    })

save_geojson("parcels.geojson", parcels)