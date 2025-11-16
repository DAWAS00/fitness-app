<template>
  <div class="space-y-6">
    <div class="card">
      <h3 class="text-xl font-bold text-white mb-4">Exercise Programs</h3>
      <p class="text-gray-400 mb-6">Create and manage personalized workout programs</p>
      
      <div class="input-group">
        <label class="label">Select Member</label>
        <select v-model="selectedMemberId" class="w-full">
          <option value="">Choose a member...</option>
          <option v-for="member in members" :key="member.id" :value="member.id">
            {{ member.full_name }}
          </option>
        </select>
      </div>
    </div>

    <div v-if="selectedMemberId" class="card">
      <h4 class="text-lg font-bold text-white mb-4">Create New Program</h4>
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="input-group md:col-span-2">
            <label class="label">Program Name</label>
            <input v-model="formData.program_name" type="text" required />
          </div>
          <div class="input-group">
            <label class="label">Start Date</label>
            <input v-model="formData.start_date" type="date" required />
          </div>
          <div class="input-group">
            <label class="label">End Date</label>
            <input v-model="formData.end_date" type="date" />
          </div>
          <div class="input-group md:col-span-2">
            <label class="label">Description</label>
            <textarea v-model="formData.description" rows="3" class="w-full"></textarea>
          </div>
          <div class="input-group md:col-span-2">
            <label class="label">Exercises (one per line)</label>
            <textarea v-model="formData.exercises" rows="6" class="w-full" placeholder="e.g., Bench Press - 3 sets x 10 reps"></textarea>
          </div>
        </div>
        <button type="submit" class="btn-primary">Create Program</button>
      </form>
    </div>

    <div v-if="selectedMemberId && programs.length > 0" class="card">
      <h4 class="text-lg font-bold text-white mb-4">Program History</h4>
      <div class="space-y-4">
        <div v-for="program in programs" :key="program.id" class="p-4 bg-dark-700 rounded-lg">
          <h5 class="text-lg font-semibold text-primary-400 mb-2">{{ program.program_name }}</h5>
          <p class="text-gray-300 text-sm mb-3">{{ program.description }}</p>
          <div class="flex gap-4 text-sm text-gray-400 mb-3">
            <span>Start: {{ formatDate(program.start_date) }}</span>
            <span v-if="program.end_date">End: {{ formatDate(program.end_date) }}</span>
          </div>
          <div v-if="program.exercises" class="bg-dark-800 p-3 rounded">
            <pre class="text-sm text-gray-300 whitespace-pre-wrap">{{ program.exercises }}</pre>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'
import apiService from '@/services/api.service'
import { format } from 'date-fns'

const members = ref([])
const selectedMemberId = ref('')
const programs = ref([])
const formData = ref({
  program_name: '',
  start_date: new Date().toISOString().split('T')[0],
  end_date: '',
  description: '',
  exercises: ''
})

const formatDate = (dateString) => format(new Date(dateString), 'MMM dd, yyyy')

const fetchMembers = async () => {
  const response = await apiService.getMembers({})
  members.value = response.data
}

const fetchPrograms = async () => {
  if (selectedMemberId.value) {
    const response = await apiService.getPrograms(selectedMemberId.value)
    programs.value = response.data
  }
}

const handleSubmit = async () => {
  await apiService.createProgram({
    ...formData.value,
    member_id: selectedMemberId.value
  })
  await fetchPrograms()
  formData.value = {
    program_name: '',
    start_date: new Date().toISOString().split('T')[0],
    end_date: '',
    description: '',
    exercises: ''
  }
}

watch(selectedMemberId, fetchPrograms)

onMounted(fetchMembers)
</script>
