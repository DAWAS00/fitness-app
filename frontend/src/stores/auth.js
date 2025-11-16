import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import axios from 'axios'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || null)
  const admin = ref(JSON.parse(localStorage.getItem('admin') || 'null'))
  
  const isAuthenticated = computed(() => !!token.value)
  const isFullAccess = computed(() => admin.value?.role === 'full-access')
  
  const login = async (credentials) => {
    try {
      const response = await axios.post('/api/auth/login', credentials)
      token.value = response.data.token
      admin.value = response.data.admin
      
      localStorage.setItem('token', response.data.token)
      localStorage.setItem('admin', JSON.stringify(response.data.admin))
      
      // Set default authorization header
      axios.defaults.headers.common['Authorization'] = `Bearer ${response.data.token}`
      
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        message: error.response?.data?.message || 'Login failed' 
      }
    }
  }
  
  const logout = () => {
    token.value = null
    admin.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('admin')
    delete axios.defaults.headers.common['Authorization']
  }
  
  const checkAuth = () => {
    if (token.value) {
      axios.defaults.headers.common['Authorization'] = `Bearer ${token.value}`
    }
  }
  
  return {
    token,
    admin,
    isAuthenticated,
    isFullAccess,
    login,
    logout,
    checkAuth
  }
})
