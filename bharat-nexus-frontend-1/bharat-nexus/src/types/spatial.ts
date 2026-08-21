export interface ParcelData {
  parcel_id: string;
  latitude: number;
  longitude: number;
  area_sqm: number;
  terrain_slope_pct: number;
  dist_to_main_road_m: number;
  dist_to_water_m: number;
  dist_to_forest_m?: number;
  zone_type: string;
  ownership: string;
  landmark_address: string;
  land_quality?: string;
  score: number;
  road_name?: string;
  road_width_m?: number;
  traffic_density?: string;
  catchment_population_3km?: number;
  dist_to_landmark_m?: number;
  landmark_anchor_name?: string;
  nearest_facility_type?: string;
  nearest_facility_name?: string;
  nearest_facility_dist_m?: number;
  service_gap_status?: string;
}

export interface ExtractedCriteria {
  facility_type?: string;
  facility_category?: string;
  target_city?: string;
  min_area_sqm?: number;
  landmark_anchor?: string | null;
  limit?: number;
}

export interface QueryResponse {
  status: string;
  extracted_criteria: ExtractedCriteria;
  relaxation_notice?: string | null;
  recommended_parcels: ParcelData[];
}

export interface VerificationResult {
  parcel_id: string;
  is_approved_for_facility: boolean;
  chain_revisions_checked: number;
  current_zoning: string;
  current_ownership: string;
  environmental_noc: boolean;
  chain_integrity_passed: boolean;
  audit_log: string[];
}

export interface DatasetItem {
  id: string;
  name: string;
  category: string;
  description: string;
  layerType: string;
  visible?: boolean;
}

export const DATASET_CATALOG: DatasetItem[] = [
  {
    id: "landuse",
    name: "Land Use & Land Cover",
    category: "Environment",
    description: "Multi-temporal satellite classified land patterns",
    layerType: "raster",
    visible: true,
  },
  {
    id: "groundwater",
    name: "Groundwater Recharge Zones",
    category: "Hydrology",
    description: "Hydro-geological spatial assessment layers",
    layerType: "vector",
    visible: false,
  },
  {
    id: "roads",
    name: "PMGSY Rural Road Network",
    category: "Infrastructure",
    description: "Classified connectivity and transit routes",
    layerType: "vector",
    visible: true,
  },
  {
    id: "soil",
    name: "Soil Fertility & Texture",
    category: "Agriculture",
    description: "ICAR soil health spatial dataset",
    layerType: "raster",
    visible: false,
  },
];