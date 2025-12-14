export interface DashboardSummary {
  social_mentions: number;
  active_risks: number;
  partner_alignments: number;
  top_keywords: string[];
}

export interface DashboardTrend {
  date: string; // ISO 8601
  sentiment: number;
  volume: number;
}