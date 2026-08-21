"""
Bharat Nexus — Spatial Decision Intelligence Platform
Geospatial MCDA Engine with Facility Gap Analysis, Traffic Mobility & Demographics
"""

import math
from typing import List, Dict, Any, Optional

# ---------------------------------------------------------------------------
# Existing Facilities Registry (For Gap Analysis & Proximity Checks)
# ---------------------------------------------------------------------------
EXISTING_HOSPITALS = [
    {"name": "Civil Hospital Gandhinagar (Sector 12)", "lat": 23.2245, "lng": 72.6510},
    {"name": "Apollo Hospitals International (Bhat)", "lat": 23.1120, "lng": 72.6105},
    {"name": "GMERS Medical College & Hospital", "lat": 23.2380, "lng": 72.6420},
    {"name": "SMS Multispeciality Hospital (Kudasan)", "lat": 23.1780, "lng": 72.6320},
]

EXISTING_PARKS = [
    {"name": "Indroda Nature & Botanical Park", "lat": 23.1950, "lng": 72.6580},
    {"name": "Sector 28 Botanical Garden", "lat": 23.2410, "lng": 72.6640},
    {"name": "Children's Traffic & Recreation Park", "lat": 23.2190, "lng": 72.6410},
    {"name": "Punit Van Botanical Reserve", "lat": 23.2080, "lng": 72.6320},
]

EXISTING_SUBSTATIONS = [
    {"name": "GETCO 220kV Gandhinagar Substation", "lat": 23.2100, "lng": 72.6600},
    {"name": "Infocity 66kV Grid Substation", "lat": 23.1850, "lng": 72.6310},
]

KNOWN_LANDMARKS: Dict[str, Dict[str, Any]] = {
    "iar": {"name": "Institute of Advanced Research (IAR)", "lat": 23.2185, "lng": 72.6734},
    "institute of advanced research": {"name": "Institute of Advanced Research (IAR)", "lat": 23.2185, "lng": 72.6734},
    "infocity": {"name": "Infocity IT Park Hub", "lat": 23.1895, "lng": 72.6284},
    "mahatma mandir": {"name": "Mahatma Mandir Convention Centre", "lat": 23.2285, "lng": 72.6592},
    "station": {"name": "Gandhinagar Capital Station", "lat": 23.2270, "lng": 72.6390},
    "capital railway station": {"name": "Gandhinagar Capital Station", "lat": 23.2270, "lng": 72.6390},
    "pdpu": {"name": "PDEU / PDPU University Campus", "lat": 23.1558, "lng": 72.6669},
    "pdeu": {"name": "PDEU / PDPU University Campus", "lat": 23.1558, "lng": 72.6669},
    "gift city": {"name": "GIFT City Financial Zone", "lat": 23.1610, "lng": 72.6840},
    "central vista": {"name": "Central Vista Sector 11", "lat": 23.2050, "lng": 72.6450},
    "sector 11": {"name": "Central Vista Sector 11", "lat": 23.2050, "lng": 72.6450},
    "sector 28": {"name": "Sector 28 Industrial Belt", "lat": 23.2350, "lng": 72.6680},
}

GANDHINAGAR_PARCELS: List[Dict[str, Any]] = [
    {
        "parcel_id": "GNR-TPS3-FP172",
        "latitude": 23.1895,
        "longitude": 72.6284,
        "area_sqm": 8500,
        "terrain_slope_pct": 0.6,
        "dist_to_main_road_m": 120.0,
        "road_name": "GH-Road 40m Primary Arterial",
        "road_width_m": 40.0,
        "traffic_density": "High (24,500 PCU/day - Dedicated Corridor)",
        "catchment_population_3km": 168400,
        "dist_to_water_m": 1673.9,
        "dist_to_forest_m": 2100,
        "zone_type": "Special Infrastructure & Civic",
        "ownership": "Government (Irrigation Dept)",
        "landmark_address": "Near Infocity Junction, GH Road Commercial Corridor",
        "land_quality": "Grade-A (High-Bearing Consolidated Alluvial)",
    },
    {
        "parcel_id": "GNR-TPS1-FP014",
        "latitude": 23.2285,
        "longitude": 72.6592,
        "area_sqm": 9400,
        "terrain_slope_pct": 0.8,
        "dist_to_main_road_m": 95.0,
        "road_name": "CH-Road 36m Arterial Highway",
        "road_width_m": 36.0,
        "traffic_density": "Moderate-High (18,200 PCU/day)",
        "catchment_population_3km": 142300,
        "dist_to_water_m": 1800.0,
        "dist_to_forest_m": 1900,
        "zone_type": "Institutional & Civic Utility",
        "ownership": "Roads & Buildings Department",
        "landmark_address": "Near Mahatma Mandir Convention Centre, CH Road",
        "land_quality": "Grade-A (High-Bearing Alluvial)",
    },
    {
        "parcel_id": "GNR-TPS12-FP263",
        "latitude": 23.2185,
        "longitude": 72.6734,
        "area_sqm": 5200,
        "terrain_slope_pct": 0.4,
        "dist_to_main_road_m": 80.0,
        "road_name": "Koba-Gandhinagar 4-Lane Highway",
        "road_width_m": 45.0,
        "traffic_density": "Very High (32,000 PCU/day - Regional Transit)",
        "catchment_population_3km": 115000,
        "dist_to_water_m": 450.0,
        "dist_to_forest_m": 1840,
        "zone_type": "Public / Semi-Public & Civic",
        "ownership": "State Government Revenue Land",
        "landmark_address": "Near Institute of Advanced Research (IAR), Highway Corridor",
        "land_quality": "Grade-A (High Load-Bearing Alluvial)",
    },
    {
        "parcel_id": "GNR-TPS4-FP410",
        "latitude": 23.2270,
        "longitude": 72.6390,
        "area_sqm": 12000,
        "terrain_slope_pct": 0.9,
        "dist_to_main_road_m": 210.0,
        "road_name": "Sector 6 Feeder Transit Link",
        "road_width_m": 24.0,
        "traffic_density": "Moderate (12,400 PCU/day)",
        "catchment_population_3km": 154800,
        "dist_to_water_m": 2200.0,
        "dist_to_forest_m": 1450,
        "zone_type": "Commercial & Open Reserve",
        "ownership": "Gandhinagar Municipal Corporation (GMC)",
        "landmark_address": "Near Capital Railway Station, Opp. Sector 6",
        "land_quality": "Grade-B (Medium Load-Bearing Alluvium)",
    },
    {
        "parcel_id": "GNR-TPS2-FP045",
        "latitude": 23.2050,
        "longitude": 72.6450,
        "area_sqm": 4300,
        "terrain_slope_pct": 0.3,
        "dist_to_main_road_m": 60.0,
        "road_name": "Sector 11 Central Promenade Avenue",
        "road_width_m": 30.0,
        "traffic_density": "Moderate (14,100 PCU/day)",
        "catchment_population_3km": 128900,
        "dist_to_water_m": 850.0,
        "dist_to_forest_m": 1200,
        "zone_type": "Public Open Space / Recreation",
        "ownership": "Gandhinagar Municipal Corporation (GMC)",
        "landmark_address": "Central Vista Sector 11 Promenade Corridor",
        "land_quality": "Grade-A (Stable Loam)",
    },
    {
        "parcel_id": "GNR-TPS9-FP102",
        "latitude": 23.1558,
        "longitude": 72.6669,
        "area_sqm": 15500,
        "terrain_slope_pct": 0.7,
        "dist_to_main_road_m": 180.0,
        "road_name": "Knowledge Corridor Expressway",
        "road_width_m": 36.0,
        "traffic_density": "Moderate-High (19,800 PCU/day)",
        "catchment_population_3km": 94500,
        "dist_to_water_m": 920.0,
        "dist_to_forest_m": 2400,
        "zone_type": "Educational & Civic Utility",
        "ownership": "State Institutional Land Bank",
        "landmark_address": "Knowledge Corridor, Opp. PDEU Main Campus",
        "land_quality": "Grade-A (High-Bearing Alluvial)",
    },
    {
        "parcel_id": "GNR-TPS7-FP088",
        "latitude": 23.2350,
        "longitude": 72.6680,
        "area_sqm": 6800,
        "terrain_slope_pct": 0.5,
        "dist_to_main_road_m": 150.0,
        "road_name": "Sector 28 GIDC Access Road",
        "road_width_m": 28.0,
        "traffic_density": "Moderate (11,200 PCU/day)",
        "catchment_population_3km": 108200,
        "dist_to_water_m": 1100.0,
        "dist_to_forest_m": 850,
        "zone_type": "Civic & Green Belt Reserve",
        "ownership": "GUDA (Gandhinagar Urban Development Authority)",
        "landmark_address": "Sector 28 Green Belt Corridor, Near GIDC Estate",
        "land_quality": "Grade-A (Consolidated Loam)",
    },
]


def haversine_distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371000.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2.0) ** 2
        + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0) ** 2
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return round(R * c, 1)


def compute_facility_proximity(parcel: Dict[str, Any], facility_type: str) -> Dict[str, Any]:
    """Computes nearest competing/existing facility distance and service deficit metrics."""
    f_lower = facility_type.lower()
    lat, lng = parcel["latitude"], parcel["longitude"]

    if any(k in f_lower for k in ["hospital", "health", "clinic", "medical"]):
        dataset = EXISTING_HOSPITALS
        label = "Nearest Hospital"
    elif any(k in f_lower for k in ["park", "garden", "recreation", "green space"]):
        dataset = EXISTING_PARKS
        label = "Nearest Public Park"
    elif any(k in f_lower for k in ["solar", "energy", "renewable", "power"]):
        dataset = EXISTING_SUBSTATIONS
        label = "Nearest GETCO Grid Station"
    else:
        dataset = EXISTING_HOSPITALS
        label = "Nearest Civic Facility"

    nearest_name = "N/A"
    min_dist = float("inf")

    for item in dataset:
        d = haversine_distance_m(lat, lng, item["lat"], item["lng"])
        if d < min_dist:
            min_dist = d
            nearest_name = item["name"]

    # Calculate deficit/need status
    if min_dist > 2500:
        gap_status = "High Service Deficit (Unserved Zone)"
    elif min_dist > 1200:
        gap_status = "Moderate Service Gap"
    else:
        gap_status = "Adequately Served (High Proximity)"

    return {
        "nearest_facility_type": label,
        "nearest_facility_name": nearest_name,
        "nearest_facility_dist_m": round(min_dist, 1),
        "service_gap_status": gap_status,
    }


def calculate_dynamic_score(parcel: Dict[str, Any], criteria: Dict[str, Any], anchor_coord: Optional[Dict[str, float]]) -> float:
    min_area = criteria.get("min_area_sqm", 2000)
    facility = str(criteria.get("facility_type", "")).lower()

    # 1. Slope Score
    slope = parcel.get("terrain_slope_pct", 0.5)
    slope_score = max(0.0, 100.0 - (slope * 20.0))

    # 2. Road Proximity & Transit Corridor Capacity Score
    road_dist = parcel.get("dist_to_main_road_m", 100.0)
    road_width = parcel.get("road_width_m", 30.0)
    road_score = max(10.0, 100.0 - (road_dist * 0.1)) + (road_width / 45.0 * 10.0)
    road_score = min(100.0, road_score)

    # 3. Demographic Population Catchment Score
    pop_3km = parcel.get("catchment_population_3km", 100000)
    pop_score = min(100.0, (pop_3km / 168000.0) * 100.0)

    # 4. Service Gap Deficit Bonus (Higher score if located further from existing competitors)
    facility_dist = parcel.get("nearest_facility_dist_m", 1500.0)
    gap_score = min(100.0, 50.0 + (facility_dist / 3000.0) * 50.0)

    # 5. Area Satisfaction Score
    area = parcel.get("area_sqm", 4000)
    area_score = 100.0 if area >= min_area else max(10.0, (area / min_area) * 80.0)

    if anchor_coord:
        dist_to_anchor = haversine_distance_m(parcel["latitude"], parcel["longitude"], anchor_coord["lat"], anchor_coord["lng"])
        parcel["dist_to_landmark_m"] = dist_to_anchor
        proximity_score = max(5.0, 100.0 - (dist_to_anchor / 40.0))
        composite = (proximity_score * 0.40) + (pop_score * 0.20) + (gap_score * 0.15) + (road_score * 0.15) + (area_score * 0.10)
    elif "hospital" in facility:
        # Hospitals prioritize population density, emergency arterial road access, and service gap distance
        composite = (pop_score * 0.35) + (road_score * 0.30) + (gap_score * 0.20) + (area_score * 0.10) + (slope_score * 0.05)
    elif "park" in facility:
        # Parks prioritize flat terrain, unserved population zones, and safe distance from busy highway friction
        composite = (gap_score * 0.35) + (pop_score * 0.30) + (slope_score * 0.20) + (area_score * 0.15)
    else:
        composite = (slope_score * 0.25) + (road_score * 0.25) + (pop_score * 0.25) + (gap_score * 0.15) + (area_score * 0.10)

    return round(float(composite), 2)


def evaluate_parcels(criteria: Dict[str, Any]) -> List[Dict[str, Any]]:
    min_area = criteria.get("min_area_sqm", 0)
    limit = criteria.get("limit", 5)
    facility_type = criteria.get("facility_type", "Infrastructure Utility")
    raw_anchor = str(criteria.get("landmark_anchor", "")).lower().strip()

    anchor_data = None
    if raw_anchor:
        for k, v in KNOWN_LANDMARKS.items():
            if k in raw_anchor:
                anchor_data = v
                break

    candidates = [p.copy() for p in GANDHINAGAR_PARCELS]

    # Compute facility gap metrics first
    for p in candidates:
        gap_info = compute_facility_proximity(p, facility_type)
        p.update(gap_info)

    if min_area > 0:
        filtered = [p for p in candidates if p.get("area_sqm", 0) >= min_area]
        if filtered:
            candidates = filtered

    for p in candidates:
        p["score"] = calculate_dynamic_score(p, criteria, anchor_data)
        if anchor_data:
            p["landmark_anchor_name"] = anchor_data["name"]

    candidates.sort(key=lambda x: x["score"], reverse=True)
    return candidates[:limit]