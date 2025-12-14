/**
 * Risk Management Service
 * API calls for managing risks and compliance issues
 */

import apiClient from './api';
import {
  Risk,
  RiskCreate,
  RiskStatistics,
} from '@/types/risks';

const BASE_PATH = '/risks';

/**
 * Get risks
 */
export const getRisks = async (): Promise<Risk[]> => {
  const response = await apiClient.get<Risk[]>(BASE_PATH);
  return response.data;
};

/**
 * Get risk statistics
 */
export const getRiskStatistics = async (): Promise<RiskStatistics> => {
  const response = await apiClient.get<RiskStatistics>(`${BASE_PATH}/statistics`);
  return response.data;
};

/**
 * Create a new risk
 */
export const createRisk = async (data: RiskCreate): Promise<Risk> => {
  const response = await apiClient.post<Risk>(BASE_PATH, data);
  return response.data;
};