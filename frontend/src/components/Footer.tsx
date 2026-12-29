import React from 'react';
import { Shield, BookOpen, Lock, Terminal } from 'lucide-react';
import { Link } from 'react-router-dom';

export const Footer: React.FC = () => {
  return (
    <footer className="bg-slate-950 border-t border-slate-900 text-slate-400 py-12 px-4 sm:px-6 lg:px-8 mt-20">
      <div className="max-w-7xl mx-auto grid grid-cols-1 md:grid-cols-4 gap-8 mb-8">
        <div className="space-y-3 md:col-span-2">
          <div className="flex items-center gap-2">
            <span className="text-white font-bold text-base">MedScan AI</span>
            <span className="text-[10px] text-teal-400 font-mono bg-teal-950 px-1.5 py-0.5 rounded border border-teal-900">RESEARCH PLATFORM</span>
          </div>
          <p className="text-xs text-slate-400 leading-relaxed max-w-md">
            MedScan AI is an educational deep learning platform demonstrating multi-body-part radiographic classification, dynamic model routing, and Grad-CAM neural explainability.
          </p>
          <div className="text-[11px] text-amber-300/80 bg-amber-950/40 p-2.5 rounded border border-amber-900/40 max-w-md">
            <strong>Non-Diagnostic Boundary:</strong> All model outputs represent algorithmic probabilities and do not constitute clinical findings or physician oversight.
          </div>
        </div>

        <div>
          <h4 className="text-xs font-semibold text-slate-200 uppercase tracking-wider mb-3">Documentation & Ethics</h4>
          <ul className="space-y-2 text-xs">
            <li><Link to="/disclaimer" className="hover:text-teal-400 transition-colors">Medical Disclaimer</Link></li>
            <li><Link to="/about" className="hover:text-teal-400 transition-colors">Architecture & Pipeline</Link></li>
            <li><Link to="/models" className="hover:text-teal-400 transition-colors">Model Cards & Limitations</Link></li>
            <li><Link to="/dashboard" className="hover:text-teal-400 transition-colors">Performance Benchmarks</Link></li>
          </ul>
        </div>

        <div>
          <h4 className="text-xs font-semibold text-slate-200 uppercase tracking-wider mb-3">Model Zoo (v1)</h4>
          <ul className="space-y-2 text-xs">
            <li className="flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-teal-400"></span>Body Region YOLOv8 Classifier</li>
            <li className="flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-cyan-400"></span>Chest DenseNet-121 Model</li>
            <li className="flex items-center gap-1.5"><span className="w-1.5 h-1.5 rounded-full bg-emerald-400"></span>Musculoskeletal Fracture Model</li>
            <li className="flex items-center gap-1.5 text-slate-500"><span className="w-1.5 h-1.5 rounded-full bg-slate-600"></span>Spine / Pelvis (Future Roadmap)</li>
          </ul>
        </div>
      </div>

      <div className="max-w-7xl mx-auto pt-8 border-t border-slate-900 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
        <p>© 2026 MedScan AI Research Project. Open-access educational software.</p>
        <div className="flex items-center gap-4">
          <span>FastAPI + PyTorch + YOLOv8 + React</span>
          <span>•</span>
          <span>Data Minimization Compliant</span>
        </div>
      </div>
    </footer>
  );
};
