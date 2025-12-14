/**
 * Risk Management Types
 * Types for risks and compliance issues
 */

export type RiskSeverity = 'low' | 'medium' | 'high' | 'critical';
export type RiskStatus = 'open' | 'investigating' | 'mitigating' | 'in-progress' | 'resolved' | 'false_positive';
export type RiskCategory = 'reputation' | 'compliance' | 'security' | 'operational';

export interface Risk {
  _id?: string;
  id?: string;
  title: string;
  description: string;
  severity: RiskSeverity;
  category: string;
  status: RiskStatus;
  timestamp: string;
}

export interface RiskCreate {
  title: string;
  description: string;
  severity: RiskSeverity;
  category: string;
  status: RiskStatus;
}

export interface RiskUpdate {
  status?: RiskStatus;
}

export interface RiskStatistics {
  total: number;
  by_severity: {
    low: number;
    medium: number;
    high: number;
    critical: number;
  };
  by_status: {
    open: number;
    investigating: number;
    mitigating: number;
    'in-progress': number;
    resolved: number;
    false_positive: number;
  };
  by_category: {
    reputation: number;
    compliance: number;
    security: number;
    operational: number;
  };
  open_critical: number;
  open_high: number;
}