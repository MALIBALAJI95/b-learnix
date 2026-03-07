import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  }
});

/**
 * Query the RAG API for AI tool recommendations
 * @param {Object} params - Query parameters
 * @param {string} params.query - User's query
 * @param {string} params.subject - Subject filter
 * @param {string} params.grade_level - Grade level filter
 * @param {string} params.goal - Teaching goal filter
 * @returns {Promise<Object>} - { success: boolean, data?: Object, error?: string }
 */
export const queryAPI = async ({ query, subject = '', grade_level = '', goal = '' }) => {
  try {
    const response = await apiClient.post('/api/v1/query', {
      query,
      subject: subject || undefined,
      grade_level: grade_level || undefined,
      goal: goal || undefined
    });

    return {
      success: true,
      data: response.data
    };
  } catch (error) {
    console.error('API Error:', error);

    let errorMessage = 'Failed to process your query';
    
    if (error.response?.data?.detail) {
      errorMessage = error.response.data.detail;
    } else if (error.response?.status === 422) {
      errorMessage = 'Invalid input. Please check your query.';
    } else if (error.message === 'Network Error') {
      errorMessage = 'Network error. Is the API server running?';
    } else if (error.code === 'ECONNABORTED') {
      errorMessage = 'Request timeout. Please try again.';
    }

    return {
      success: false,
      error: errorMessage
    };
  }
};

/**
 * Check API health status
 * @returns {Promise<Object>} - Health status
 */
export const checkHealth = async () => {
  try {
    const response = await apiClient.get('/api/v1/health');
    return response.data;
  } catch (error) {
    console.error('Health check failed:', error);
    return null;
  }
};

/**
 * Check API readiness
 * @returns {Promise<Object>} - Readiness status
 */
export const checkReadiness = async () => {
  try {
    const response = await apiClient.get('/api/v1/ready');
    return response.data;
  } catch (error) {
    console.error('Readiness check failed:', error);
    return null;
  }
};

export default apiClient;
