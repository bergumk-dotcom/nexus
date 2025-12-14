/**
 * Market Insights Service
 * API calls for market insights, mentions, trends, and summary data
 */

import apiClient from './api';
import {
  SocialMention,
  MentionsSearchParams,
  TrendData,
  TrendsParams,
  InsightsSummary,
  MarketTrend,
  SentimentAnalysis,
} from '@/types/insights';

const SOCIAL_PATH = '';
const DASHBOARD_PATH = '/dashboard';
const MARKET_PATH = '/market';

/**
 * Get market trends
 */
export const getMarketTrends = async (): Promise<MarketTrend[]> => {
  const response = await apiClient.get<MarketTrend[]>(`${MARKET_PATH}/trends`);
  return response.data;
};

/**
 * Get sentiment analysis
 */
export const getSentimentAnalysis = async (): Promise<SentimentAnalysis> => {
  const response = await apiClient.get<SentimentAnalysis>(`${MARKET_PATH}/sentiment`);
  return response.data;
};

/**
 * Search social mentions
 */
export const searchMentions = async (
  params: MentionsSearchParams
): Promise<SocialMention[]> => {
  // Filter out undefined or empty string values to prevent 422 errors
  const cleanParams = Object.fromEntries(
    Object.entries(params).filter(([_, v]) => v !== undefined && v !== '')
  );

  const response = await apiClient.get<SocialMention[]>(`${SOCIAL_PATH}/social-mentions`, {
    params: cleanParams,
  });
  return response.data;
};

/**
 * Get sentiment trends over time
 */
export const getTrends = async (params?: TrendsParams): Promise<TrendData[]> => {
  const response = await apiClient.get<TrendData[]>(`${DASHBOARD_PATH}/trends`, {
    params,
  });
  return response.data;
};

/**
 * Get dashboard summary with aggregated statistics
 */
export const getSummary = async (): Promise<InsightsSummary> => {
  const response = await apiClient.get<InsightsSummary>(`${DASHBOARD_PATH}/summary`);
  return response.data;
};