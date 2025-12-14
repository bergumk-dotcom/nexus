/**
 * Partner Management Service
 * API calls for managing partners and their metrics
 */

import apiClient from './api';
import {
  Partner,
} from '@/types/partners';

const BASE_PATH = '/partners';

/**
 * Get all partners
 */
export const getPartners = async (): Promise<Partner[]> => {
  const response = await apiClient.get<Partner[]>(BASE_PATH);
  return response.data;
};
