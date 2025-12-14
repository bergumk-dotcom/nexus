/**
 * Social Media Monitoring Types
 * Types for social mentions and analysis
 */

export enum SentimentType {
  POSITIVE = "positive",
  NEGATIVE = "negative",
  NEUTRAL = "neutral"
}

export enum PlatformType {
  TWITTER = "twitter",
  LINKEDIN = "linkedin",
  REDDIT = "reddit",
  NEWS = "news"
}

export interface SocialMention {
  _id?: string;
  id?: string;
  platform: PlatformType;
  content: string;
  author: string;
  sentiment: SentimentType;
  is_influencer: boolean;
  timestamp: string;
}

export interface SocialMentionsParams {
  platform?: PlatformType;
  sentiment?: SentimentType;
  query?: string;
  limit?: number;
}