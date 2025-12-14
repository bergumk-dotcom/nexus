/**
 * Social Media Monitoring Service
 * API calls for social mentions and analysis
 */

import apiClient from './api';
import {
  SocialMention,
  SocialMentionsParams,
} from '@/types/social';

const BASE_PATH = '/social-mentions';

/**
 * Get social mentions with filtering
 */
export const searchMentions = async (params: SocialMentionsParams): Promise<SocialMention[]> => {
  const response = await apiClient.get<SocialMention[]>(BASE_PATH, { params });
  return response.data;
};