<template>
  <div class="space-y-6">
    <!-- Calendar Header -->
    <div class="card">
      <div class="flex items-center justify-between mb-6">
        <div>
          <h3 class="text-2xl font-bold text-white">{{ viewModel.currentMonthYear.value }}</h3>
          <p class="text-gray-400">Manage member appointments</p>
        </div>
        <div class="flex gap-3">
          <button @click="viewModel.prevMonth()" class="p-2 hover:bg-dark-700 rounded-lg transition-colors">
            <ChevronLeft class="w-6 h-6 text-gray-400" />
          </button>
          <button @click="viewModel.nextMonth()" class="p-2 hover:bg-dark-700 rounded-lg transition-colors">
            <ChevronRight class="w-6 h-6 text-gray-400" />
          </button>
          <button @click="viewModel.openAddModal()" class="btn-primary ml-4">
            <Plus class="w-5 h-5 inline mr-2" />
            New Appointment
          </button>
        </div>
      </div>

      <!-- Calendar Grid -->
      <div class="grid grid-cols-7 gap-2">
        <div v-for="day in ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']" :key="day" class="text-center text-gray-400 font-medium py-2">
          {{ day }}
        </div>
        <div
          v-for="day in viewModel.calendarDays.value"
          :key="day.toString()"
          @click="viewModel.selectDate(day)"
          :class="[
            'min-h-24 p-2 rounded-lg border border-dark-700 cursor-pointer transition-all',
            isSameDay(day, viewModel.selectedDate.value) ? 'bg-primary-600/20 border-primary-600' : 'hover:bg-dark-700',
            viewModel.hasAppointments(day) && 'border-primary-500/50'
          ]"
        >
          <div class="text-right text-sm" :class="isSameDay(day, new Date()) ? 'text-primary-400 font-bold' : 'text-gray-400'">
            {{ format(day, 'd') }}
          </div>
          <div v-if="viewModel.hasAppointments(day)" class="mt-1 space-y-1">
            <div
              v-for="apt in viewModel.getAppointmentsForDay(day).slice(0, 2)"
              :key="apt.id"
              class="text-xs bg-primary-600/30 text-primary-300 rounded px-1 py-0.5 truncate"
            >
              {{ format(new Date(apt.appointment_date), 'HH:mm') }} - {{ apt.member_name }}
            </div>
            <div v-if="viewModel.getAppointmentsForDay(day).length > 2" class="text-xs text-gray-500">
              +{{ viewModel.getAppointmentsForDay(day).length - 2 }} more
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Appointments for Selected Date -->
    <div class="card">
      <h4 class="text-lg font-bold text-white mb-4">
        Appointments for {{ format(viewModel.selectedDate.value, 'MMMM dd, yyyy') }}
      </h4>
      <div v-if="viewModel.appointmentsForSelectedDate.value.length > 0" class="space-y-3">
        <div
          v-for="apt in viewModel.appointmentsForSelectedDate.value"
          :key="apt.id"
          class="p-4 bg-dark-700 rounded-lg flex items-center justify-between"
        >
          <div class="flex-1">
            <div class="flex items-center gap-3 mb-2">
              <span class="text-primary-400 font-semibold">{{ format(new Date(apt.appointment_date), 'HH:mm') }}</span>
              <span class="text-white font-medium">{{ apt.member_name }}</span>
              <span :class="['badge', apt.status === 'completed' ? 'badge-active' : apt.status === 'cancelled' ? 'badge-inactive' : 'badge-expiring']">
                {{ apt.status }}
              </span>
            </div>
            <p class="text-gray-400 text-sm">{{ apt.type }} - {{ apt.duration }} minutes</p>
            <p v-if="apt.notes" class="text-gray-300 text-sm mt-1">{{ apt.notes }}</p>
          </div>
          <div class="flex gap-2">
            <button @click="updateStatus(apt.id, 'completed')" class="btn-secondary text-sm">Complete</button>
            <button @click="updateStatus(apt.id, 'cancelled')" class="btn-danger text-sm">Cancel</button>
          </div>
        </div>
      </div>
      <div v-else class="text-center py-8 text-gray-400">
        No appointments for this date
      </div>
    </div>

    <!-- Add Appointment Modal -->
    <AppointmentModal
      v-if="viewModel.showAddModal.value"
      :members="viewModel.members.value"
      :selectedDate="viewModel.selectedDate.value"
      @close="viewModel.closeModal()"
      @save="handleSaveAppointment"
    />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { AppointmentViewModel } from '@/viewmodels/AppointmentViewModel'
import AppointmentModal from '@/components/AppointmentModal.vue'
import { ChevronLeft, ChevronRight, Plus } from 'lucide-vue-next'
import { format, isSameDay } from 'date-fns'

const viewModel = new AppointmentViewModel()

const handleSaveAppointment = async (appointmentData) => {
  await viewModel.createAppointment(appointmentData)
}

const updateStatus = async (id, status) => {
  await viewModel.updateAppointmentStatus(id, status)
}

onMounted(() => {
  viewModel.initialize()
})
</script>
