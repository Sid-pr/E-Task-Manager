import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

client.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

export const authAPI = {
  signup: (email, password, name) =>
    client.post('/auth/signup', { email, password, name }),
  login: (email, password) =>
    client.post('/auth/login', { email, password }),
  logout: () => client.post('/auth/logout'),
  me: () => client.get('/auth/me'),
};

export const projectsAPI = {
  getAll: () => client.get('/projects'),
  create: (name, description) =>
    client.post('/projects', { name, description }),
  getById: (id) => client.get(`/projects/${id}`),
  update: (id, name, description) =>
    client.put(`/projects/${id}`, { name, description }),
  delete: (id) => client.delete(`/projects/${id}`),
  addMember: (id, userEmail, role = 'Member') =>
    client.post(`/projects/${id}/members`, { user_email: userEmail, role }),
  removeMember: (id, userId) =>
    client.delete(`/projects/${id}/members/${userId}`),
};

export const tasksAPI = {
  getProjectTasks: (projectId) =>
    client.get(`/projects/${projectId}/tasks`),
  create: (projectId, title, description, assignedToId, priority, dueDate) =>
    client.post(`/projects/${projectId}/tasks`, {
      title,
      description,
      assigned_to_id: assignedToId,
      priority,
      due_date: dueDate,
    }),
  getById: (id) => client.get(`/tasks/${id}`),
  update: (id, title, description, priority, dueDate, assignedToId) =>
    client.put(`/tasks/${id}`, {
      title,
      description,
      priority,
      due_date: dueDate,
      assigned_to_id: assignedToId,
    }),
  updateStatus: (id, status) =>
    client.patch(`/tasks/${id}/status`, { status }),
  delete: (id) => client.delete(`/tasks/${id}`),
  getDashboard: () => client.get('/dashboard'),
};

export default client;
