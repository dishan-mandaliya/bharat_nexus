import { useEffect, useState } from 'react';
import {
  History,
  X,
  Trash2,
  Clock,
  MapPin,
  ChevronRight,
  Sparkles,
} from 'lucide-react';
import {
  fetchSearchHistory,
  deleteHistoryItem,
  clearAllHistory,
  type HistoryItem,
} from '../services/api.ts';
import type { QueryResponse } from '../types/spatial.ts';

interface HistoryDrawerProps {
  isOpen: boolean;
  onClose: () => void;
  onRestoreSearch: (data: QueryResponse) => void;
}

export function HistoryDrawer({
  isOpen,
  onClose,
  onRestoreSearch,
}: HistoryDrawerProps) {
  const [history, setHistory] = useState<HistoryItem[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (isOpen) {
      loadHistory();
    }
  }, [isOpen]);

  const loadHistory = async () => {
    setLoading(true);
    try {
      const data = await fetchSearchHistory();
      setHistory(data);
    } catch (err) {
      console.error('Failed to load history:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: number, e: React.MouseEvent) => {
    e.stopPropagation();
    await deleteHistoryItem(id);
    setHistory((prev) => prev.filter((item) => item.id !== id));
  };

  const handleClearAll = async () => {
    await clearAllHistory();
    setHistory([]);
  };

  const handleSelect = (item: HistoryItem) => {
    onRestoreSearch({
      status: 'success',
      extracted_criteria: item.extracted_criteria,
      recommended_parcels: item.recommended_parcels,
      relaxation_notice: (item as any).relaxation_notice ?? null,
    });
    onClose();
  };

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-[500] bg-slate-900/40 dark:bg-slate-950/70 backdrop-blur-sm flex justify-end transition-all">
      <div className="w-full max-w-md bg-white dark:bg-slate-900 border-l border-slate-200 dark:border-slate-800 h-full flex flex-col shadow-2xl animate-in slide-in-from-right duration-300">
        {/* Header */}
        <div className="p-5 border-b border-slate-200 dark:border-slate-800 flex items-center justify-between">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-xl bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center">
              <History className="w-4 h-4 text-emerald-500 dark:text-emerald-400" />
            </div>
            <div>
              <h3 className="text-sm font-bold text-slate-800 dark:text-slate-200">
                Evaluation History
              </h3>
              <p className="text-[11px] text-slate-500 dark:text-slate-400">
                Past queries and evaluated parcels
              </p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            {history.length > 0 && (
              <button
                onClick={handleClearAll}
                className="text-[11px] font-medium text-rose-500 hover:text-rose-600 dark:text-rose-400 dark:hover:text-rose-300 flex items-center gap-1 px-2.5 py-1.5 rounded-lg hover:bg-rose-500/10 transition"
              >
                <Trash2 className="w-3.5 h-3.5" />
                <span>Clear All</span>
              </button>
            )}
            <button
              onClick={onClose}
              className="p-1.5 rounded-xl hover:bg-slate-100 dark:hover:bg-slate-800 text-slate-400 hover:text-slate-600 dark:hover:text-slate-200 transition"
            >
              <X className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* History List */}
        <div className="flex-1 overflow-y-auto p-4 space-y-3">
          {loading ? (
            <div className="flex flex-col items-center justify-center h-48 text-slate-400 gap-2 text-xs">
              <div className="w-6 h-6 border-2 border-emerald-500 border-t-transparent rounded-full animate-spin" />
              <span>Loading query history...</span>
            </div>
          ) : history.length === 0 ? (
            <div className="flex flex-col items-center justify-center h-64 text-center text-slate-400 px-6">
              <div className="w-12 h-12 rounded-2xl bg-slate-100 dark:bg-slate-800 flex items-center justify-center mb-3">
                <Sparkles className="w-6 h-6 text-slate-400" />
              </div>
              <p className="text-xs font-semibold text-slate-600 dark:text-slate-300">
                No recent searches found
              </p>
              <p className="text-[11px] text-slate-400 mt-1">
                Run spatial queries in the AI Search engine to log analysis history.
              </p>
            </div>
          ) : (
            history.map((item) => (
              <div
                key={item.id}
                onClick={() => handleSelect(item)}
                className="group relative p-3.5 rounded-2xl bg-slate-50 dark:bg-slate-950/70 border border-slate-200 dark:border-slate-800/80 hover:border-emerald-500/50 dark:hover:border-emerald-500/40 hover:bg-white dark:hover:bg-slate-900 transition-all cursor-pointer shadow-sm hover:shadow-md space-y-2.5"
              >
                {/* Query Header */}
                <div className="flex items-start justify-between gap-2">
                  <span className="text-xs font-bold text-slate-800 dark:text-slate-200 line-clamp-1 group-hover:text-emerald-600 dark:group-hover:text-emerald-400 transition">
                    &ldquo;{item.query_text}&rdquo;
                  </span>
                  <button
                    onClick={(e) => handleDelete(item.id, e)}
                    className="opacity-0 group-hover:opacity-100 p-1 text-slate-400 hover:text-rose-500 rounded-lg hover:bg-rose-500/10 transition"
                    title="Delete record"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>

                {/* Metadata Badges */}
                <div className="flex flex-wrap items-center gap-1.5 text-[10px]">
                  <span className="px-2 py-0.5 rounded-md bg-emerald-500/10 text-emerald-600 dark:text-emerald-400 border border-emerald-500/20 font-medium">
                    {item.facility_type || 'Infrastructure'}
                  </span>
                  <span className="px-2 py-0.5 rounded-md bg-slate-200/70 dark:bg-slate-800 text-slate-600 dark:text-slate-300 font-mono">
                    {item.result_count} plot{item.result_count === 1 ? '' : 's'}
                  </span>
                  {item.top_score && (
                    <span className="px-2 py-0.5 rounded-md bg-teal-500/10 text-teal-600 dark:text-teal-400 font-mono font-semibold">
                      Top: {item.top_score}
                    </span>
                  )}
                </div>

                {/* Location / Anchor */}
                <div className="flex items-center justify-between text-[11px] text-slate-500 dark:text-slate-400 pt-1 border-t border-slate-200/60 dark:border-slate-800/60">
                  <div className="flex items-center gap-1">
                    <MapPin className="w-3 h-3 text-slate-400" />
                    <span>{item.target_city || 'Gandhinagar'}</span>
                    {item.top_parcel_id && (
                      <span className="font-mono text-[10px] text-slate-400">
                        • {item.top_parcel_id}
                      </span>
                    )}
                  </div>
                  <div className="flex items-center gap-1 text-[10px] text-slate-400">
                    <Clock className="w-3 h-3" />
                    <span>{item.created_at?.split(' ')[1]?.slice(0, 5) || 'Recent'}</span>
                    <ChevronRight className="w-3 h-3 group-hover:translate-x-0.5 transition-transform" />
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}