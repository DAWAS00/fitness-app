import { defineStore } from 'pinia'
import { ref } from 'vue'
import axios from 'axios'

export const useMembersStore = defineStore('members', () => {
  const members = ref([])
  const loading = ref(false)
  const error = ref(null)
  
  const fetchMembers = async (search = '', status = '') => {
    loading.value = true
    error.value = null
    
    try {
      const params = {}
      if (search) params.search = search
      if (status) params.status = status
      
      const response = await axios.get('/api/members', { params })
      members.value = response.data
      return { success: true }
    } catch (err) {
      error.value = err.response?.data?.message || 'Failed to fetch members'
      return { success: false, message: error.value }
    } finally {
      loading.value = false
    }
  }
  
  const createMember = async (memberData) => {
    try {
      const response = await axios.post('/api/members', memberData)
      await fetchMembers()
      return { success: true, data: response.data }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to create member' 
      }
    }
  }
  
  const updateMember = async (id, memberData) => {
    try {
      await axios.put(`/api/members/${id}`, memberData)
      await fetchMembers()
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to update member' 
      }
    }
  }
  
  const deleteMember = async (id) => {
    try {
      await axios.delete(`/api/members/${id}`)
      await fetchMembers()
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to delete member' 
      }
    }
  }
  
  return {
    members,
    loading,
    error,
    fetchMembers,
    createMember,
    updateMember,
    deleteMember
  }
})
