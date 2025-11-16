import { ref, computed } from 'vue'
import apiService from '@/services/api.service'

export class DashboardViewModel {
  constructor() {
    this.members = ref([])
    this.stats = ref({
      total_members: 0,
      active_members: 0,
      expiring_soon: 0,
      inactive_members: 0,
      today_appointments: 0
    })
    this.loading = ref(false)
    this.searchQuery = ref('')
    this.statusFilter = ref('')
    this.showAddModal = ref(false)
    this.selectedMember = ref(null)
    this.error = ref(null)
  }

  // Computed
  get filteredMembers() {
    return computed(() => {
      let filtered = this.members.value

      if (this.searchQuery.value) {
        const query = this.searchQuery.value.toLowerCase()
        filtered = filtered.filter(m => 
          m.full_name.toLowerCase().includes(query) ||
          m.email?.toLowerCase().includes(query)
        )
      }

      if (this.statusFilter.value) {
        filtered = filtered.filter(m => m.status === this.statusFilter.value)
      }

      return filtered
    })
  }

  // Methods
  async fetchMembers() {
    this.loading.value = true
    this.error.value = null
    try {
      const response = await apiService.getMembers({
        search: this.searchQuery.value,
        status: this.statusFilter.value
      })
      this.members.value = response.data
    } catch (err) {
      this.error.value = err.response?.data?.message || 'Failed to fetch members'
    } finally {
      this.loading.value = false
    }
  }

  async fetchStats() {
    try {
      const response = await apiService.getStats()
      this.stats.value = response.data
    } catch (err) {
      console.error('Failed to fetch stats:', err)
    }
  }

  async createMember(memberData) {
    try {
      await apiService.createMember(memberData)
      await this.fetchMembers()
      await this.fetchStats()
      this.showAddModal.value = false
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to create member' 
      }
    }
  }

  async updateMember(id, memberData) {
    try {
      await apiService.updateMember(id, memberData)
      await this.fetchMembers()
      await this.fetchStats()
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to update member' 
      }
    }
  }

  async deleteMember(id) {
    try {
      await apiService.deleteMember(id)
      await this.fetchMembers()
      await this.fetchStats()
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to delete member' 
      }
    }
  }

  getStatusBadgeClass(status) {
    const classes = {
      'active': 'badge-active',
      'inactive': 'badge-inactive',
      'expiring-soon': 'badge-expiring'
    }
    return classes[status] || 'badge'
  }

  getStatusText(status) {
    const texts = {
      'active': 'Active',
      'inactive': 'Inactive',
      'expiring-soon': 'Expiring Soon'
    }
    return texts[status] || status
  }

  openAddModal() {
    this.selectedMember.value = null
    this.showAddModal.value = true
  }

  openEditModal(member) {
    this.selectedMember.value = member
    this.showAddModal.value = true
  }

  closeModal() {
    this.showAddModal.value = false
    this.selectedMember.value = null
  }

  async initialize() {
    await Promise.all([
      this.fetchMembers(),
      this.fetchStats()
    ])
  }
}
