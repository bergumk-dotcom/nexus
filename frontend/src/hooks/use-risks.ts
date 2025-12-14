/**
 * Risks Data Hooks
 * Custom hooks for fetching risk management data
 */

import { useState, useEffect } from 'react';
import { getRisks, getRiskStatistics } from '@/services/risks';
import {
  Risk,
  RiskStatistics,
} from '@/types/risks';
import { ApiError } from '@/types/auth';

interface UseDataResult<T> {
  data: T | null;
  loading: boolean;
  error: ApiError | null;
  refetch: () => void;
}

/**
 * Hook to fetch all risks
 */
export const useRisks = (): UseDataResult<Risk[]> => {
  const [data, setData] = useState<Risk[] | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = await getRisks();
      setData(result);
    } catch (err) {
      setError(err as ApiError);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  return { data, loading, error, refetch: fetchData };
};

/**
 * Hook to fetch risk statistics
 */
export const useRiskStatistics = (): UseDataResult<RiskStatistics> => {
  const [data, setData] = useState<RiskStatistics | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = await getRiskStatistics();
      setData(result);
    } catch (err) {
      setError(err as ApiError);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData();
  }, []);

  return { data, loading, error, refetch: fetchData };
};