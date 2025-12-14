/**
 * Partner Management Types
 * Types for partners and their metrics
 */

export enum EngagementLevel {
  LOW = "low",
  MEDIUM = "medium",
  HIGH = "high"
}

export interface Partner {
  _id?: string;
  id?: string;
  partner_name: string;
  satisfaction_score: number;
  alignment_score: number;
  engagement_level: EngagementLevel;
  last_updated: string;
}

export interface PartnerMetric {
  id: string;
  partner_id: string;
  metric_name: string;
  metric_value: number;
  recorded_at: string;
  notes?: string;
  created_at: string;
}

export interface PartnerMetricCreate {
  metric_name: string;
  metric_value: number;
  recorded_at: string;
  notes?: string;
}

export interface PartnerMetricsParams {
  limit?: number;
}