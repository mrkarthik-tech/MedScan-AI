export interface BodyRegionResult {
  label: string;
  confidence: number;
  probabilities: Record<string, number>;
  requires_confirmation: boolean;
  manual_override?: boolean;
  model_version: string;
}

export interface SpecializedModelInfo {
  name: string;
  version: string;
  task: string;
  architecture: string;
  multi_label: boolean;
}

export interface PredictionResult {
  label?: string;
  top_label?: string;
  probability?: number;
  top_probability?: number;
  probabilities: Record<string, number>;
}

export interface ExplainabilityResult {
  available: boolean;
  target_class?: string;
  overlay_base64?: string;
  disclaimer: string;
}

export interface AnalysisResponse {
  analysis_id: string;
  created_at: string;
  is_supported: boolean;
  body_region: BodyRegionResult;
  model?: SpecializedModelInfo;
  prediction?: PredictionResult;
  explainability?: ExplainabilityResult;
  processing_time_ms: number;
  unsupported_message?: string;
  disclaimer: string;
}

export interface AnalysisSummary {
  id: string;
  created_at: string;
  body_region: string;
  body_region_confidence: number;
  model_name?: string;
  model_version?: string;
  prediction?: string;
  probability?: number;
  processing_time_ms: number;
  is_supported: boolean;
  image_reference?: string;
}

export interface ModelCard {
  model_id: string;
  model_name: string;
  version: string;
  task: string;
  architecture: string;
  dataset: string;
  input_size: number[];
  classes: string[];
  metrics: {
    accuracy?: number;
    macro_sensitivity?: number;
    macro_specificity?: number;
    macro_f1?: number;
    roc_auc?: number;
  };
  limitations: string;
  explainability_supported: boolean;
}

export interface PlatformStats {
  total_analyses: number;
  supported_analyses: number;
  unsupported_analyses: number;
  average_processing_time_ms: number;
  body_region_distribution: Record<string, number>;
  prediction_distribution: Record<string, number>;
  model_usage: Record<string, number>;
}
