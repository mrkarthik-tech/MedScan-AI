import React from 'react';
import { Cpu, Layers, Database, Shield, FileText, CheckCircle2, GitBranch } from 'lucide-react';

export const About: React.FC = () => {
  return (
    <div className="max-w-4xl mx-auto space-y-8 pb-16">
      <div className="space-y-3">
        <h1 className="text-3xl font-extrabold text-white">About MedScan AI Architecture</h1>
        <p className="text-sm text-slate-400 leading-relaxed">
          MedScan AI was architected as a complete full-stack machine learning platform addressing the real-world challenge of multi-body-part medical imaging.
        </p>
      </div>

      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 space-y-6">
        <h3 className="text-lg font-bold text-white flex items-center gap-2">
          <GitBranch className="w-5 h-5 text-teal-400" />
          <span>Core Engineering Philosophy: Modular Multi-Model Routing</span>
        </h3>
        <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
          Traditional monolithic deep learning approaches attempt to force every radiograph through a single classifier, leading to severe out-of-distribution errors (e.g. attempting to predict pneumonia on a knee radiograph). MedScan AI introduces a hierarchical routing layer:
        </p>

        <div className="space-y-3">
          <div className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-300 space-y-1">
            <strong className="text-teal-300 block">1. Anatomical Classification Layer (YOLOv8 & EfficientNet)</strong>
            <span>Detects whether the image is Chest, Hand, Wrist, Knee, Spine, etc., with a strict 70% confidence threshold check.</span>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-300 space-y-1">
            <strong className="text-cyan-300 block">2. Dynamic Model Router</strong>
            <span>Directs input tensors only to validated specialized classifiers. Refuses unsupported regions with informative non-guessing notifications.</span>
          </div>

          <div className="p-3.5 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-300 space-y-1">
            <strong className="text-emerald-300 block">3. Neural Explainability (Grad-CAM)</strong>
            <span>Computes gradient activation maps from final convolutional feature channels to expose what anatomical regions drove the model's output probabilities.</span>
          </div>
        </div>
      </div>

      <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 space-y-4">
        <h3 className="text-base font-bold text-white flex items-center gap-2">
          <Database className="w-5 h-5 text-teal-400" />
          <span>Dataset Registry & Academic Lineage</span>
        </h3>
        <p className="text-xs text-slate-400 leading-relaxed">
          MedScan AI utilizes established public radiography datasets curated strictly from open-access scientific repositories:
        </p>
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
          <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
            <strong className="text-white block mb-1">NIH ChestX-ray14</strong>
            <span className="text-slate-400 text-[11px]">National Institutes of Health Clinical Center frontal chest X-rays.</span>
          </div>
          <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
            <strong className="text-white block mb-1">Stanford MURA</strong>
            <span className="text-slate-400 text-[11px]">Stanford ML Group musculoskeletal upper & lower extremity radiographs.</span>
          </div>
          <div className="p-3 rounded-xl bg-slate-950 border border-slate-800">
            <strong className="text-white block mb-1">FracAtlas Benchmark</strong>
            <span className="text-slate-400 text-[11px]">Multi-center fracture and dislocation radiography benchmark.</span>
          </div>
        </div>
      </div>
    </div>
  );
};
