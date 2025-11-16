<template>
  <div class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4" @click.self="$emit('close')">
    <div class="card max-w-lg w-full animate-slide-in">
      <div class="flex items-center justify-between mb-6">
        <h3 class="text-2xl font-bold text-white">New Appointment</h3>
        <button @click="$emit('close')" class="p-2 hover:bg-dark-700 rounded-lg transition-colors">
          <X class="w-6 h-6 text-gray-400" />
        </button>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div class="input-group">
          <label class="label">Member *</label>
          <select v-model="formData.member_id" required>
            <option value="">Select Member</option>
            <option v-for="member in members" :key="member.id" :value="member.id">
              {{ member.full_name }}
            </option>
          </select>
        </div>

        <div class="grid grid-cols-2 gap-4">
          <div class="input-group">
            <label class="label">Date *</label>
            <input v-model="formData.date" type="date" required />
          </div>
          <div class="input-group">
            <label class="label">Time *</label>
            <input v-model="formData.time" type="time" required />
          </div>
        </div>

        <div class="input-group">
          <label class="label">Type *</label>
          <select v-model="formData.type" required>
            <option value="consultation">Consultation</option>
            <option value="training">Training Session</option>
            <option value="evaluation">Evaluation</option>
          </select>
        </div>

        <div class="input-group">
          <label class="label">Duration (minutes) *</label>
          <input v-model="formData.duration" type="number" min="15" step="15" required />
        </div>

        <div class="input-group">
          <label class="label">Notes</label>
          <textarea v-model="formData.notes" rows="3" class="w-full"></textarea>
        </div>

        <div class="flex gap-3 justify-end pt-4">
          <button type="button" @click="$emit('close')" class="btn-secondary">Cancel</button>
          <button type="submit" class="btn-primary">Create Appointment</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { X } from 'lucide-vue-next'
import { format } from 'date-fns'

const props = defineProps({
  members: Array,
  selectedDate: Date
})

const emit = defineEmits(['close', 'save'])

const formData = ref({
  member_id: '',
  date: format(props.selectedDate, 'yyyy-MM-dd'),
  time: '09:00',
  type: 'training',
  duration: 60,
  notes: ''
})

const handleSubmit = () => {
  const appointmentData = {
    ...formData.value,
    appointment_date: `${formData.value.date}T${formData.value.time}`
  }
  emit('save', appointmentData)
}
</script>
