import api from './api';
import {
  Notification,
  NotificationList,
  UnreadCount,
  NotificationTest,
  UserPreferences
} from '@/types/notifications';

/**
 * Get user's notifications with pagination
 */
export const getNotifications = async (
  page: number = 1,
  pageSize: number = 50,
  unreadOnly: boolean = false
): Promise<NotificationList> => {
  const response = await api.get<NotificationList>('/notifications', {
    params: {
      page,
      page_size: pageSize,
      unread_only: unreadOnly
    }
  });
  return response.data;
};

/**
 * Get count of unread notifications
 */
export const getUnreadCount = async (): Promise<number> => {
  const response = await api.get<UnreadCount>('/notifications/unread-count');
  return response.data.count;
};

/**
 * Mark a notification as read
 */
export const markAsRead = async (notificationId: string): Promise<Notification> => {
  const response = await api.patch<Notification>(`/notifications/${notificationId}/read`);
  return response.data;
};

/**
 * Mark all notifications as read
 */
export const markAllAsRead = async (): Promise<{ message: string }> => {
  const response = await api.post<{ message: string }>('/notifications/mark-all-read');
  return response.data;
};

/**
 * Delete a notification
 */
export const deleteNotification = async (notificationId: string): Promise<{ message: string }> => {
  const response = await api.delete<{ message: string }>(`/notifications/${notificationId}`);
  return response.data;
};

/**
 * Send a test notification
 * Note: This endpoint might not exist in the backend yet, keeping mock/placeholder or checking implementation.
 * Based on backend routes, this is not implemented. Keeping as mock or removing if not needed.
 * For now, retaining the mock behavior for frontend testing if needed, or noting it's not connected.
 */
export const sendTestNotification = async (testData: NotificationTest): Promise<Notification> => {
  // const response = await api.post('/notifications/test', testData);
  // return response.data;
  console.warn('Test notification API not implemented');
  return Promise.resolve({
    id: 'test-notification',
    type: testData.type,
    title: testData.title,
    body: testData.body,
    severity: testData.severity,
    read_at: null,
    created_at: new Date().toISOString()
  });
};

/**
 * Get user's notification preferences
 * Note: Endpoints for preferences were not seen in backend/routes/notifications.py.
 * Keeping mocks.
 */
export const getPreferences = async (): Promise<UserPreferences> => {
  // const response = await api.get('/preferences');
  // return response.data;
  console.warn('Preferences API not implemented');
  return Promise.resolve({
    id: 'user-pref-1',
    user_id: 'current-user',
    email_notifications: true,
    in_app_notifications: true,
    notification_types: {
      risk_alert: true,
      partner_update: true,
      investment_opportunity: true,
      system_alert: true
    },
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString()
  });
};

/**
 * Update user's notification preferences
 */
export const updatePreferences = async (
  preferences: Partial<Pick<UserPreferences, 'email_notifications' | 'in_app_notifications' | 'notification_types'>>
): Promise<UserPreferences> => {
  // const response = await api.patch('/preferences', preferences);
  // return response.data;
  console.warn('Preferences API not implemented');
  const current = await getPreferences();
  return Promise.resolve({
    ...current,
    ...preferences,
    updated_at: new Date().toISOString()
  });
};

/**
 * Reset preferences to defaults
 */
export const resetPreferences = async (): Promise<UserPreferences> => {
  // const response = await api.post('/preferences/reset');
  // return response.data;
  console.warn('Preferences API not implemented');
  return Promise.resolve({
    id: 'user-pref-1',
    user_id: 'current-user',
    email_notifications: true,
    in_app_notifications: true,
    notification_types: {
      risk_alert: true,
      partner_update: true,
      investment_opportunity: true,
      system_alert: true
    },
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString()
  });
};