import { useEffect, useRef, useState } from 'react';
import L from 'leaflet';
import type { ParcelData, ExtractedCriteria } from '../types/spatial.ts';

const LANDMARK_PINS: Record<string, { name: string; lat: number; lng: number }> = {
  iar: { name: 'Institute of Advanced Research (IAR)', lat: 23.2185, lng: 72.6734 },
  'institute of advanced research': { name: 'Institute of Advanced Research (IAR)', lat: 23.2185, lng: 72.6734 },
  infocity: { name: 'Infocity IT Park Hub', lat: 23.1895, lng: 72.6284 },
  'mahatma mandir': { name: 'Mahatma Mandir Convention Centre', lat: 23.2285, lng: 72.6592 },
  pdpu: { name: 'PDEU / PDPU University Campus', lat: 23.1558, lng: 72.6669 },
  pdeu: { name: 'PDEU / PDPU University Campus', lat: 23.1558, lng: 72.6669 },
  'gift city': { name: 'GIFT City Financial Zone', lat: 23.1610, lng: 72.6840 },
  'capital railway station': { name: 'Gandhinagar Capital Station', lat: 23.2270, lng: 72.6390 },
  'central vista': { name: 'Central Vista Promenade Sector 11', lat: 23.2050, lng: 72.6450 },
};

interface MapWorkspaceProps {
  parcels: ParcelData[];
  selectedParcel: ParcelData | null;
  criteria?: ExtractedCriteria;
  onSelectParcel: (parcel: ParcelData) => void;
}

export default function MapWorkspace({
  parcels,
  selectedParcel,
  criteria,
  onSelectParcel,
}: MapWorkspaceProps) {
  const mapContainerRef = useRef<HTMLDivElement | null>(null);
  const mapInstanceRef = useRef<L.Map | null>(null);
  const parcelLayerGroupRef = useRef<L.LayerGroup | null>(null);
  const landmarkMarkerRef = useRef<L.Marker | null>(null);

  const [activeBaseLayer, setActiveBaseLayer] = useState<'street' | 'satellite' | 'dark'>('street');
  const baseTileLayerRef = useRef<L.TileLayer | null>(null);

  // 1. Initialize Map
  useEffect(() => {
    if (!mapContainerRef.current || mapInstanceRef.current) return;

    const map = L.map(mapContainerRef.current, {
      center: [23.2185, 72.6550],
      zoom: 13,
      zoomControl: false,
    });

    const streetLayer = L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; OpenStreetMap contributors',
      maxZoom: 19,
    }).addTo(map);

    baseTileLayerRef.current = streetLayer;
    parcelLayerGroupRef.current = L.layerGroup().addTo(map);
    mapInstanceRef.current = map;

    L.control.zoom({ position: 'bottomright' }).addTo(map);

    // Static Sabarmati Buffer Zone
    const sabarmatiBuffer = L.polygon(
      [
        [23.250, 72.665],
        [23.220, 72.655],
        [23.180, 72.650],
        [23.180, 72.662],
        [23.220, 72.670],
        [23.250, 72.678],
      ],
      { color: '#0284c7', fillColor: '#38bdf8', fillOpacity: 0.15, weight: 2, dashArray: '5, 5' }
    ).addTo(map);
    sabarmatiBuffer.bindTooltip('Sabarmati Riparian Buffer (50m)', { sticky: true });

    return () => {
      map.remove();
      mapInstanceRef.current = null;
    };
  }, []);

  // 2. Base Tile Switching
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !baseTileLayerRef.current) return;

    map.removeLayer(baseTileLayerRef.current);

    let newUrl = 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png';
    if (activeBaseLayer === 'satellite') {
      newUrl = 'https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}';
    } else if (activeBaseLayer === 'dark') {
      newUrl = 'https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png';
    }

    const newLayer = L.tileLayer(newUrl, { maxZoom: 19 }).addTo(map);
    baseTileLayerRef.current = newLayer;
  }, [activeBaseLayer]);

  // 3. Landmark Anchor Marker
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map) return;

    if (landmarkMarkerRef.current) {
      landmarkMarkerRef.current.remove();
      landmarkMarkerRef.current = null;
    }

    const rawKey = criteria?.landmark_anchor?.toLowerCase().trim();
    if (!rawKey) return;

    const landmarkInfo =
      LANDMARK_PINS[rawKey] ||
      Object.entries(LANDMARK_PINS).find(([k]) => rawKey.includes(k) || k.includes(rawKey))?.[1];

    if (landmarkInfo) {
      const landmarkIcon = L.divIcon({
        className: 'custom-landmark-pin',
        html: `
          <div class="flex flex-col items-center -translate-x-1/2 -translate-y-full pointer-events-none">
            <div class="bg-indigo-600 text-white font-bold text-[11px] px-3 py-1.5 rounded-xl shadow-2xl border-2 border-white flex items-center gap-1.5 whitespace-nowrap animate-bounce">
              <span>🏛️</span>
              <span>${landmarkInfo.name}</span>
            </div>
            <div class="w-3 h-3 bg-indigo-600 rotate-45 -mt-1.5 border-r-2 border-b-2 border-white"></div>
          </div>
        `,
        iconSize: [0, 0],
      });

      const marker = L.marker([landmarkInfo.lat, landmarkInfo.lng], { icon: landmarkIcon })
        .addTo(map)
        .bindPopup(`<b>${landmarkInfo.name}</b><br/>Primary Landmark Reference Anchor`);

      landmarkMarkerRef.current = marker;
    }
  }, [criteria]);

  // 4. Render High-Impact Animated Radar Markers
  useEffect(() => {
    const group = parcelLayerGroupRef.current;
    const map = mapInstanceRef.current;
    if (!group || !map) return;

    group.clearLayers();

    if (parcels.length === 0) return;

    const latLngBounds: L.LatLngBounds = L.latLngBounds([]);

    parcels.forEach((p, index) => {
      const isSelected = selectedParcel?.parcel_id === p.parcel_id;
      const rank = index + 1;
      const latLng = L.latLng(p.latitude, p.longitude);
      latLngBounds.extend(latLng);

      const customIcon = L.divIcon({
        className: 'radar-spot-marker',
        html: `
          <div class="relative flex items-center justify-center -translate-x-1/2 -translate-y-1/2 cursor-pointer group">
            <!-- Pulsing Concentric Ripple Wave 1 -->
            <div class="absolute w-12 h-12 rounded-full ${
              isSelected ? 'bg-emerald-500/40 border-2 border-emerald-400' : 'bg-teal-500/20'
            } animate-ping"></div>

            <!-- Pulsing Concentric Ripple Wave 2 -->
            <div class="absolute w-8 h-8 rounded-full ${
              isSelected ? 'bg-emerald-400/50' : 'bg-emerald-500/25'
            } animate-pulse"></div>

            <!-- Central Beacon Core -->
            <div class="relative w-8 h-8 rounded-full ${
              isSelected
                ? 'bg-gradient-to-tr from-emerald-500 to-teal-300 border-2 border-white shadow-[0_0_20px_#10b981] scale-110'
                : 'bg-emerald-600/90 border-2 border-emerald-200 shadow-md'
            } flex items-center justify-center text-white font-extrabold text-xs transition-transform duration-300 group-hover:scale-125">
              ${rank}
            </div>

            <!-- Floating Label for Selected Parcel -->
            ${
              isSelected
                ? `<div class="absolute -top-9 left-1/2 -translate-x-1/2 bg-slate-900/95 text-emerald-400 text-[10px] font-mono font-bold px-2.5 py-1 rounded-lg border border-emerald-500/60 shadow-xl whitespace-nowrap z-30 pointer-events-none flex items-center gap-1">
                     <span class="w-1.5 h-1.5 rounded-full bg-emerald-400 animate-ping"></span>
                     <span>${p.parcel_id} (${p.score})</span>
                   </div>`
                : ''
            }
          </div>
        `,
        iconSize: [0, 0],
      });

      const marker = L.marker([p.latitude, p.longitude], { icon: customIcon });

      marker.bindTooltip(
        `
        <div style="font-family: sans-serif; padding: 2px;">
          <div style="font-weight: 800; color: #059669;">Rank #${rank}: ${p.parcel_id}</div>
          <div style="font-size: 11px; color: #475569;">MCDA Index: <b>${p.score}/100</b></div>
          <div style="font-size: 11px; color: #475569;">Area: <b>${p.area_sqm.toLocaleString()} sqm</b></div>
        </div>
        `,
        { sticky: true, direction: 'top', offset: [0, -20] }
      );

      marker.on('click', () => onSelectParcel(p));
      marker.addTo(group);
    });

    // Auto-fit bounds on initial search load so all spots are in view
    if (latLngBounds.isValid()) {
      map.fitBounds(latLngBounds, { padding: [70, 70], maxZoom: 15, animate: true });
    }
  }, [parcels, selectedParcel, onSelectParcel]);

  // 5. Relocate & Fly to Selected Parcel on Click
  useEffect(() => {
    const map = mapInstanceRef.current;
    if (!map || !selectedParcel) return;

    map.flyTo([selectedParcel.latitude, selectedParcel.longitude], 15.5, {
      animate: true,
      duration: 1.0,
    });
  }, [selectedParcel]);

  return (
    <div className="relative w-full h-full">
      <div ref={mapContainerRef} className="w-full h-full z-10" />

      {/* Map Tile Switcher */}
      <div className="absolute top-4 right-4 z-[400] flex bg-white/90 dark:bg-slate-900/90 backdrop-blur-md rounded-2xl border border-slate-200 dark:border-slate-800 p-1 shadow-xl">
        <button
          onClick={() => setActiveBaseLayer('street')}
          className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition ${
            activeBaseLayer === 'street'
              ? 'bg-emerald-500 text-slate-950 shadow-md font-bold'
              : 'text-slate-600 dark:text-slate-400 hover:text-slate-900'
          }`}
        >
          Street + Labels
        </button>
        <button
          onClick={() => setActiveBaseLayer('satellite')}
          className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition ${
            activeBaseLayer === 'satellite'
              ? 'bg-emerald-500 text-slate-950 shadow-md font-bold'
              : 'text-slate-600 dark:text-slate-400 hover:text-slate-900'
          }`}
        >
          Satellite
        </button>
        <button
          onClick={() => setActiveBaseLayer('dark')}
          className={`px-3 py-1.5 rounded-xl text-xs font-semibold transition ${
            activeBaseLayer === 'dark'
              ? 'bg-emerald-500 text-slate-950 shadow-md font-bold'
              : 'text-slate-600 dark:text-slate-400 hover:text-slate-900'
          }`}
        >
          Vector Dark
        </button>
      </div>
    </div>
  );
}