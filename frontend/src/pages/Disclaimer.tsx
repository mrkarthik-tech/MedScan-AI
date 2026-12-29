import React from 'react';
import { ShieldAlert, AlertTriangle, CheckCircle, XCircle } from 'lucide-react';

export const Disclaimer: React.FC = () => {
  return (
    <div className="max-w-4xl mx-auto space-y-8 pb-16">
      <div className="space-y-3 text-center">
        <div className="w-12 h-12 rounded-2xl bg-amber-500/20 text-amber-400 flex items-center justify-center mx-auto border border-amber-500/30">
          <ShieldAlert className="w-6 h-6" />
        </div>
        <h1 className="text-3xl font-extrabold text-white">Medical & Legal Disclaimer</h1>
        <p className="text-sm text-slate-400">
          Strict terms of use and non-diagnostic boundaries for the MedScan AI educational platform.
        </p>
      </div>

      <div className="bg-amber-950/40 border-2 border-amber-600/60 rounded-2xl p-6 text-amber-200 text-sm leading-relaxed space-y-3 shadow-2xl">
        <h3 className="font-bold text-base text-amber-300 flex items-center gap-2">
          <AlertTriangle className="w-5 h-5 text-amber-400" />
          <span>RESEARCH & EDUCATIONAL PROTOTYPE ONLY</span>
        </h3>
        <p className="text-base font-medium">
          "This AI-generated result is for research and educational purposes only and is not a medical diagnosis. Always consult a qualified healthcare professional for medical interpretation."
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 space-y-4">
          <h4 className="text-sm font-bold text-red-400 flex items-center gap-2 uppercase tracking-wide">
            <XCircle className="w-4 h-4" />
            <span>Strict System Prohibitions</span>
          </h4>
          <ul className="space-y-2.5 text-xs text-slate-300">
            <li className="flex items-start gap-2">
              <span className="text-red-400 font-bold">•</span>
              <span><strong>No Medication:</strong> Does not prescribe medication, pharmaceuticals, or dosages.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="text-red-400 font-bold">•</span>
              <span><strong>No Treatment Directives:</strong> Does not recommend surgical, therapeutic, or intervention steps.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="text-red-400 font-bold">•</span>
              <span><strong>No Radiologist Replacement:</strong> Explicitly acknowledges machine learning models cannot replace board-certified clinical assessment.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="text-red-400 font-bold">•</span>
              <span><strong>No False Regulatory Claims:</strong> Has not been evaluated or cleared by the US FDA, European CE, or statutory healthcare authorities.</span>
            </li>
          </ul>
        </div>

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 space-y-4">
          <h4 className="text-sm font-bold text-emerald-400 flex items-center gap-2 uppercase tracking-wide">
            <CheckCircle className="w-4 h-4" />
            <span>Permitted & Intended Uses</span>
          </h4>
          <ul className="space-y-2.5 text-xs text-slate-300">
            <li className="flex items-start gap-2">
              <span className="text-emerald-400 font-bold">•</span>
              <span><strong>Academic Research:</strong> Benchmarking computer vision transfer learning architectures on medical X-rays.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="text-emerald-400 font-bold">•</span>
              <span><strong>Medical AI Education:</strong> Demonstrating how multi-body-part routing and Grad-CAM explainability work in practice.</span>
            </li>
            <li className="flex items-start gap-2">
              <span className="text-emerald-400 font-bold">•</span>
              <span><strong>Portfolio Demonstration:</strong> Showcasing production-style ML engineering and web architecture.</span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
};
