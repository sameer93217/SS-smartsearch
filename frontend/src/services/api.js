import axios from 'axios';

const API_BASE_URL = `${process.env.REACT_APP_BACKEND_URL}/api`;

// Create axios instance with default config
const axiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
axiosInstance.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Auth API
export const authAPI = {
  register: (data) => axiosInstance.post('/auth/register', data),
  login: (data) => axiosInstance.post('/auth/login', data),
  getMe: () => axiosInstance.get('/auth/me'),
  updateProfile: (data) => axiosInstance.put('/auth/update', data),
  changePassword: (data) => axiosInstance.put('/auth/change-password', data),
};

// Products API
export const productsAPI = {
  getAll: (params) => axiosInstance.get('/products', { params }),
  getById: (id) => axiosInstance.get(`/products/${id}`),
};

// Cart API
export const cartAPI = {
  get: () => axiosInstance.get('/cart'),
  update: (items) => axiosInstance.post('/cart', { items }),
  clear: () => axiosInstance.delete('/cart'),
};

// Orders API
export const ordersAPI = {
  create: (data) => axiosInstance.post('/orders', data),
  getAll: (params) => axiosInstance.get('/orders', { params }),
  getById: (id) => axiosInstance.get(`/orders/${id}`),
};

// Testimonials API
export const testimonialsAPI = {
  getAll: () => axiosInstance.get('/testimonials'),
  create: (data) => axiosInstance.post('/testimonials', data),
};

// Gallery API
export const galleryAPI = {
  getAll: () => axiosInstance.get('/gallery'),
};

// Company Info API
export const companyInfoAPI = {
  get: () => axiosInstance.get('/company-info'),
};

export default axiosInstance;
