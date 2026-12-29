import React from 'react';
import { CheckCircle2, AlertCircle, Sparkles } from 'lucide-react';

interface BodyMapProps {
  selectedRegion: string | null;
  onSelectRegion: (region: string) => void;
  detectedRegion?: string | null;
}

interface AnatomicalZone {
  id: string;
  name: string;
  category: 'Thoracic' | 'Upper Limb' | 'Lower Limb' | 'Axial' | 'Other';
  supported: boolean;
  modelDesc: string;
  cx: number;
  cy: number;
  r: number;
}

const ZONES: AnatomicalZone[] = [
  { id: 'CHEST', name: 'Chest (Thorax)', category: 'Thoracic', supported: true, modelDesc: 'Pneumonia, Effusion, Cardiomegaly, Pneumothorax', cx: 150, cy: 115, r: 24 },
  { id: 'SHOULDER', name: 'Shoulder', category: 'Upper Limb', supported: true, modelDesc: 'Fractures, Subluxations & Dislocation', cx: 105, cy: 95, r: 14 },
  { id: 'ARM', name: 'Upper Arm (Humerus)', category: 'Upper Limb', supported: true, modelDesc: 'Shaft Fractures & Bone Lesions', cx: 85, cy: 140, r: 12 },
  { id: 'ELBOW', name: 'Elbow Joint', category: 'Upper Limb', supported: true, modelDesc: 'Joint Effusion, Radial Head Fractures', cx: 75, cy: 175, r: 13 },
  { id: 'FOREARM', name: 'Forearm (Radius/Ulna)', category: 'Upper Limb', supported: true, modelDesc: 'Colles & Diaphyseal Fractures', cx: 65, cy: 215, r: 12 },
  { id: 'WRIST', name: 'Wrist (Carpals)', category: 'Upper Limb', supported: true, modelDesc: 'Scaphoid & Distal Radial Fractures', cx: 55, cy: 250, r: 13 },
  { id: 'HAND', name: 'Hand (Phalanges)', category: 'Upper Limb', supported: true, modelDesc: 'Phalangeal & Metacarpal Fractures', cx: 45, cy: 285, r: 14 },
  
  // Right side symmetry targets (maps to same IDs)
  { id: 'SHOULDER', name: 'Right Shoulder', category: 'Upper Limb', supported: true, modelDesc: 'Fractures & Dislocation', cx: 195, cy: 95, r: 14 },
  { id: 'ARM', name: 'Right Arm', category: 'Upper Limb', supported: true, modelDesc: 'Shaft Fractures', cx: 215, cy: 140, r: 12 },
  { id: 'ELBOW', name: 'Right Elbow', category: 'Upper Limb', supported: true, modelDesc: 'Joint Effusion & Fractures', cx: 225, cy: 175, r: 13 },
  { id: 'FOREARM', name: 'Right Forearm', category: 'Upper Limb', supported: true, modelDesc: 'Radial / Ulnar Fractures', cx: 235, cy: 215, r: 12 },
  { id: 'WRIST', name: 'Right Wrist', category: 'Upper Limb', supported: true, modelDesc: 'Carpal Fractures', cx: 245, cy: 250, r: 13 },
  { id: 'HAND', name: 'Right Hand', category: 'Upper Limb', supported: true, modelDesc: 'Phalangeal Fractures', cx: 255, cy: 285, r: 14 },
  
  // Axial
  { id: 'SPINE', name: 'Spine (Vertebral Column)', category: 'Axial', supported: false, modelDesc: 'Roadmap v2: Vertebral compression detection', cx: 150, cy: 170, r: 15 },
  { id: 'PELVIS', name: 'Pelvis / Sacrum', category: 'Axial', supported: false, modelDesc: 'Roadmap v2: Pelvic ring fracture detection', cx: 150, cy: 215, r: 18 },
  { id: 'HIP', name: 'Hip Joint', category: 'Lower Limb', supported: true, modelDesc: 'Femoral Neck Fractures & Dislocation', cx: 125, cy: 235, r: 15 },
  
  // Lower Limbs
  { id: 'LEG', name: 'Leg (Femur / Tibia)', category: 'Lower Limb', supported: true, modelDesc: 'Long Bone Cortical Fractures', cx: 120, cy: 290, r: 14 },
  { id: 'KNEE', name: 'Knee Joint', category: 'Lower Limb', supported: true, modelDesc: 'Tibial Plateau, Patellar Fracture & OA', cx: 120, cy: 345, r: 16 },
  { id: 'ANKLE', name: 'Ankle Joint', category: 'Lower Limb', supported: true, modelDesc: 'Bimalleolar / Trimalleolar Fractures', cx: 120, cy: 405, r: 14 },
  { id: 'FOOT', name: 'Foot & Toes', category: 'Lower Limb', supported: true, modelDesc: 'Metatarsal & Calcaneal Fractures', cx: 120, cy: 440, r: 15 },
  
  // Right lower limb
  { id: 'HIP', name: 'Right Hip', category: 'Lower Limb', supported: true, modelDesc: 'Femoral Neck Fractures', cx: 175, cy: 235, r: 15 },
  { id: 'LEG', name: 'Right Leg', category: 'Lower Limb', supported: true, modelDesc: 'Long Bone Fractures', cx: 180, cy: 290, r: 14 },
  { id: 'KNEE', name: 'Right Knee', category: 'Lower Limb', supported: true, modelDesc: 'Knee Fractures & Degenerative', cx: 180, cy: 345, r: 16 },
  { id: 'ANKLE', name: 'Right Ankle', category: 'Lower Limb', supported: true, modelDesc: 'Malleolar Fractures', cx: 180, cy: 405, r: 14 },
  { id: 'FOOT', name: 'Right Foot', category: 'Lower Limb', supported: true, modelDesc: 'Foot Fractures', cx: 180, cy: 440, r: 15 },
];

export const BodyMap: React.FC<BodyMapProps> = ({ selectedRegion, onSelectRegion, detectedRegion }) => {
  const currentSelectedZone = ZONES.find(z => z.id === selectedRegion);

  const regionCategories = [
    { name: 'Thoracic', regions: ['CHEST'] },
    { name: 'Upper Limb', regions: ['HAND', 'WRIST', 'ELBOW', 'SHOULDER', 'FOREARM', 'ARM'] },
    { name: 'Lower Limb', regions: ['KNEE', 'LEG', 'ANKLE', 'FOOT', 'HIP'] },
    { name: 'Axial & Other', regions: ['SPINE', 'PELVIS', 'OTHER'] },
  ];

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-5 shadow-xl">
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-2 mb-4">
        <div>
          <h3 className="text-sm font-bold text-white flex items-center gap-2">
            <span>Anatomical Body Region Navigator</span>
            {detectedRegion && (
              <span className="text-[10px] bg-teal-500/20 text-teal-300 border border-teal-500/40 px-2 py-0.5 rounded-full flex items-center gap-1 font-normal">
                <Sparkles className="w-3 h-3" /> AI Detected: {detectedRegion}
              </span>
            )}
          </h3>
          <p className="text-xs text-slate-400">Click a region on the anatomical map or buttons below.</p>
        </div>
        {currentSelectedZone && (
          <div className="flex items-center gap-1.5 text-xs">
            {currentSelectedZone.supported ? (
              <span className="bg-emerald-950/80 text-emerald-300 border border-emerald-800/60 px-2.5 py-1 rounded-lg flex items-center gap-1.5 font-medium">
                <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" /> Model Supported
              </span>
            ) : (
              <span className="bg-amber-950/80 text-amber-300 border border-amber-800/60 px-2.5 py-1 rounded-lg flex items-center gap-1.5 font-medium">
                <AlertCircle className="w-3.5 h-3.5 text-amber-400" /> Unsupported in v1
              </span>
            )}
          </div>
        )}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
        {/* SVG Interactive Anatomical Body */}
        <div className="lg:col-span-5 flex justify-center py-2 relative">
          <div className="w-[280px] h-[460px] relative bg-slate-950/80 rounded-2xl border border-slate-800/80 p-2 shadow-inner flex items-center justify-center">
            <svg viewBox="0 0 300 480" className="w-full h-full drop-shadow-md">
              <defs>
                <linearGradient id="bodyGrad" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stopColor="#334155" />
                  <stop offset="100%" stopColor="#1e293b" />
                </linearGradient>
                <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
                  <feGaussianBlur stdDeviation="4" result="blur" />
                  <feComposite in="SourceGraphic" in2="blur" operator="over" />
                </filter>
              </defs>

              {/* Anatomical Silhouette */}
              {/* Head */}
              <ellipse cx="150" cy="45" rx="22" ry="28" fill="url(#bodyGrad)" stroke="#475569" strokeWidth="1.5" />
              {/* Neck */}
              <rect x="144" y="70" width="12" height="15" fill="url(#bodyGrad)" />
              {/* Torso & Pelvis */}
              <path d="M 105 85 Q 150 80 195 85 L 185 225 Q 150 230 115 225 Z" fill="url(#bodyGrad)" stroke="#475569" strokeWidth="1.5" />
              {/* Spine Line */}
              <line x1="150" y1="85" x2="150" y2="225" stroke="#64748b" strokeWidth="2" strokeDasharray="3,3" />

              {/* Left Arm */}
              <path d="M 105 85 L 75 175 L 55 250 L 45 295" stroke="#475569" strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" fill="none" />
              {/* Right Arm */}
              <path d="M 195 85 L 225 175 L 245 250 L 255 295" stroke="#475569" strokeWidth="14" strokeLinecap="round" strokeLinejoin="round" fill="none" />

              {/* Left Leg */}
              <path d="M 125 225 L 120 345 L 120 410 L 115 455" stroke="#475569" strokeWidth="18" strokeLinecap="round" strokeLinejoin="round" fill="none" />
              {/* Right Leg */}
              <path d="M 175 225 L 180 345 L 180 410 L 185 455" stroke="#475569" strokeWidth="18" strokeLinecap="round" strokeLinejoin="round" fill="none" />

              {/* Interactive Target Pins */}
              {ZONES.map((zone, idx) => {
                const isSelected = selectedRegion === zone.id;
                const isDetected = detectedRegion === zone.id;

                let fillColor = zone.supported ? '#0d9488' : '#d97706';
                if (isSelected) fillColor = '#14b8a6';
                if (isDetected && !isSelected) fillColor = '#38bdf8';

                return (
                  <g
                    key={`${zone.id}-${idx}`}
                    className="cursor-pointer transition-all duration-200 group"
                    onClick={() => onSelectRegion(zone.id)}
                  >
                    {/* Pulsing ring for selected/detected */}
                    {(isSelected || isDetected) && (
                      <circle
                        cx={zone.cx}
                        cy={zone.cy}
                        r={zone.r + 4}
                        fill="none"
                        stroke={isSelected ? '#14b8a6' : '#38bdf8'}
                        strokeWidth="2"
                        className="animate-ping opacity-75"
                      />
                    )}

                    <circle
                      cx={zone.cx}
                      cy={zone.cy}
                      r={isSelected ? zone.r + 2 : zone.r}
                      fill={isSelected ? '#14b8a6' : 'rgba(15, 23, 42, 0.75)'}
                      stroke={isSelected ? '#5eead4' : (zone.supported ? '#14b8a6' : '#f59e0b')}
                      strokeWidth={isSelected ? '2.5' : '1.5'}
                      className="transition-transform group-hover:scale-110"
                    />

                    <text
                      x={zone.cx}
                      y={zone.cy + 3}
                      fontSize="9"
                      fontWeight="bold"
                      fill={isSelected ? '#042f2e' : '#f8fafc'}
                      textAnchor="middle"
                      className="pointer-events-none select-none"
                    >
                      {zone.id.substring(0, 3)}
                    </text>
                  </g>
                );
              })}
            </svg>
          </div>
        </div>

        {/* Region Selectors by Category */}
        <div className="lg:col-span-7 space-y-4">
          {regionCategories.map((cat) => (
            <div key={cat.name} className="space-y-1.5">
              <span className="text-[11px] font-semibold text-slate-400 uppercase tracking-wider">{cat.name}</span>
              <div className="flex flex-wrap gap-1.5">
                {cat.regions.map((reg) => {
                  const isSelected = selectedRegion === reg;
                  const isDetected = detectedRegion === reg;
                  const zone = ZONES.find(z => z.id === reg);
                  const isSupported = zone ? zone.supported : (reg !== 'SPINE' && reg !== 'PELVIS' && reg !== 'OTHER');

                  return (
                    <button
                      key={reg}
                      type="button"
                      onClick={() => onSelectRegion(reg)}
                      className={`px-3 py-1.5 rounded-lg text-xs font-medium transition-all flex items-center gap-1.5 ${
                        isSelected
                          ? 'bg-teal-500 text-slate-950 font-bold shadow-lg shadow-teal-500/30 ring-2 ring-teal-300'
                          : isDetected
                          ? 'bg-sky-950/80 text-sky-300 border border-sky-600'
                          : isSupported
                          ? 'bg-slate-800/80 hover:bg-slate-750 text-slate-200 border border-slate-700/60'
                          : 'bg-slate-900/60 hover:bg-slate-850 text-slate-400 border border-slate-800'
                      }`}
                    >
                      <span>{reg}</span>
                      {!isSupported && (
                        <span className="text-[9px] text-amber-400 font-mono bg-amber-950/80 px-1 rounded">v2</span>
                      )}
                    </button>
                  );
                })}
              </div>
            </div>
          ))}

          {/* Current Selection Summary Card */}
          {currentSelectedZone && (
            <div className={`mt-4 p-3.5 rounded-xl border text-xs leading-relaxed ${
              currentSelectedZone.supported
                ? 'bg-teal-950/30 border-teal-800/50 text-teal-200'
                : 'bg-amber-950/30 border-amber-800/50 text-amber-200'
            }`}>
              <div className="font-semibold text-sm mb-1 flex items-center justify-between">
                <span>{currentSelectedZone.name}</span>
                <span className="text-[10px] font-mono uppercase bg-slate-900/80 px-2 py-0.5 rounded">
                  {currentSelectedZone.category}
                </span>
              </div>
              <p className="text-slate-300">
                {currentSelectedZone.supported
                  ? `Routed to specialized detector: ${currentSelectedZone.modelDesc}`
                  : `Notice: ${currentSelectedZone.modelDesc}. The platform will show a non-guessing fallback alert.`}
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
