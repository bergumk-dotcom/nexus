/**
 * Data Sources Service
 * API calls for data source management and monitoring
 * Note: Backend endpoints for data sources are currently not implemented.
 */

import {
  DataSourceStatusResponse,
  DataSourceUsageResponse,
  RateLimitsResponse,
  ConnectionTestResult,
  CollectionStatus,
  CollectionHistoryResponse,
  TriggerCollectionResponse,
  DataSourceType,
  CollectionSource,
} from '@/types/data-sources';

/**
 * Get status of all data sources
 */
export const getDataSourceStatus = async (): Promise<DataSourceStatusResponse> => {
  console.warn('Data Sources API not implemented');
  return Promise.resolve({
    sources: [
      {
        name: 'twitter',
        status: 'active',
        is_configured: true,
        last_successful_fetch: new Date().toISOString(),
        error_count: 0,
        total_fetches: 150,
        success_rate: 100
      },
      {
        name: 'newsapi',
        status: 'active',
        is_configured: true,
        last_successful_fetch: new Date().toISOString(),
        error_count: 2,
        total_fetches: 200,
        success_rate: 99
      },
      {
        name: 'reddit',
        status: 'inactive',
        is_configured: false,
        error_count: 0,
        total_fetches: 0,
        success_rate: 0
      }
    ],
    overall_health: 'healthy',
    last_updated: new Date().toISOString()
  });
};

/**
 * Get API usage statistics
 */
export const getDataSourceUsage = async (): Promise<DataSourceUsageResponse> => {
   console.warn('Data Sources API not implemented');
   return Promise.resolve({
    usage: [
      {
        source: 'twitter',
        period: 'day',
        requests_made: 450,
        requests_limit: 500,
        usage_percentage: 90
      },
      {
        source: 'newsapi',
        period: 'day',
        requests_made: 150,
        requests_limit: 1000,
        usage_percentage: 15
      }
    ],
    total_requests: 600,
    total_cost: 0
   });
};

/**
 * Get rate limit information
 */
export const getRateLimits = async (): Promise<RateLimitsResponse> => {
  console.warn('Data Sources API not implemented');
  return Promise.resolve({
    limits: [
      {
        source: 'twitter',
        limit: 500,
        remaining: 50,
        reset_time: new Date(Date.now() + 3600000).toISOString(),
        is_limited: false
      },
      {
        source: 'newsapi',
        limit: 1000,
        remaining: 850,
        reset_time: new Date(Date.now() + 7200000).toISOString(),
        is_limited: false
      }
    ],
    any_limited: false
  });
};

/**
 * Test connection to a specific data source
 */
export const testDataSourceConnection = async (
  source: DataSourceType
): Promise<ConnectionTestResult> => {
  console.warn('Data Sources API not implemented');
  return Promise.resolve({
    source: source,
    success: true,
    message: `Connected to ${source} successfully`,
    response_time_ms: 120,
    tested_at: new Date().toISOString()
  });
};

/**
 * Get current collection status
 */
export const getCollectionStatus = async (): Promise<CollectionStatus> => {
   console.warn('Data Sources API not implemented');
   return Promise.resolve({
     is_running: false
   });
};

/**
 * Get collection history
 */
export const getCollectionHistory = async (
  page: number = 1,
  page_size: number = 20
): Promise<CollectionHistoryResponse> => {
  console.warn('Data Sources API not implemented');
  return Promise.resolve({
    history: [],
    total: 0,
    page: page,
    page_size: page_size
  });
};

/**
 * Trigger manual data collection
 */
export const triggerCollection = async (
  source: CollectionSource = 'all',
  force: boolean = false
): Promise<TriggerCollectionResponse> => {
   console.warn('Data Sources API not implemented');
   return Promise.resolve({
     task_id: 'mock-task-id',
     message: 'Collection triggered successfully',
     estimated_duration: '5m'
   });
};