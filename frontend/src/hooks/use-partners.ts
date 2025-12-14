/**
 * Partners Data Hooks
 * Custom hooks for fetching partner data
 */

import { useState, useEffect } from 'react';
import { getPartners } from '@/services/partners';
import {
  Partner,
} from '@/types/partners';
import { ApiError } from '@/types/auth';

interface UseDataResult<T> {
  data: T | null;
  loading: boolean;
  error: ApiError | null;
  refetch: () => void;
}

/**
 * Hook to fetch all partners
 */
export const usePartners = (): UseDataResult<Partner[]> => {
  const [data, setData] = useState<Partner[] | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<ApiError | null>(null);

  const fetchData = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = await getPartners();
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