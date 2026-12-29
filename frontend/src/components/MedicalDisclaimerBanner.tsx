import React from 'react';
import { AlertTriangle, ShieldAlert } from 'lucide-react';

export const MedicalDisclaimerBanner: React.FC = () => {
  return (
    <div className="bg-amber-950/70 border-b border-amber-600/40 px-4 py-2 text-amber-200 text-xs sm:text-sm font-medium">
      <div className="max-w-7xl mx-auto flex items-center justify-between gap-3">
        <div className="flex items-center gap-2">
          <ShieldAlert className="w-4 h-4 text-amber-400 shrink-0 animate-pulse" />
          <span>
            <strong>RESEARCH & EDUCATIONAL PROTOTYPE ONLY:</strong> This AI system is NOT a medical device and does NOT provide medical diagnosis or treatment instructions.
          </span>
        </div>
        <span className="hidden md:inline-block text-amber-400/80 text-xs whitespace-nowrap">
          Always consult a licensed radiologist/physician.
        </span>
      </div>
    </div>
  );
};
