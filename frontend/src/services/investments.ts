/**
 * AI Investments Service
 * API calls for managing AI-identified investment opportunities
 */

import apiClient from './api';
import {
  Investment,
  InvestmentCreate,
} from '@/types/investments';

const BASE_PATH = '/investments';

/**
 * Get investment opportunities
 */
export const getInvestments = async (): Promise<Investment[]> => {
  const response = await apiClient.get<Investment[]>(BASE_PATH);
  return response.data;
};

/**
 * Create a new investment opportunity
 */
export const createInvestment = async (
  data: InvestmentCreate
): Promise<Investment> => {
  const response = await apiClient.post<Investment>(BASE_PATH, data);
  return response.data;
};