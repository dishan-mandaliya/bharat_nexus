import { useState } from 'react';
import { Loader2, X, Sparkles, AlertCircle, ArrowRight } from 'lucide-react';
import { searchLocations } from '../services/api.ts';
import type { QueryResponse } from '../types/spatial.ts';

interface SearchOverlayProps {
  isOpen: boolean;
  onClose: () => void;
  onResultsFound: (data: QueryResponse) => void;
}

export function SearchOverlay({ isOpen, onClose, onResultsFound }: SearchOverlayProps) {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  if (!isOpen) return null;

  const handleSubmit = async (e?: React.FormEvent) => {
    if (e) e.preventDefault();
    if (!query.trim()) return;

    setLoading(true);
    setError(null);

    try {
      const response = await searchLocations(query.trim());
      onResultsFound(response);
      onClose();
    } catch (err) {
      setError((err as Error).message || 'Failed to evaluate spatial query.');
    } finally {
      setLoading(false);
    }
  };

  const runSample = (sample: string) => {
    setQuery(sample);
  };

  return (
    <div className="fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4 transition-all duration-300">
      <div className="bg-slate-900/90 border border-slate-700/60 rounded-3xl w-full max-w-2xl shadow-2xl shadow-emerald-950/40 overflow-hidden transform transition-all">
        
        {/* Search Bar Header */}
        <form onSubmit={handleSubmit} className="p-5 border-b border-slate-800 flex items-center gap-4 bg-slate-950/40">
          <div className="p-2.5 rounded-2xl bg-emerald-500/10 border border-emerald-500/20 text-emerald-400">
            <Sparkles className="w-5 h-5" />
          </div>
          <input
            type="text"
            autoFocus
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search..."
            className="w-full bg-transparent text-base text-slate-100 placeholder-slate-500 focus:outline-none font-medium"
          />
          {loading ? (
            <Loader2 className="w-5 h-5 text-emerald-400 animate-spin shrink-0" />
          ) : (
            <button
              type="button"
              onClick={onClose}
              className="p-1.5 rounded-xl hover:bg-slate-800 text-slate-400 hover:text-slate-200 transition"
            >
              <X className="w-5 h-5" />
            </button>
          )}
        </form>

        {/* Quick Query Templates */}
        <div className="p-6 space-y-4">
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold uppercase tracking-wider text-slate-400">Domain Presets</span>
            <span className="text-[11px] text-emerald-400 font-mono">Dynamic Multi-Criteria Analysis</span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-2.5">
            {[
              {
                title: '🏥 Hospital / Civic',
                query: 'Find 3 hospital sites in Gandhinagar near primary roads with min 5000 sqm',
              },
              {
                title: '🌊 Micro-Hydro Plant',
                query: 'Find micro hydro plant sites along Sabarmati river in Gandhinagar',
              },
              {
                title: '☀️ Solar PV Farm',
                query: 'Find solar power land in Gandhinagar with min 15000 sqm',
              },
            ].map((preset, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => runSample(preset.query)}
                className="p-3 text-left rounded-2xl bg-slate-950/60 hover:bg-slate-800/80 border border-slate-800/80 hover:border-emerald-500/40 transition-all duration-200 group"
              >
                <div className="text-xs font-bold text-slate-200 mb-1">{preset.title}</div>
                <div className="text-[11px] text-slate-400 line-clamp-2 leading-relaxed group-hover:text-slate-300">
                  {preset.query}
                </div>
              </button>
            ))}
          </div>

          {error && (
            <div className="p-3 bg-rose-500/10 border border-rose-500/20 rounded-xl flex items-center gap-2 text-xs text-rose-300">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          <div className="pt-2 flex justify-end">
            <button
              type="button"
              onClick={() => handleSubmit()}
              disabled={loading || !query.trim()}
              className="flex items-center gap-2 bg-gradient-to-r from-emerald-500 to-teal-600 hover:from-emerald-400 hover:to-teal-500 disabled:opacity-50 text-slate-950 font-bold text-xs px-6 py-3 rounded-2xl transition-all shadow-lg shadow-emerald-500/20 hover:scale-102"
            >
              <span>{loading ? 'Evaluating Model Constraints...' : 'Execute Spatial Evaluation'}</span>
              <ArrowRight className="w-4 h-4" />
            </button>
          </div>
        </div>

      </div>
    </div>
  );
}

export default SearchOverlay;