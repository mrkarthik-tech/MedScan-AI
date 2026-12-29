import React from 'react';
import { Link } from 'react-router-dom';
import { Activity, ShieldCheck, Cpu, Layers, Eye, FileText, ArrowRight, CheckCircle, Sparkles, Database } from 'lucide-react';

export const Landing: React.FC = () => {
  return (
    <div className="space-y-16">
      {/* Hero Section */}
      <section className="relative overflow-hidden pt-12 pb-8">
        <div className="max-w-5xl mx-auto text-center space-y-6">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-teal-500/10 border border-teal-500/30 text-teal-300 text-xs font-medium">
            <Sparkles className="w-3.5 h-3.5" />
            <span>AI-Assisted Medical Imaging Platform for Research & Education</span>
          </div>

          <h1 className="text-4xl sm:text-6xl font-extrabold tracking-tight text-white leading-tight">
            Multi-Body-Part Medical X-Ray <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-teal-400 via-cyan-400 to-emerald-400">
              AI Detection & Analysis
            </span>
          </h1>

          <p className="text-base sm:text-lg text-slate-300 max-w-3xl mx-auto leading-relaxed">
            MedScan AI replaces monolithic chest-only models with a modular, multi-body-part deep learning architecture. Automatically detect anatomical regions, route to specialized YOLOv8/PyTorch classifiers, and visualize neural attention with Grad-CAM.
          </p>

          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 pt-4">
            <Link
              to="/analyze"
              className="w-full sm:w-auto px-8 py-3.5 rounded-xl bg-gradient-to-r from-teal-500 to-cyan-500 hover:from-teal-400 hover:to-cyan-400 text-slate-950 font-bold text-sm sm:text-base shadow-xl shadow-teal-500/25 flex items-center justify-center gap-2 transition-all hover:scale-105"
            >
              <Activity className="w-5 h-5" />
              <span>Launch X-Ray Analysis</span>
              <ArrowRight className="w-4 h-4" />
            </Link>

            <Link
              to="/models"
              className="w-full sm:w-auto px-6 py-3.5 rounded-xl bg-slate-900 hover:bg-slate-800 text-slate-200 border border-slate-700/80 font-semibold text-sm sm:text-base flex items-center justify-center gap-2 transition-all"
            >
              <Layers className="w-4 h-4 text-teal-400" />
              <span>Explore Model Zoo & Cards</span>
            </Link>
          </div>
        </div>
      </section>

      {/* Strict Ethical Pledge Callout */}
      <section className="max-w-5xl mx-auto bg-slate-900/60 border border-amber-600/30 rounded-2xl p-6 relative overflow-hidden shadow-2xl">
        <div className="flex items-start gap-4">
          <div className="w-10 h-10 rounded-xl bg-amber-500/20 text-amber-400 flex items-center justify-center shrink-0 border border-amber-500/40">
            <ShieldCheck className="w-6 h-6" />
          </div>
          <div className="space-y-2">
            <h3 className="text-sm font-bold text-amber-200 uppercase tracking-wide">
              Non-Diagnostic Research & Educational Boundary
            </h3>
            <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
              MedScan AI is explicitly designed for machine learning research, educational exploration, and computer vision benchmarking. The platform strictly frames predictions as AI probabilities, does not fabricate diagnoses, refuses unsupported body parts, and mandates physician oversight.
            </p>
          </div>
        </div>
      </section>

      {/* Core Architectural Pipeline */}
      <section className="max-w-6xl mx-auto space-y-8">
        <div className="text-center space-y-2">
          <h2 className="text-2xl sm:text-3xl font-bold text-white">Modular Multi-Model Pipeline</h2>
          <p className="text-xs sm:text-sm text-slate-400">
            Intelligent routing ensures each anatomical view is evaluated by its dedicated domain model.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-5 space-y-3 relative">
            <div className="text-xs font-mono font-bold text-teal-400">STAGE 01</div>
            <h4 className="text-base font-bold text-white">Image Validation</h4>
            <p className="text-xs text-slate-400 leading-relaxed">
              Detects blur (Laplacian variance), extreme brightness/darkness, corrupted DICOMs, and low dynamic range before inference.
            </p>
          </div>

          <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-5 space-y-3 relative">
            <div className="text-xs font-mono font-bold text-teal-400">STAGE 02</div>
            <h4 className="text-base font-bold text-white">Body Region AI</h4>
            <p className="text-xs text-slate-400 leading-relaxed">
              YOLOv8 & EfficientNet classify 15 anatomical regions (Chest, Knee, Wrist, Ankle, Spine, etc.) with confidence thresholding.
            </p>
          </div>

          <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-5 space-y-3 relative">
            <div className="text-xs font-mono font-bold text-teal-400">STAGE 03</div>
            <h4 className="text-base font-bold text-white">Model Routing</h4>
            <p className="text-xs text-slate-400 leading-relaxed">
              Directs to Chest DenseNet or Musculoskeletal Fracture models. Gracefully informs if a region is unsupported without guessing.
            </p>
          </div>

          <div className="bg-slate-900/50 border border-slate-800 rounded-2xl p-5 space-y-3 relative">
            <div className="text-xs font-mono font-bold text-teal-400">STAGE 04</div>
            <h4 className="text-base font-bold text-white">Grad-CAM & PDF</h4>
            <p className="text-xs text-slate-400 leading-relaxed">
              Extracts gradient activation maps to visualize features and generates research PDF reports with watermarked disclaimers.
            </p>
          </div>
        </div>
      </section>

      {/* Supported Body Regions Overview */}
      <section className="max-w-6xl mx-auto bg-slate-900/40 border border-slate-800/80 rounded-2xl p-8 space-y-6">
        <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
          <div>
            <h3 className="text-xl font-bold text-white">Supported Anatomical Regions</h3>
            <p className="text-xs text-slate-400">Expanding beyond chest radiography to whole-body musculoskeletal imaging.</p>
          </div>
          <Link to="/analyze" className="text-xs font-semibold text-teal-400 hover:text-teal-300 flex items-center gap-1">
            <span>Test with interactive body map</span>
            <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-5 gap-3">
          {[
            { name: 'Chest', model: 'Chest Model v1', active: true },
            { name: 'Hand', model: 'Fracture Model v1', active: true },
            { name: 'Wrist', model: 'Fracture Model v1', active: true },
            { name: 'Elbow', model: 'Fracture Model v1', active: true },
            { name: 'Shoulder', model: 'Fracture Model v1', active: true },
            { name: 'Forearm', model: 'Fracture Model v1', active: true },
            { name: 'Arm', model: 'Fracture Model v1', active: true },
            { name: 'Knee', model: 'Fracture Model v1', active: true },
            { name: 'Leg', model: 'Fracture Model v1', active: true },
            { name: 'Ankle', model: 'Fracture Model v1', active: true },
            { name: 'Foot', model: 'Fracture Model v1', active: true },
            { name: 'Hip', model: 'Fracture Model v1', active: true },
            { name: 'Pelvis', model: 'Roadmap v2', active: false },
            { name: 'Spine', model: 'Roadmap v2', active: false },
            { name: 'Other', model: 'Quality Check', active: false },
          ].map((item) => (
            <div
              key={item.name}
              className={`p-3.5 rounded-xl border transition-all ${
                item.active
                  ? 'bg-slate-850 border-teal-900/50 hover:border-teal-500/40'
                  : 'bg-slate-900/40 border-slate-800/60 opacity-60'
              }`}
            >
              <div className="flex items-center justify-between mb-1">
                <span className="text-sm font-semibold text-white">{item.name}</span>
                <span className={`w-2 h-2 rounded-full ${item.active ? 'bg-teal-400 animate-pulse' : 'bg-slate-600'}`} />
              </div>
              <p className="text-[11px] text-slate-400 font-mono">{item.model}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
};
