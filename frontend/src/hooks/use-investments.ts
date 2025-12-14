/**
 * Investments Data Hooks
 * Custom hooks for fetching AI investment data
 */

import { useState, useEffect } from 'react';
import { getInvestments } from '@/services/investments';
import { Investment } from '@/types/investments';
import { ApiError } from '@/types/auth';

interface UseDataResult<T> {
  data: T | null;
  loading: boolean;
  error: ApiError | null;
  refetch: () => void;
}

/**
 * Hook to fetch all investments
 */
export const useInvestments = (): UseDataResult<Investment[]> => {
  const [data, setData] = useState<Investment[] | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = await getInvestments();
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