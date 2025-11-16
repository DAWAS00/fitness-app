<template>
  <div class="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4" @click.self="$emit('close')">
    <div class="card max-w-2xl w-full max-h-[90vh] overflow-y-auto animate-slide-in">
      <div class="flex items-center justify-between mb-6">
        <h3 class="text-2xl font-bold text-white">
          {{ member ? 'Edit Member' : 'Add New Member' }}
        </h3>
        <button @click="$emit('close')" class="p-2 hover:bg-dark-700 rounded-lg transition-colors">
          <X class="w-6 h-6 text-gray-400" />
        </button>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div class="input-group">
            <label class="label">Full Name *</label>
            <input v-model="formData.full_name" type="text" required />
          </div>

          <div class="input-group">
            <label class="label">Birthdate *</label>
            <input v-model="formData.birthdate" type="date" required />
          </div>

          <div class="input-group">
            <label class="label">Gender *</label>
            <select v-model="formData.gender" required>
              <option value="">Select Gender</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
            </select>
          </div>

          <div class="input-group">
            <label class="label">Phone</label>
            <input v-model="formData.phone" type="tel" />
          </div>

          <div class="input-group md:col-span-2">
            <label class="label">Email</label>
            <input v-model="formData.email" type="email" />
          </div>

          <div class="input-group">
            <label class="label">Join Date *</label>
            <input v-model="formData.join_date" type="date" required />
          </div>

          <div class="input-group">
            <label class="label">Subscription End Date *</label>
            <input v-model="formData.subscription_end_date" type="date" required />
          </div>

          <div class="input-group md:col-span-2">
            <label class="label">Subscription Type *</label>
            <select v-model="formData.subscription_type" required>
              <option value="">Select Type</option>
              <option value="Monthly">Monthly</option>
              <option value="Quarterly">Quarterly (3 Months)</option>
              <option value="Semi-Annual">Semi-Annual (6 Months)</option>
              <option value="Premium Annual">Premium Annual</option>
            </select>
          </div>

          <div class="input-group md:col-span-2">
            <label class="label">Goals</label>
            <textarea v-model="formData.goals" rows="3" class="w-full"></textarea>
          </div>
        </div>

        <div class="flex gap-3 justify-end pt-4">
          <button type="button" @click="$emit('close')" class="btn-secondary">
            Cancel
          </button>
          <button type="submit" class="btn-primary">
            {{ member ? 'Update Member' : 'Add Member' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { X } from 'lucide-vue-next'

const props = defineProps({
  member: Object
})

const emit = defineEmits(['close', 'save'])

const formData = ref({
  full_name: '',
  birthdate: '',
  gender: '',
  phone: '',
  email: '',
  join_date: new Date().toISOString().split('T')[0],
  subscription_end_date: '',
  subscription_type: '',
  goals: ''
})

watch(() => props.member, (newMember) => {
  if (newMember) {
    formData.value = { ...newMember }
  }
}, { immediate: true })

const handleSubmit = () => {
  emit('save', formData.value)
}
</script>
