import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { History as HistoryIcon, Download, Trash2, Eye, Filter, RefreshCw, AlertCircle, FileText, CheckCircle2 } from 'lucide-react';
import { api } from '../services/api';
import { AnalysisSummary } from '../types';

export const History: React.FC = () => {
  const [history, setHistory] = useState<AnalysisSummary[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedRegionFilter, setSelectedRegionFilter] = useState<string>('ALL');

  useEffect(() => {
    loadHistory();
  }, [selectedRegionFilter]);

  const loadHistory = async () => {
    try {
      setLoading(true);
      const regionParam = selectedRegionFilter === 'ALL' ? undefined : selectedRegionFilter;
      const data = await api.getHistory(regionParam);
      setHistory(data);
    } catch (err) {
      console.error("Failed to load history:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (id: string) => {
    if (!window.confirm("Purge this analysis record and image cache?")) return;
    try {
      await api.deleteAnalysis(id);
      setHistory(prev => prev.filter(item => item.id !== id));
    } catch (err: any) {
      alert("Error deleting record: " + err.message);
    }
  };

  const regions = [
    'ALL', 'CHEST', 'HAND', 'WRIST', 'ELBOW', 'SHOULDER', 'KNEE', 'ANKLE', 'FOOT', 'HIP', 'SPINE', 'PELVIS'
  ];

  return (
    <div className="max-w-6xl mx-auto space-y-6 pb-16">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <div>
          <h1 className="text-2xl font-bold text-white flex items-center gap-2">
            <HistoryIcon className="w-6 h-6 text-teal-400" />
            <span>Analysis History & Audit Log</span>
          </h1>
          <p className="text-xs text-slate-400">
            Chronological log of evaluated medical radiographs with data minimization controls.
          </p>
        </div>

        <Link
          to="/analyze"
          className="px-4 py-2 rounded-xl bg-teal-500 hover:bg-teal-400 text-slate-950 font-bold text-xs shadow-lg shadow-teal-500/20"
        >
          New Analysis
        </Link>
      </div>

      {/* Filter Bar */}
      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-4 flex flex-wrap items-center gap-2">
        <span className="text-xs font-semibold text-slate-400 flex items-center gap-1.5 mr-2">
          <Filter className="w-3.5 h-3.5 text-teal-400" />
          Filter by Region:
        </span>
        {regions.map((reg) => (
          <button
            key={reg}
            type="button"
            onClick={() => setSelectedRegionFilter(reg)}
            className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all ${
              selectedRegionFilter === reg
                ? 'bg-teal-500 text-slate-950 font-bold'
                : 'bg-slate-800 text-slate-300 hover:bg-slate-750'
            }`}
          >
            {reg}
          </button>
        ))}
      </div>

      {/* Table / List */}
      {loading ? (
        <div className="flex items-center justify-center py-20">
          <RefreshCw className="w-7 h-7 text-teal-400 animate-spin" />
        </div>
      ) : history.length === 0 ? (
        <div className="bg-slate-900/40 border border-slate-800 rounded-2xl p-12 text-center space-y-3">
          <FileText className="w-10 h-10 text-slate-600 mx-auto" />
          <h3 className="text-base font-semibold text-slate-300">No Analysis Records Found</h3>
          <p className="text-xs text-slate-500 max-w-sm mx-auto">
            {selectedRegionFilter !== 'ALL'
              ? `No analyses recorded for region ${selectedRegionFilter}.`
              : "Upload and analyze an X-ray to start logging research findings."}
          </p>
        </div>
      ) : (
        <div className="bg-slate-900/80 border border-slate-800 rounded-2xl overflow-hidden shadow-xl">
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs text-slate-300">
              <thead className="bg-slate-950/80 text-slate-400 uppercase font-mono text-[10px] tracking-wider border-b border-slate-800">
                <tr>
                  <th className="px-5 py-3.5">Date & Time</th>
                  <th className="px-5 py-3.5">Body Region</th>
                  <th className="px-5 py-3.5">Model & Version</th>
                  <th className="px-5 py-3.5">AI Prediction</th>
                  <th className="px-5 py-3.5">Probability</th>
                  <th className="px-5 py-3.5">Latency</th>
                  <th className="px-5 py-3.5 text-right">Actions</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-slate-800/60">
                {history.map((item) => (
                  <tr key={item.id} className="hover:bg-slate-850/50 transition-colors">
                    <td className="px-5 py-4 font-mono text-[11px] text-slate-400">
                      {new Date(item.created_at).toLocaleString()}
                    </td>
                    <td className="px-5 py-4">
                      <div className="flex items-center gap-1.5 font-bold text-white">
                        <span>{item.body_region}</span>
                        <span className="text-[10px] text-teal-400 font-mono">({(item.body_region_confidence * 100).toFixed(0)}%)</span>
                      </div>
                    </td>
                    <td className="px-5 py-4 font-mono text-[11px] text-slate-400">
                      {item.model_name ? `${item.model_name} (${item.model_version})` : 'N/A'}
                    </td>
                    <td className="px-5 py-4">
                      {item.is_supported ? (
                        <span className="px-2.5 py-1 rounded-full bg-teal-950 text-teal-300 border border-teal-800/80 font-semibold">
                          {item.prediction || 'Evaluated'}
                        </span>
                      ) : (
                        <span className="px-2.5 py-1 rounded-full bg-amber-950 text-amber-300 border border-amber-800/80 font-medium">
                          Unsupported
                        </span>
                      )}
                    </td>
                    <td className="px-5 py-4 font-mono font-bold text-white">
                      {item.probability ? `${(item.probability * 100).toFixed(1)}%` : '—'}
                    </td>
                    <td className="px-5 py-4 font-mono text-slate-400">
                      {item.processing_time_ms} ms
                    </td>
                    <td className="px-5 py-4 text-right">
                      <div className="flex items-center justify-end gap-2">
                        <Link
                          to={`/results/${item.id}`}
                          className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-slate-200"
                          title="View Full Results"
                        >
                          <Eye className="w-3.5 h-3.5 text-teal-400" />
                        </Link>
                        <a
                          href={api.getReportPdfUrl(item.id)}
                          target="_blank"
                          rel="noreferrer"
                          className="p-1.5 rounded-lg bg-slate-800 hover:bg-slate-750 text-slate-200"
                          title="Export PDF"
                        >
                          <Download className="w-3.5 h-3.5 text-cyan-400" />
                        </a>
                        <button
                          type="button"
                          onClick={() => handleDelete(item.id)}
                          className="p-1.5 rounded-lg bg-red-950/40 hover:bg-red-900 text-red-300"
                          title="Delete"
                        >
                          <Trash2 className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
};
