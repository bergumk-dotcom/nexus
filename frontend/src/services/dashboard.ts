import apiClient from './api';
import { DashboardSummary, DashboardTrend } from '@/types/dashboard';

const BASE_PATH = '/dashboard';

/**
 * Get dashboard summary
 */
export const getDashboardSummary = async (): Promise<DashboardSummary> => {
  const response = await apiClient.get<DashboardSummary>(`${BASE_PATH}/summary`);
  return response.data;
};

/**
 * Get dashboard trends
 */
export const getDashboardTrends = async (): Promise<DashboardTrend[]> => {
  const response = await apiClient.get<DashboardTrend[]>(`${BASE_PATH}/trends`);
  return response.data;
};