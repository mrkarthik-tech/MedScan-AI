import axios from 'axios';
import { AnalysisResponse, AnalysisSummary, ModelCard, PlatformStats, BodyRegionResult } from '../types';

const API_BASE = '/api/v1';

export const api = {
  async analyzeXray(file: File, manualRegion?: string): Promise<AnalysisResponse> {
    const formData = new FormData();
    formData.append('file', file);
    if (manualRegion) {
      formData.append('manual_region', manualRegion);
    }
    const response = await axios.post<AnalysisResponse>(`${API_BASE}/analyze`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  async detectBodyRegionOnly(file: File): Promise<BodyRegionResult> {
    const formData = new FormData();
    formData.append('file', file);
    const response = await axios.post<BodyRegionResult>(`${API_BASE}/body-region`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  async getModels(): Promise<ModelCard[]> {
    const response = await axios.get<ModelCard[]>(`${API_BASE}/models`);
    return response.data;
  },

  async getHistory(region?: string): Promise<AnalysisSummary[]> {
    const params = region ? { region } : {};
    const response = await axios.get<AnalysisSummary[]>(`${API_BASE}/history`, { params });
    return response.data;
  },

  async getAnalysisDetail(id: string): Promise<any> {
    const response = await axios.get<any>(`${API_BASE}/history/${id}`);
    return response.data;
  },

  async deleteAnalysis(id: string): Promise<void> {
    await axios.delete(`${API_BASE}/history/${id}`);
  },

  async getStats(): Promise<PlatformStats> {
    const response = await axios.get<PlatformStats>(`${API_BASE}/stats`);
    return response.data;
  },

  getReportPdfUrl(id: string): string {
    return `${API_BASE}/reports/${id}/pdf`;
  }
};
