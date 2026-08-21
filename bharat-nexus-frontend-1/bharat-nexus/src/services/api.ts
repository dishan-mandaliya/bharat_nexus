import type {
  QueryResponse,
  VerificationResult,
  ParcelData,
  ExtractedCriteria,
} from '../types/spatial.ts';

const API_BASE = 'http://127.0.0.1:8000';

// ---------------------------------------------------------------------------
// History Types
// ---------------------------------------------------------------------------
export interface HistoryItem {
  id: number;
  query_text: string;
  facility_type: string;
  target_city: string;
  min_area_sqm: number;
  result_count: number;
  top_parcel_id: string;
  top_score: number;
  extracted_criteria: ExtractedCriteria;
  recommended_parcels: ParcelData[];
  created_at: string;
}

// ---------------------------------------------------------------------------
// 1. Spatial Search & Natural Language Query Service
// ---------------------------------------------------------------------------
export async function searchLocations(query: string): Promise<QueryResponse> {
  const res = await fetch(`${API_BASE}/api/find-locations`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query }),
  });

  if (!res.ok) {
    const errData = await res.json().catch(() => ({}));
    throw new Error(errData.detail || `Spatial search failed (${res.status})`);
  }

  return res.json();
}

// ---------------------------------------------------------------------------
// 2. Blockchain Cadastral Audit Chain Verification
// ---------------------------------------------------------------------------
export async function verifyParcelChain(
  parcelId: string,
  facilityType: string = 'Infrastructure'
): Promise<VerificationResult> {
  const encodedId = encodeURIComponent(parcelId);
  const encodedType = encodeURIComponent(facilityType);

  const res = await fetch(
    `${API_BASE}/api/verify-chain/${encodedId}?facility_type=${encodedType}`
  );

  if (!res.ok) {
    const errData = await res.json().catch(() => ({}));
    throw new Error(errData.detail || `Chain verification failed (${res.status})`);
  }

  return res.json();
}

// ---------------------------------------------------------------------------
// 3. Cadastral Clearance Dossier PDF Export
// ---------------------------------------------------------------------------
export async function downloadClearancePdf(
  parcel: ParcelData,
  criteria: ExtractedCriteria
): Promise<void> {
  try {
    const res = await fetch(`${API_BASE}/api/generate-clearance-pdf`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ parcel_data: parcel, criteria }),
    });

    if (!res.ok) {
      const errJson = await res.json().catch(() => ({ detail: 'Unknown error' }));
      throw new Error(errJson.detail || `PDF export failed with status ${res.status}`);
    }

    const blob = await res.blob();
    if (blob.size === 0) {
      throw new Error('Received empty PDF document stream from server');
    }

    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `BharatNexus_Clearance_${parcel.parcel_id}.pdf`;
    document.body.appendChild(a);
    a.click();
    a.remove();
    window.URL.revokeObjectURL(url);
  } catch (err) {
    console.error('PDF Generation Error:', err);
    alert('PDF Download Error: ' + (err as Error).message);
  }
}

// ---------------------------------------------------------------------------
// 4. Spatial Evaluation History Services
// ---------------------------------------------------------------------------
export async function fetchSearchHistory(): Promise<HistoryItem[]> {
  try {
    const res = await fetch(`${API_BASE}/api/history`);
    if (!res.ok) return [];
    const data = await res.json();
    return data.history || [];
  } catch (err) {
    console.error('Failed to load search history:', err);
    return [];
  }
}

export async function deleteHistoryItem(id: number): Promise<void> {
  try {
    await fetch(`${API_BASE}/api/history/${id}`, {
      method: 'DELETE',
    });
  } catch (err) {
    console.error('Failed to delete history record:', err);
  }
}

export async function clearAllHistory(): Promise<void> {
  try {
    await fetch(`${API_BASE}/api/history`, {
      method: 'DELETE',
    });
  } catch (err) {
    console.error('Failed to clear history repository:', err);
  }
}