import React, { useEffect, useState } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { Download, Trash2, ArrowLeft, RefreshCw, AlertCircle, ShieldAlert, Cpu, Layers, Clock, Eye, Sparkles, CheckCircle2 } from 'lucide-react';
import { api } from '../services/api';
import { ResponsiveContainer, BarChart, Bar, XAxis, YAxis, Tooltip, Cell } from 'recharts';

export const Results: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  const [analysis, setAnalysis] = useState<any | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [heatmapOpacity, setHeatmapOpacity] = useState<number>(0.6);
  const [isDeleting, setIsDeleting] = useState(false);

  useEffect(() => {
    if (id) {
      loadAnalysis(id);
    }
  }, [id]);

  const loadAnalysis = async (analysisId: string) => {
    try {
      setLoading(true);
      const data = await api.getAnalysisDetail(analysisId);
      setAnalysis(data);
    } catch (err: any) {
      setError(err.response?.data?.detail || "Could not load analysis details.");
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async () => {
    if (!id || !window.confirm("Are you sure you want to delete this research record? Associated image storage will be purged.")) return;
    try {
      setIsDeleting(true);
      await api.deleteAnalysis(id);
      navigate('/history');
    } catch (err: any) {
      alert("Failed to delete record: " + err.message);
      setIsDeleting(false);
    }
  };

  if (loading) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[50vh] space-y-4">
        <RefreshCw className="w-8 h-8 text-teal-400 animate-spin" />
        <p className="text-slate-400 text-sm">Loading AI inference results and Grad-CAM maps...</p>
      </div>
    );
  }

  if (error || !analysis) {
    return (
      <div className="max-w-xl mx-auto bg-slate-900 border border-slate-800 rounded-2xl p-8 text-center space-y-4">
        <AlertCircle className="w-12 h-12 text-red-400 mx-auto" />
        <h3 className="text-lg font-bold text-white">Analysis Record Not Found</h3>
        <p className="text-xs text-slate-400">{error || "The requested analysis ID does not exist in the database."}</p>
        <Link to="/analyze" className="inline-block px-5 py-2.5 rounded-xl bg-teal-500 text-slate-950 font-bold text-xs">
          Analyze a New Scan
        </Link>
      </div>
    );
  }

  const isSupported = analysis.is_supported;
  const probabilitiesObj = analysis.probabilities || {};
  const chartData = Object.entries(probabilitiesObj).map(([name, val]) => ({
    name,
    probability: Math.round((val as number) * 100),
    isTop: name === analysis.prediction
  }));

  const imageUrl = analysis.image_reference ? `/storage/${analysis.image_reference}` : null;
  const overlayUrl = analysis.explanation_reference || null;

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-16">
      {/* Back Link & Quick Actions */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
        <Link to="/analyze" className="inline-flex items-center gap-2 text-xs font-semibold text-slate-400 hover:text-white transition-colors">
          <ArrowLeft className="w-4 h-4" />
          <span>Back to Radiograph Upload</span>
        </Link>
        <div className="flex items-center gap-3">
          <a
            href={api.getReportPdfUrl(analysis.id)}
            target="_blank"
            rel="noreferrer"
            className="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-750 text-slate-200 border border-slate-700 text-xs font-semibold flex items-center gap-2 transition-all shadow-md"
          >
            <Download className="w-3.5 h-3.5 text-teal-400" />
            <span>Download Research PDF Report</span>
          </a>
          <button
            type="button"
            onClick={handleDelete}
            disabled={isDeleting}
            className="px-3.5 py-2 rounded-xl bg-red-950/40 hover:bg-red-900/60 text-red-300 border border-red-800/50 text-xs font-semibold flex items-center gap-1.5 transition-all"
          >
            <Trash2 className="w-3.5 h-3.5" />
            <span>Delete</span>
          </button>
        </div>
      </div>

      {/* Main Analysis Header Card */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-2xl relative overflow-hidden">
        <div className="flex flex-col md:flex-row items-start md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
          <div>
            <div className="flex items-center gap-2 mb-1">
              <span className="text-xs font-mono text-teal-400 bg-teal-950 px-2 py-0.5 rounded border border-teal-800">
                REF: {analysis.id.substring(0, 13)}
              </span>
              <span className="text-xs text-slate-400">
                {new Date(analysis.created_at).toLocaleString()}
              </span>
            </div>
            <h1 className="text-2xl font-extrabold text-white flex items-center gap-2">
              <span>{analysis.body_region} X-Ray Analysis</span>
              {isSupported ? (
                <span className="text-xs bg-teal-500/20 text-teal-300 border border-teal-500/40 px-2 py-0.5 rounded-full font-normal">
                  Classified & Routed
                </span>
              ) : (
                <span className="text-xs bg-amber-500/20 text-amber-300 border border-amber-500/40 px-2 py-0.5 rounded-full font-normal">
                  Unsupported Body Part
                </span>
              )}
            </h1>
          </div>

          <div className="flex items-center gap-6 text-xs text-slate-300">
            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-mono">Region Confidence</span>
              <span className="font-bold text-teal-300 text-sm">{(analysis.body_region_confidence * 100).toFixed(1)}%</span>
            </div>
            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-mono">Inference Time</span>
              <span className="font-bold text-white text-sm">{analysis.processing_time_ms} ms</span>
            </div>
            <div>
              <span className="text-slate-400 block text-[10px] uppercase font-mono">Model Architecture</span>
              <span className="font-bold text-slate-200 text-sm">{analysis.model_name || 'N/A'}</span>
            </div>
          </div>
        </div>

        {/* Unsupported Fallback Notice */}
        {!isSupported ? (
          <div className="mt-6 p-6 rounded-2xl bg-amber-950/40 border border-amber-800/60 space-y-3">
            <div className="flex items-center gap-2 text-amber-400 font-bold text-base">
              <AlertCircle className="w-5 h-5" />
              <span>Specialized Analysis Model Not Available</span>
            </div>
            <p className="text-sm text-slate-300 leading-relaxed">
              {analysis.unsupported_message || `${analysis.body_region} X-ray detected. A specialized model is not currently available in this research prototype. Please do not interpret this result as a medical diagnosis.`}
            </p>
            <div className="text-xs text-amber-300/80 pt-2 border-t border-amber-900/40">
              The MedScan AI router strictly refuses to guess or force unsupported anatomical views into an improper neural network.
            </div>
          </div>
        ) : (
          /* Supported Prediction Findings */
          <div className="mt-6 grid grid-cols-1 lg:grid-cols-12 gap-8">
            {/* Probability Breakdown Column */}
            <div className="lg:col-span-5 space-y-5">
              <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-5 space-y-3">
                <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider block">
                  Primary AI Model Prediction
                </span>
                <div className="flex items-baseline justify-between">
                  <span className="text-2xl font-black text-teal-300">{analysis.prediction}</span>
                  <span className="text-xl font-bold font-mono text-white">
                    {analysis.probability ? `${(analysis.probability * 100).toFixed(1)}%` : 'N/A'}
                  </span>
                </div>
                <div className="w-full bg-slate-800 rounded-full h-2 overflow-hidden">
                  <div
                    className="bg-gradient-to-r from-teal-500 to-cyan-400 h-full rounded-full"
                    style={{ width: `${(analysis.probability || 0.8) * 100}%` }}
                  />
                </div>
                <p className="text-[11px] text-slate-400">
                  Described as an algorithmic likelihood. Not clinical confirmation.
                </p>
              </div>

              {/* Probabilities Bar Chart */}
              {chartData.length > 0 && (
                <div className="bg-slate-950/70 border border-slate-800 rounded-xl p-5 space-y-3">
                  <h4 className="text-xs font-bold text-slate-300 uppercase tracking-wider">
                    Full Condition Probabilities Breakdown
                  </h4>
                  <div className="h-44 w-full">
                    <ResponsiveContainer width="100%" height="100%">
                      <BarChart data={chartData} layout="vertical" margin={{ left: 10, right: 20, top: 5, bottom: 5 }}>
                        <XAxis type="number" domain={[0, 100]} tick={{ fill: '#94a3b8', fontSize: 10 }} unit="%" />
                        <YAxis dataKey="name" type="category" width={110} tick={{ fill: '#cbd5e1', fontSize: 11 }} />
                        <Tooltip
                          contentStyle={{ backgroundColor: '#0f172a', borderColor: '#334155', borderRadius: '8px', fontSize: '11px' }}
                          formatter={(val: any) => [`${val}%`, 'Probability']}
                        />
                        <Bar dataKey="probability" radius={[0, 4, 4, 0]}>
                          {chartData.map((entry, index) => (
                            <Cell key={`cell-${index}`} fill={entry.isTop ? '#14b8a6' : '#334155'} />
                          ))}
                        </Bar>
                      </BarChart>
                    </ResponsiveContainer>
                  </div>
                </div>
              )}
            </div>

            {/* Visualizer & Grad-CAM Column */}
            <div className="lg:col-span-7 space-y-4">
              <div className="bg-slate-950/90 border border-slate-800 rounded-xl p-5 space-y-4">
                <div className="flex items-center justify-between">
                  <h4 className="text-xs font-bold text-slate-200 uppercase tracking-wider flex items-center gap-2">
                    <Eye className="w-4 h-4 text-teal-400" />
                    <span>Grad-CAM Explainability Attention Map</span>
                  </h4>
                  {overlayUrl && (
                    <div className="flex items-center gap-2 text-xs">
                      <span className="text-slate-400">Heatmap Opacity:</span>
                      <input
                        type="range"
                        min="0"
                        max="1"
                        step="0.05"
                        value={heatmapOpacity}
                        onChange={(e) => setHeatmapOpacity(parseFloat(e.target.value))}
                        className="w-24 accent-teal-400"
                      />
                      <span className="font-mono text-teal-300 text-[11px]">{(heatmapOpacity * 100).toFixed(0)}%</span>
                    </div>
                  )}
                </div>

                {/* Side-by-side or Stacked Viewer */}
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  {/* Original */}
                  <div className="space-y-1.5 text-center">
                    <span className="text-[11px] text-slate-400 font-mono">Original Radiograph</span>
                    <div className="h-60 bg-black rounded-xl overflow-hidden border border-slate-800 flex items-center justify-center">
                      {imageUrl ? (
                        <img src={imageUrl} alt="Original X-ray" className="w-full h-full object-contain" />
                      ) : (
                        <span className="text-xs text-slate-500">Image not cached</span>
                      )}
                    </div>
                  </div>

                  {/* Grad-CAM Overlay */}
                  <div className="space-y-1.5 text-center">
                    <span className="text-[11px] text-teal-400 font-mono">Neural Saliency Heatmap</span>
                    <div className="h-60 bg-black rounded-xl overflow-hidden border border-teal-900/60 flex items-center justify-center relative">
                      {overlayUrl ? (
                        <img
                          src={overlayUrl}
                          alt="Grad-CAM Overlay"
                          className="w-full h-full object-contain transition-opacity duration-150"
                          style={{ opacity: heatmapOpacity }}
                        />
                      ) : (
                        <span className="text-xs text-slate-500">Grad-CAM not available</span>
                      )}
                    </div>
                  </div>
                </div>

                {/* Saliency Disclaimer */}
                <div className="text-[11px] text-slate-400 bg-slate-900 p-2.5 rounded-lg border border-slate-800 flex items-center gap-2">
                  <Sparkles className="w-4 h-4 text-teal-400 shrink-0" />
                  <span>
                    <strong>AI explanation visualization — not a clinical localization.</strong> Heatmaps highlight convolutional feature activation areas guiding class probabilities.
                  </span>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>

      {/* Model Technical Specification Card */}
      <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-6 space-y-3">
        <h3 className="text-sm font-bold text-white flex items-center gap-2">
          <Cpu className="w-4 h-4 text-teal-400" />
          <span>Model Execution Card & Metadata</span>
        </h3>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 text-xs">
          <div className="bg-slate-950 p-3 rounded-xl border border-slate-800/80">
            <span className="text-slate-500 block font-mono text-[10px]">INFERENCE ENGINE</span>
            <span className="font-semibold text-slate-200">PyTorch / YOLOv8</span>
          </div>
          <div className="bg-slate-950 p-3 rounded-xl border border-slate-800/80">
            <span className="text-slate-500 block font-mono text-[10px]">PREPROCESSING</span>
            <span className="font-semibold text-slate-200">CLAHE + 224x224 Norm</span>
          </div>
          <div className="bg-slate-950 p-3 rounded-xl border border-slate-800/80">
            <span className="text-slate-500 block font-mono text-[10px]">EXPLAINABILITY</span>
            <span className="font-semibold text-slate-200">Grad-CAM (Layer 4)</span>
          </div>
          <div className="bg-slate-950 p-3 rounded-xl border border-slate-800/80">
            <span className="text-slate-500 block font-mono text-[10px]">DATASET BASIS</span>
            <span className="font-semibold text-slate-200">NIH / MURA / FracAtlas</span>
          </div>
        </div>
      </div>
    </div>
  );
};
