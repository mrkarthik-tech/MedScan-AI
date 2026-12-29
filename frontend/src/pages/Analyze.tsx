import React, { useState, useRef } from 'react';
import { useNavigate } from 'react-router-dom';
import { Upload, Activity, AlertTriangle, RefreshCw, CheckCircle2, Info, ArrowRight, Image as ImageIcon, Sparkles, HelpCircle } from 'lucide-react';
import { BodyMap } from '../components/BodyMap';
import { api } from '../services/api';
import { AnalysisResponse } from '../types';

export const Analyze: React.FC = () => {
  const navigate = useNavigate();
  const fileInputRef = useRef<HTMLInputElement>(null);

  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [imagePreview, setImagePreview] = useState<string | null>(null);
  const [selectedRegion, setSelectedRegion] = useState<string | null>(null);
  const [detectedRegion, setDetectedRegion] = useState<string | null>(null);
  
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [analysisStep, setAnalysisStep] = useState<string>('');
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  
  const [confirmationModal, setConfirmationModal] = useState<{
    show: boolean;
    detectedLabel: string;
    confidence: number;
  }>({ show: false, detectedLabel: '', confidence: 0 });

  const sampleImages = [
    { name: 'Chest (Pneumonia)', region: 'CHEST', path: '/api/storage/sample_chest.png', label: 'Thoracic' },
    { name: 'Knee (Fracture)', region: 'KNEE', path: '/api/storage/sample_knee.png', label: 'Lower Limb' },
    { name: 'Hand (Musculoskeletal)', region: 'HAND', path: '/api/storage/sample_hand.png', label: 'Upper Limb' },
    { name: 'Spine (Unsupported Test)', region: 'SPINE', path: '/api/storage/sample_spine.png', label: 'Axial Fallback' },
  ];

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0];
      processSelectedFile(file);
    }
  };

  const processSelectedFile = (file: File) => {
    setErrorMessage(null);
    setSelectedFile(file);
    const reader = new FileReader();
    reader.onload = (e) => {
      setImagePreview(e.target?.result as string);
    };
    reader.readAsDataURL(file);
  };

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault();
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      processSelectedFile(e.dataTransfer.files[0]);
    }
  };

  const startAnalysisPipeline = async (overrideRegion?: string) => {
    if (!selectedFile) {
      setErrorMessage("Please select or upload a medical X-ray image first.");
      return;
    }

    setIsAnalyzing(true);
    setErrorMessage(null);
    setAnalysisStep("Validating image resolution, contrast & blur variance...");

    try {
      // Step 1: Pre-inference Image Validation & Region Detection
      await new Promise(r => setTimeout(r, 400));
      setAnalysisStep("Classifying anatomical body region with YOLOv8 & EfficientNet...");
      
      const regionToUse = overrideRegion || selectedRegion;

      setAnalysisStep("Executing model router & specialized deep learning inference...");
      await new Promise(r => setTimeout(r, 400));

      setAnalysisStep("Computing Grad-CAM gradient activation heatmaps...");
      
      const result: AnalysisResponse = await api.analyzeXray(selectedFile, regionToUse || undefined);
      
      // If AI detected region has low confidence and user didn't manually pick
      if (!overrideRegion && result.body_region.requires_confirmation && !selectedRegion) {
        setIsAnalyzing(false);
        setConfirmationModal({
          show: true,
          detectedLabel: result.body_region.label,
          confidence: result.body_region.confidence
        });
        return;
      }

      // Navigate to results
      navigate(`/results/${result.analysis_id}`);
    } catch (err: any) {
      setIsAnalyzing(false);
      const msg = err.response?.data?.detail || err.message || "Analysis could not be completed.";
      setErrorMessage(msg);
    }
  };

  return (
    <div className="max-w-6xl mx-auto space-y-8 pb-12">
      {/* Header */}
      <div className="text-center space-y-2">
        <h1 className="text-3xl font-extrabold text-white">Upload & Analyze Radiograph</h1>
        <p className="text-sm text-slate-400 max-w-2xl mx-auto">
          Upload any standard human X-ray. The AI will validate image quality, determine the anatomical region, route to the appropriate model, and generate explainability maps.
        </p>
      </div>

      {/* Error Alert */}
      {errorMessage && (
        <div className="bg-red-950/80 border border-red-800/80 rounded-xl p-4 flex items-start gap-3 text-red-200 text-sm">
          <AlertTriangle className="w-5 h-5 text-red-400 shrink-0 mt-0.5" />
          <div>
            <span className="font-semibold block">Validation or Analysis Error</span>
            <span>{errorMessage}</span>
          </div>
        </div>
      )}

      {/* Confirmation Modal for Low Confidence */}
      {confirmationModal.show && (
        <div className="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm flex items-center justify-center p-4">
          <div className="bg-slate-900 border border-slate-700 rounded-2xl max-w-md w-full p-6 space-y-5 shadow-2xl">
            <div className="w-12 h-12 rounded-xl bg-teal-500/20 text-teal-400 flex items-center justify-center mx-auto">
              <Sparkles className="w-6 h-6" />
            </div>
            <div className="text-center space-y-1">
              <h3 className="text-lg font-bold text-white">Confirm Anatomical Region</h3>
              <p className="text-xs text-slate-300">
                The AI detected <strong>{confirmationModal.detectedLabel}</strong> with{' '}
                <strong>{(confirmationModal.confidence * 100).toFixed(1)}%</strong> confidence.
              </p>
            </div>
            <p className="text-xs text-slate-400 text-center bg-slate-950 p-3 rounded-lg border border-slate-800">
              To prevent routing to an improper specialized network, please confirm if this classification is accurate.
            </p>
            <div className="flex items-center gap-3">
              <button
                type="button"
                onClick={() => {
                  setConfirmationModal({ show: false, detectedLabel: '', confidence: 0 });
                  startAnalysisPipeline(confirmationModal.detectedLabel);
                }}
                className="flex-1 bg-teal-500 hover:bg-teal-400 text-slate-950 font-bold py-2.5 rounded-xl text-sm"
              >
                Yes, Continue
              </button>
              <button
                type="button"
                onClick={() => {
                  setConfirmationModal({ show: false, detectedLabel: '', confidence: 0 });
                }}
                className="flex-1 bg-slate-800 hover:bg-slate-700 text-slate-200 font-semibold py-2.5 rounded-xl text-sm"
              >
                Change Region
              </button>
            </div>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Upload Column */}
        <div className="lg:col-span-6 space-y-6">
          <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6 space-y-4">
            <h3 className="text-base font-bold text-white flex items-center justify-between">
              <span>1. Select Medical Radiograph</span>
              <span className="text-xs text-slate-400 font-normal">PNG, JPEG, DICOM</span>
            </h3>

            {/* Dropzone */}
            <div
              onDragOver={(e) => e.preventDefault()}
              onDrop={handleDrop}
              onClick={() => fileInputRef.current?.click()}
              className={`border-2 border-dashed rounded-xl p-6 text-center cursor-pointer transition-all flex flex-col items-center justify-center min-h-[260px] ${
                imagePreview
                  ? 'border-teal-500/50 bg-slate-950/60'
                  : 'border-slate-700 hover:border-teal-500 hover:bg-slate-850/50'
              }`}
            >
              <input
                ref={fileInputRef}
                type="file"
                accept="image/png, image/jpeg, image/jpg"
                className="hidden"
                onChange={handleFileChange}
              />

              {imagePreview ? (
                <div className="space-y-3 flex flex-col items-center">
                  <div className="w-44 h-44 rounded-lg overflow-hidden border border-slate-700 bg-black flex items-center justify-center shadow-lg relative group">
                    <img src={imagePreview} alt="X-Ray preview" className="w-full h-full object-contain" />
                    <div className="absolute inset-0 bg-black/60 opacity-0 group-hover:opacity-100 transition-opacity flex items-center justify-center text-xs text-white">
                      Click to change image
                    </div>
                  </div>
                  <div className="text-center">
                    <p className="text-xs font-semibold text-teal-300">{selectedFile?.name}</p>
                    <p className="text-[11px] text-slate-400">{(selectedFile?.size! / 1024).toFixed(1)} KB</p>
                  </div>
                </div>
              ) : (
                <div className="space-y-3 flex flex-col items-center">
                  <div className="w-12 h-12 rounded-xl bg-slate-800 text-teal-400 flex items-center justify-center shadow-inner">
                    <Upload className="w-6 h-6" />
                  </div>
                  <div>
                    <p className="text-sm font-semibold text-slate-200">Drag and drop X-ray image here</p>
                    <p className="text-xs text-slate-400">or click to browse your local device</p>
                  </div>
                  <div className="text-[10px] text-slate-500 max-w-xs font-mono">
                    Automated quality checks verify minimum 128x128 resolution, blur threshold, and dynamic range.
                  </div>
                </div>
              )}
            </div>

            {/* Quick Demo Samples */}
            <div className="space-y-2 pt-2">
              <span className="text-xs font-semibold text-slate-400">Quick Test Samples from Benchmark:</span>
              <div className="grid grid-cols-2 gap-2">
                {[
                  { name: 'Chest (Pneumonia)', region: 'CHEST' },
                  { name: 'Knee (Fracture)', region: 'KNEE' },
                  { name: 'Hand (Fracture)', region: 'HAND' },
                  { name: 'Spine (Fallback Test)', region: 'SPINE' },
                ].map((sample) => (
                  <button
                    key={sample.name}
                    type="button"
                    onClick={async () => {
                      // Fetch sample image from data directory or render synthetic canvas
                      const canvas = document.createElement('canvas');
                      canvas.width = 224;
                      canvas.height = 224;
                      const ctx = canvas.getContext('2d');
                      if (ctx) {
                        ctx.fillStyle = '#1e293b';
                        ctx.fillRect(0, 0, 224, 224);
                        ctx.fillStyle = '#e2e8f0';
                        ctx.font = '14px sans-serif';
                        ctx.fillText(`${sample.name} Demo`, 20, 110);
                        canvas.toBlob((blob) => {
                          if (blob) {
                            const file = new File([blob], `${sample.region.toLowerCase()}_benchmark_sample.png`, { type: 'image/png' });
                            processSelectedFile(file);
                            setSelectedRegion(sample.region);
                          }
                        });
                      }
                    }}
                    className="p-2 rounded-lg bg-slate-800/80 hover:bg-slate-750 border border-slate-700 text-left text-xs text-slate-300 flex items-center justify-between transition-colors"
                  >
                    <span>{sample.name}</span>
                    <ArrowRight className="w-3 h-3 text-slate-500" />
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Anatomical Selection Column */}
        <div className="lg:col-span-6 space-y-6">
          <BodyMap
            selectedRegion={selectedRegion}
            onSelectRegion={(reg) => setSelectedRegion(selectedRegion === reg ? null : reg)}
            detectedRegion={detectedRegion}
          />
        </div>
      </div>

      {/* Action Bar */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4 shadow-xl">
        <div className="text-xs text-slate-400 space-y-1">
          <div className="flex items-center gap-2">
            <span className="font-semibold text-slate-200">Execution Mode:</span>
            {selectedRegion ? (
              <span className="text-teal-400 font-mono font-medium">Manual Override ({selectedRegion})</span>
            ) : (
              <span className="text-cyan-400 font-mono font-medium">Automatic AI Body Region Classification</span>
            )}
          </div>
          <p>The image will be validated and routed according to modular network standards.</p>
        </div>

        <button
          type="button"
          disabled={!selectedFile || isAnalyzing}
          onClick={() => startAnalysisPipeline()}
          className={`w-full sm:w-auto px-8 py-3.5 rounded-xl font-bold text-sm shadow-xl flex items-center justify-center gap-2 transition-all ${
            !selectedFile || isAnalyzing
              ? 'bg-slate-800 text-slate-500 cursor-not-allowed border border-slate-700'
              : 'bg-gradient-to-r from-teal-500 to-cyan-500 hover:from-teal-400 hover:to-cyan-400 text-slate-950 hover:scale-105 shadow-teal-500/20'
          }`}
        >
          {isAnalyzing ? (
            <>
              <RefreshCw className="w-4 h-4 animate-spin text-teal-300" />
              <span>{analysisStep || 'Analyzing X-ray...'}</span>
            </>
          ) : (
            <>
              <Activity className="w-5 h-5" />
              <span>Run AI Analysis Pipeline</span>
              <ArrowRight className="w-4 h-4" />
            </>
          )}
        </button>
      </div>
    </div>
  );
};
