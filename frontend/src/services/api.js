/**
 * API Service
 * 封装所有后端 API 调用
 */

import axios from 'axios';

// API 基础 URL
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// 创建 axios 实例
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  withCredentials: false,
});

// 认证信息存储
let authCredentials = null;

export const setAuth = (username, password) => {
  authCredentials = { username, password };
  localStorage.setItem('auth', JSON.stringify(authCredentials));
};

export const clearAuth = () => {
  authCredentials = null;
  localStorage.removeItem('auth');
};

export const getAuth = () => {
  if (!authCredentials) {
    const stored = localStorage.getItem('auth');
    if (stored) {
      authCredentials = JSON.parse(stored);
    }
  }
  return authCredentials;
};

// 请求拦截器：添加 Basic Auth
api.interceptors.request.use(
  (config) => {
    const auth = getAuth();
    if (auth) {
      const token = btoa(`${auth.username}:${auth.password}`);
      config.headers['Authorization'] = `Basic ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器：处理错误
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      clearAuth();
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ============================================================================
// 认证相关 API
// ============================================================================

/**
 * 用户登录
 */
export const login = async (username, password) => {
  try {
    const token = btoa(`${username}:${password}`);
    const response = await axios.get(`${API_BASE_URL}/api/auth/check/`, {
      headers: {
        'Authorization': `Basic ${token}`
      }
    });
    
    setAuth(username, password);
    
    return {
      success: true,
      user: { username }
    };
  } catch (error) {
    throw new Error('用户名或密码错误');
  }
};

/**
 * 用户注册
 */
export const register = async (userData) => {
  try {
    const response = await axios.post(`${API_BASE_URL}/api/auth/register/`, userData);
    return response.data;
  } catch (error) {
    throw error.response?.data || { message: '注册失败' };
  }
};

/**
 * 用户登出
 */
export const logout = () => {
  clearAuth();
  window.location.href = '/login';
};

/**
 * 检查是否已登录
 */
export const isAuthenticated = () => {
  return getAuth() !== null;
};

// ============================================================================
// 宠物管理 API
// ============================================================================

/**
 * 获取宠物列表
 */
export const getPets = async () => {
  const response = await api.get('/api/pets/');
  return response.data;
};

/**
 * 创建宠物
 */
export const createPet = async (petData) => {
  const response = await api.post('/api/pets/', petData);
  return response.data;
};

/**
 * 更新宠物
 */
export const updatePet = async (petId, petData) => {
  const response = await api.put(`/api/pets/${petId}/`, petData);
  return response.data;
};

/**
 * 删除宠物
 */
export const deletePet = async (petId) => {
  const response = await api.delete(`/api/pets/${petId}/`);
  return response.data;
};

// ============================================================================
// 预测评估 API
// ============================================================================

/**
 * 执行预测
 */
export const predict = async (predictionData) => {
  const response = await api.post('/api/predictions/predict/', predictionData);
  return response.data;
};

/**
 * 获取预测历史
 */
export const getPredictions = async (page = 1, pageSize = 20) => {
  const response = await api.get('/api/predictions/', {
    params: { page, page_size: pageSize }
  });
  return response.data;
};

/**
 * 获取单个预测详情
 */
export const getPredictionDetail = async (predictionId) => {
  const response = await api.get(`/api/predictions/${predictionId}/`);
  return response.data;
};

/**
 * 获取统计数据
 */
export const getStatistics = async () => {
  const response = await api.get('/api/predictions/statistics/');
  return response.data;
};

// ============================================================================
// 宠物健康数据查询 API
// ============================================================================

/**
 * 获取指定宠物的预测历史
 */
export const getPetPredictions = async (petId) => {
  const response = await api.get(`/api/predictions/by_pet/?pet_id=${petId}`);
  return response.data;
};

/**
 * 获取指定宠物的统计数据
 */
export const getPetStatistics = async (petId) => {
  const response = await api.get(`/api/predictions/pet_statistics/?pet_id=${petId}`);
  return response.data;
};

/**
 * 获取我所有宠物的健康摘要
 */
export const getMyPetsSummary = async () => {
  const response = await api.get(`/api/predictions/my_pets_summary/`);
  return response.data;
};

// ============================================================================
// 导出默认对象
// ============================================================================

export default api;
