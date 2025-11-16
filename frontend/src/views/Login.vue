<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-dark-900 via-dark-800 to-dark-900 px-4">
    <div class="w-full max-w-md">
      <!-- Login Card -->
      <div class="card animate-fade-in">
        <!-- Logo and Title -->
        <div class="text-center mb-8">
          <div class="flex items-center justify-center mb-4">
            <svg class="w-12 h-12 text-primary-500" fill="currentColor" viewBox="0 0 24 24">
              <path d="M13 2L3 14h8l-2 8 10-12h-8l2-8z"/>
            </svg>
          </div>
          <h1 class="text-3xl font-bold text-white mb-2">EMS Impulse</h1>
          <p class="text-gray-400">Admin Dashboard Login</p>
        </div>

        <!-- Error Message -->
        <div v-if="error" class="mb-4 p-3 bg-red-500/20 border border-red-500/50 rounded-lg text-red-400 text-sm">
          {{ error }}
        </div>

        <!-- Login Form -->
        <form @submit.prevent="handleLogin" class="space-y-4">
          <!-- Username/Email -->
          <div class="input-group">
            <label class="label">Username or Email</label>
            <div class="relative">
              <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                <User class="h-5 w-5 text-gray-400" />
              </div>
              <input
                v-model="credentials.username"
                type="text"
                placeholder="Enter your username or email"
                class="pl-10 w-full"
                required
              />
            </div>
          </div>

          <!-- Password -->
          <div class="input-group">
            <label class="label">Password</label>
            <div class="relative">
              <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                <Lock class="h-5 w-5 text-gray-400" />
              </div>
              <input
                v-model="credentials.password"
                :type="showPassword ? 'text' : 'password'"
                placeholder="Enter your password"
                class="pl-10 pr-10 w-full"
                required
              />
              <button
                type="button"
                @click="showPassword = !showPassword"
                class="absolute inset-y-0 right-0 pr-3 flex items-center"
              >
                <Eye v-if="!showPassword" class="h-5 w-5 text-gray-400 hover:text-primary-500 transition-colors" />
                <EyeOff v-else class="h-5 w-5 text-gray-400 hover:text-primary-500 transition-colors" />
              </button>
            </div>
          </div>

          <!-- Role Selection -->
          <div class="input-group">
            <label class="label">Select Your Role</label>
            <div class="grid grid-cols-2 gap-3">
              <button
                type="button"
                @click="credentials.role = 'full-access'"
                :class="[
                  'p-4 rounded-lg border-2 transition-all duration-200',
                  credentials.role === 'full-access'
                    ? 'border-primary-600 bg-primary-600/20 text-primary-400'
                    : 'border-dark-700 bg-dark-700/50 text-gray-400 hover:border-dark-600'
                ]"
              >
                <div class="flex items-center justify-center gap-2">
                  <div :class="[
                    'w-3 h-3 rounded-full',
                    credentials.role === 'full-access' ? 'bg-primary-500' : 'bg-gray-600'
                  ]"></div>
                  <span class="font-medium">Full-access Admin</span>
                </div>
              </button>

              <button
                type="button"
                @click="credentials.role = 'limited-access'"
                :class="[
                  'p-4 rounded-lg border-2 transition-all duration-200',
                  credentials.role === 'limited-access'
                    ? 'border-primary-600 bg-primary-600/20 text-primary-400'
                    : 'border-dark-700 bg-dark-700/50 text-gray-400 hover:border-dark-600'
                ]"
              >
                <div class="flex items-center justify-center gap-2">
                  <div :class="[
                    'w-3 h-3 rounded-full',
                    credentials.role === 'limited-access' ? 'bg-primary-500' : 'bg-gray-600'
                  ]"></div>
                  <span class="font-medium">Limited-access Account</span>
                </div>
              </button>
            </div>
          </div>

          <!-- Login Button -->
          <button
            type="submit"
            :disabled="loading"
            class="w-full btn-primary py-3 text-lg font-semibold disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <span v-if="!loading">Login</span>
            <span v-else class="flex items-center justify-center gap-2">
              <Loader2 class="w-5 h-5 animate-spin" />
              Logging in...
            </span>
          </button>

          <!-- Forgot Password -->
          <div class="text-center">
            <a href="#" class="text-primary-500 hover:text-primary-400 text-sm transition-colors">
              Forgot Password?
            </a>
          </div>
        </form>
      </div>

      <!-- Footer -->
      <div class="text-center mt-6 text-gray-500 text-sm">
        © 2024 EMS Impulse. All Rights Reserved.
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { User, Lock, Eye, EyeOff, Loader2 } from 'lucide-vue-next'

const router = useRouter()
const authStore = useAuthStore()

const credentials = ref({
  username: '',
  password: '',
  role: 'full-access'
})

const showPassword = ref(false)
const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  loading.value = true
  error.value = ''
  
  const result = await authStore.login(credentials.value)
  
  if (result.success) {
    router.push('/dashboard')
  } else {
    error.value = result.message
  }
  
  loading.value = false
}
</script>
