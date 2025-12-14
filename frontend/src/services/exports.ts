/**
 * Exports Service
 * API calls for exporting data in various formats
 * Note: Backend endpoints for exports are currently not implemented.
 */

// import apiClient from './api';

// const BASE_PATH = '/api/v1/export';

/**
 * Export format types
 */
export type ExportFormat = 'csv' | 'excel' | 'json';

/**
 * Export mentions data
 */
export const exportMentions = async (
  format: ExportFormat = 'csv',
  filters?: Record<string, any>
): Promise<void> => {
  console.warn('Export functionality is not yet implemented on the backend.');
  // Mock success for UI feedback
  return Promise.resolve();
};

/**
 * Export risks data
 */
export const exportRisks = async (
  format: ExportFormat = 'csv',
  filters?: Record<string, any>
): Promise<void> => {
  console.warn('Export functionality is not yet implemented on the backend.');
  return Promise.resolve();
};

/**
 * Export partners data
 */
export const exportPartners = async (
  format: ExportFormat = 'csv',
  filters?: Record<string, any>
): Promise<void> => {
  console.warn('Export functionality is not yet implemented on the backend.');
  return Promise.resolve();
};

/**
 * Export investments data
 */
export const exportInvestments = async (
  format: ExportFormat = 'csv',
  filters?: Record<string, any>
): Promise<void> => {
  console.warn('Export functionality is not yet implemented on the backend.');
  return Promise.resolve();
};