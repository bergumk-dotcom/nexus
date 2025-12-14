/**
 * Market Insights Types
 * Types for mentions, trends, and summary data from the insights API
 */

export interface SocialMention {
  _id?: string;
  id?: string;
  platform: 'twitter' | 'linkedin' | 'reddit' | 'news';
  content: string;
  author: string;
  sentiment: 'positive' | 'negative' | 'neutral';
  is_influencer: boolean;
  timestamp: string;
}

export interface MarketTrend {
  _id?: string;
  category: string;
  value: number;
  change: number;
  timestamp: string;
}

export interface SentimentAnalysis {
  positive: number;
  neutral: number;
  negative: number;
  total: number;
}

export interface MentionsSearchParams {
  query?: string;
  platform?: 'twitter' | 'linkedin' | 'reddit' | 'news';
  sentiment?: 'positive' | 'negative' | 'neutral';
  limit?: number;
}

export interface TrendData {
  date: string;
  sentiment: number;
  volume: number;
}

export interface TrendsParams {
  days?: number;
}

export interface InsightsSummary {
  social_mentions: number;
  active_risks: number;
  partner_alignments: number;
  top_keywords: string[];
  sentiment_breakdown?: {
    positive: number;
    negative: number;
    neutral: number;
  };
}