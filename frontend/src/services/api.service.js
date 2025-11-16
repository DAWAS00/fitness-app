import axios from 'axios'

const API_BASE_URL = '/api'

class ApiService {
  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json'
      }
    })

    // Add token to requests
    this.client.interceptors.request.use(config => {
      const token = localStorage.getItem('token')
      if (token) {
        config.headers.Authorization = `Bearer ${token}`
      }
      return config
    })

    // Handle errors
    this.client.interceptors.response.use(
      response => response,
      error => {
        if (error.response?.status === 401) {
          localStorage.removeItem('token')
          localStorage.removeItem('admin')
          window.location.href = '/login'
        }
        return Promise.reject(error)
      }
    )
  }

  // Auth
  async login(credentials) {
    return this.client.post('/auth/login', credentials)
  }

  async register(data) {
    return this.client.post('/auth/register', data)
  }

  // Members
  async getMembers(params) {
    return this.client.get('/members', { params })
  }

  async getMember(id) {
    return this.client.get(`/members/${id}`)
  }

  async createMember(data) {
    return this.client.post('/members', data)
  }

  async updateMember(id, data) {
    return this.client.put(`/members/${id}`, data)
  }

  async deleteMember(id) {
    return this.client.delete(`/members/${id}`)
  }

  // Evaluations
  async getEvaluations(memberId) {
    return this.client.get(`/evaluations/${memberId}`)
  }

  async createEvaluation(data) {
    return this.client.post('/evaluations', data)
  }

  // Programs
  async getPrograms(memberId) {
    return this.client.get(`/programs/${memberId}`)
  }

  async createProgram(data) {
    return this.client.post('/programs', data)
  }

  // Appointments
  async getAppointments(params) {
    return this.client.get('/appointments', { params })
  }

  async createAppointment(data) {
    return this.client.post('/appointments', data)
  }

  async updateAppointment(id, data) {
    return this.client.put(`/appointments/${id}`, data)
  }

  // Stats
  async getStats() {
    return this.client.get('/stats')
  }
}

export default new ApiService()
