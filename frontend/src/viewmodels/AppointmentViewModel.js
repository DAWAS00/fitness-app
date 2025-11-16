import { ref, computed } from 'vue'
import apiService from '@/services/api.service'
import { format, startOfMonth, endOfMonth, eachDayOfInterval, isSameDay, addMonths, subMonths } from 'date-fns'

export class AppointmentViewModel {
  constructor() {
    this.appointments = ref([])
    this.members = ref([])
    this.currentDate = ref(new Date())
    this.selectedDate = ref(new Date())
    this.viewMode = ref('month') // month, week, day
    this.showAddModal = ref(false)
    this.loading = ref(false)
    this.error = ref(null)
  }

  // Computed
  get calendarDays() {
    return computed(() => {
      const start = startOfMonth(this.currentDate.value)
      const end = endOfMonth(this.currentDate.value)
      return eachDayOfInterval({ start, end })
    })
  }

  get appointmentsForSelectedDate() {
    return computed(() => {
      return this.appointments.value.filter(apt => 
        isSameDay(new Date(apt.appointment_date), this.selectedDate.value)
      )
    })
  }

  get currentMonthYear() {
    return computed(() => format(this.currentDate.value, 'MMMM yyyy'))
  }

  // Methods
  async fetchAppointments() {
    this.loading.value = true
    this.error.value = null
    try {
      const start = startOfMonth(this.currentDate.value)
      const end = endOfMonth(this.currentDate.value)
      
      const response = await apiService.getAppointments({
        start_date: format(start, 'yyyy-MM-dd'),
        end_date: format(end, 'yyyy-MM-dd')
      })
      this.appointments.value = response.data
    } catch (err) {
      this.error.value = err.response?.data?.message || 'Failed to fetch appointments'
    } finally {
      this.loading.value = false
    }
  }

  async fetchMembers() {
    try {
      const response = await apiService.getMembers({})
      this.members.value = response.data
    } catch (err) {
      console.error('Failed to fetch members:', err)
    }
  }

  async createAppointment(appointmentData) {
    try {
      await apiService.createAppointment(appointmentData)
      await this.fetchAppointments()
      this.showAddModal.value = false
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to create appointment' 
      }
    }
  }

  async updateAppointmentStatus(id, status) {
    try {
      await apiService.updateAppointment(id, { status })
      await this.fetchAppointments()
      return { success: true }
    } catch (err) {
      return { 
        success: false, 
        message: err.response?.data?.message || 'Failed to update appointment' 
      }
    }
  }

  getAppointmentsForDay(day) {
    return this.appointments.value.filter(apt => 
      isSameDay(new Date(apt.appointment_date), day)
    )
  }

  hasAppointments(day) {
    return this.getAppointmentsForDay(day).length > 0
  }

  selectDate(date) {
    this.selectedDate.value = date
  }

  nextMonth() {
    this.currentDate.value = addMonths(this.currentDate.value, 1)
    this.fetchAppointments()
  }

  prevMonth() {
    this.currentDate.value = subMonths(this.currentDate.value, 1)
    this.fetchAppointments()
  }

  openAddModal() {
    this.showAddModal.value = true
  }

  closeModal() {
    this.showAddModal.value = false
  }

  async initialize() {
    await Promise.all([
      this.fetchAppointments(),
      this.fetchMembers()
    ])
  }
}
