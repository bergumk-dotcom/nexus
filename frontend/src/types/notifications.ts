/**
 * Notification Types
 * Types for system notifications and alerts
 */

export enum NotificationType {
  RISK_ALERT = "risk_alert",
  PARTNER_UPDATE = "partner_update",
  INVESTMENT_OPPORTUNITY = "investment_opportunity",
  SYSTEM_ALERT = "system_alert"
}

export enum NotificationSeverity {
  INFO = "info",
  WARNING = "warning",
  CRITICAL = "critical"
}

export interface Notification {
  _id?: string;
  id?: string;
  type: NotificationType;
  title: string;
  body: string;
  severity: NotificationSeverity;
  read_at: string | null;
  created_at: string;
}

export interface NotificationList {
  items: Notification[];
  total: number;
  page: number;
  page_size: number;
  has_more: boolean;
}

export interface UnreadCount {
  count: number;
}

export interface NotificationTest {
  type: NotificationType;
  title: string;
  body: string;
  severity: NotificationSeverity;
  send_email: boolean;
  send_websocket: boolean;
}

export interface UserPreferences {
  id: string;
  user_id: string;
  email_notifications: boolean;
  in_app_notifications: boolean;
  notification_types: {
    risk_alert: boolean;
    partner_update: boolean;
    investment_opportunity: boolean;
    system_alert: boolean;
  };
  created_at: string;
  updated_at: string;
}