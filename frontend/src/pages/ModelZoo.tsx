import React, { useEffect, useState } from 'react';
import { Layers, Cpu, Database, AlertCircle, CheckCircle2, ShieldAlert, Sparkles, RefreshCw } from 'lucide-react';
import { api } from '../services/api';
import { ModelCard } from '../types';

export const ModelZoo: React.FC = () => {
  const [models, setModels] = useState<ModelCard[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadModelCards();
  }, []);

  const loadModelCards = async () => {
    try {
      const data = await api.getModels();
      setModels(data);
    } catch (err) {
      console.error("Error loading model cards:", err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-16">
      {/* Header */}
      <div className="space-y-2">
        <div className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-teal-500/10 text-teal-300 text-xs font-mono">
          <Sparkles className="w-3.5 h-3.5" />
          <span>MLOps Registry & Model Cards</span>
        </div>
        <h1 className="text-3xl font-extrabold text-white">Model Zoo & Specifications</h1>
        <p className="text-sm text-slate-400 max-w-3xl">
          Complete transparent documentation of all deep learning vision backbones, dataset lineage, clinical evaluation metrics, and verified limitations.
        </p>
      </div>

      {/* Model Cards Grid */}
      {loading ? (
        <div className="flex items-center justify-center py-20">
          <RefreshCw className="w-7 h-7 text-teal-400 animate-spin" />
        </div>
      ) : (
        <div className="space-y-8">
          {models.map((m) => (
            <div
              key={m.model_id}
              className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 shadow-xl space-y-6"
            >
              {/* Card Header */}
              <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-3 border-b border-slate-800 pb-4">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <span className="text-xs font-mono uppercase bg-teal-950 text-teal-300 px-2 py-0.5 rounded border border-teal-800">
                      {m.version}
                    </span>
                    <span className="text-xs text-slate-400 font-mono">
                      ID: {m.model_id}
                    </span>
                  </div>
                  <h3 className="text-xl font-bold text-white">{m.model_name}</h3>
                  <p className="text-xs text-slate-400">{m.task}</p>
                </div>

                <div className="flex items-center gap-2 text-xs">
                  <span className="bg-slate-950 px-3 py-1.5 rounded-lg border border-slate-800 text-slate-300 font-mono">
                    {m.architecture}
                  </span>
                  <span className="bg-slate-950 px-3 py-1.5 rounded-lg border border-slate-800 text-teal-400 font-mono">
                    {m.input_size.join('x')}
                  </span>
                </div>
              </div>

              {/* Metrics Grid */}
              <div>
                <h4 className="text-xs font-bold text-slate-300 uppercase tracking-wider mb-3">
                  Verified Offline Evaluation Benchmarks (Test Set)
                </h4>
                <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
                  <div className="bg-slate-950/80 p-3 rounded-xl border border-slate-800 text-center">
                    <span className="text-[10px] text-slate-500 font-mono block">ACCURACY</span>
                    <span className="text-base font-bold text-white font-mono">
                      {m.metrics.accuracy ? `${(m.metrics.accuracy * 100).toFixed(1)}%` : 'N/A'}
                    </span>
                  </div>
                  <div className="bg-slate-950/80 p-3 rounded-xl border border-slate-800 text-center">
                    <span className="text-[10px] text-slate-500 font-mono block">SENSITIVITY (RECALL)</span>
                    <span className="text-base font-bold text-teal-300 font-mono">
                      {m.metrics.macro_sensitivity ? `${(m.metrics.macro_sensitivity * 100).toFixed(1)}%` : 'N/A'}
                    </span>
                  </div>
                  <div className="bg-slate-950/80 p-3 rounded-xl border border-slate-800 text-center">
                    <span className="text-[10px] text-slate-500 font-mono block">SPECIFICITY</span>
                    <span className="text-base font-bold text-cyan-300 font-mono">
                      {m.metrics.macro_specificity ? `${(m.metrics.macro_specificity * 100).toFixed(1)}%` : 'N/A'}
                    </span>
                  </div>
                  <div className="bg-slate-950/80 p-3 rounded-xl border border-slate-800 text-center">
                    <span className="text-[10px] text-slate-500 font-mono block">ROC-AUC SCORE</span>
                    <span className="text-base font-bold text-emerald-300 font-mono">
                      {m.metrics.roc_auc ? m.metrics.roc_auc.toFixed(3) : 'N/A'}
                    </span>
                  </div>
                </div>
              </div>

              {/* Classes & Dataset */}
              <div className="grid grid-cols-1 md:grid-cols-2 gap-6 text-xs">
                <div className="space-y-2">
                  <span className="font-semibold text-slate-300 block">Target Output Classes:</span>
                  <div className="flex flex-wrap gap-1.5">
                    {m.classes.map((cls) => (
                      <span key={cls} className="bg-slate-950 px-2.5 py-1 rounded-md text-slate-300 border border-slate-800 font-mono text-[11px]">
                        {cls}
                      </span>
                    ))}
                  </div>
                </div>

                <div className="space-y-2">
                  <span className="font-semibold text-slate-300 block">Dataset Lineage & Preprocessing:</span>
                  <p className="text-slate-400 leading-relaxed bg-slate-950 p-2.5 rounded-lg border border-slate-800">
                    Source: <strong className="text-slate-200">{m.dataset}</strong>. Preprocessed with CLAHE contrast enhancement and ImageNet distribution normalization.
                  </p>
                </div>
              </div>

              {/* Documented Limitations */}
              <div className="bg-amber-950/20 border border-amber-900/40 rounded-xl p-3.5 flex items-start gap-2.5 text-xs text-amber-300/90">
                <AlertCircle className="w-4 h-4 text-amber-400 shrink-0 mt-0.5" />
                <div>
                  <strong className="block text-amber-200">Documented Model Boundary & Limitations:</strong>
                  <span>{m.limitations}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};
