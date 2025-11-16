<template>
  <div class="space-y-6">
    <div class="card">
      <h3 class="text-xl font-bold text-white mb-4">Starting Evaluation</h3>
      <p class="text-gray-400 mb-6">Manage member evaluations and assessments</p>
      
      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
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
    </div>

    <div v-if="selectedMemberId" class="card">
      <h4 class="text-lg font-bold text-white mb-4">Add New Evaluation</h4>
      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="input-group">
            <label class="label">Evaluation Date</label>
            <input v-model="formData.evaluation_date" type="date" required />
          </div>
          <div class="input-group">
            <label class="label">Weight (kg)</label>
            <input v-model="formData.weight" type="number" step="0.1" />
          </div>
          <div class="input-group">
            <label class="label">Height (cm)</label>
            <input v-model="formData.height" type="number" step="0.1" />
          </div>
          <div class="input-group">
            <label class="label">Body Fat (%)</label>
            <input v-model="formData.body_fat" type="number" step="0.1" />
          </div>
          <div class="input-group">
            <label class="label">Muscle Mass (kg)</label>
            <input v-model="formData.muscle_mass" type="number" step="0.1" />
          </div>
          <div class="input-group md:col-span-2">
            <label class="label">Notes</label>
            <textarea v-model="formData.notes" rows="4" class="w-full"></textarea>
          </div>
        </div>
        <button type="submit" class="btn-primary">Save Evaluation</button>
      </form>
    </div>

    <div v-if="selectedMemberId && evaluations.length > 0" class="card">
      <h4 class="text-lg font-bold text-white mb-4">Evaluation History</h4>
      <div class="space-y-4">
        <div v-for="eval in evaluations" :key="eval.id" class="p-4 bg-dark-700 rounded-lg">
          <div class="flex justify-between items-start mb-2">
            <span class="text-primary-400 font-medium">{{ formatDate(eval.evaluation_date) }}</span>
          </div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm">
            <div><span class="text-gray-400">Weight:</span> <span class="text-white">{{ eval.weight }} kg</span></div>
            <div><span class="text-gray-400">Height:</span> <span class="text-white">{{ eval.height }} cm</span></div>
            <div><span class="text-gray-400">Body Fat:</span> <span class="text-white">{{ eval.body_fat }}%</span></div>
            <div><span class="text-gray-400">Muscle Mass:</span> <span class="text-white">{{ eval.muscle_mass }} kg</span></div>
          </div>
          <p v-if="eval.notes" class="text-gray-300 mt-2 text-sm">{{ eval.notes }}</p>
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
const evaluations = ref([])
const formData = ref({
  evaluation_date: new Date().toISOString().split('T')[0],
  weight: null,
  height: null,
  body_fat: null,
  muscle_mass: null,
  notes: ''
})

const formatDate = (dateString) => format(new Date(dateString), 'MMM dd, yyyy')

const fetchMembers = async () => {
  const response = await apiService.getMembers({})
  members.value = response.data
}

const fetchEvaluations = async () => {
  if (selectedMemberId.value) {
    const response = await apiService.getEvaluations(selectedMemberId.value)
    evaluations.value = response.data
  }
}

const handleSubmit = async () => {
  await apiService.createEvaluation({
    ...formData.value,
    member_id: selectedMemberId.value
  })
  await fetchEvaluations()
  formData.value = {
    evaluation_date: new Date().toISOString().split('T')[0],
    weight: null,
    height: null,
    body_fat: null,
    muscle_mass: null,
    notes: ''
  }
}

watch(selectedMemberId, fetchEvaluations)

onMounted(fetchMembers)
</script>
