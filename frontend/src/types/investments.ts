/**
 * AI Investments Types
 * Types for AI-identified investment opportunities
 */

export interface Investment {
  _id?: string;
  id?: string;
  technology: string;
  investment_amount: number;
  roi: number;
  maturity_level: string;
  timestamp: string;
}

export interface InvestmentCreate {
  technology: string;
  investment_amount: number;
  roi: number;
  maturity_level: string;
}