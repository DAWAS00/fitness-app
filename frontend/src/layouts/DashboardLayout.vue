<template>
  <div class="flex h-screen bg-dark-900 overflow-hidden">
    <!-- Sidebar -->
    <aside 
      :class="[
        'bg-dark-800 border-r border-dark-700 transition-all duration-300 flex flex-col',
        sidebarOpen ? 'w-64' : 'w-20'
      ]"
    >
      <!-- Logo -->
      <div class="p-6 border-b border-dark-700">
        <div class="flex items-center gap-3">
          <div class="flex-shrink-0">
            <svg class="w-10 h-10 text-primary-500" fill="currentColor" viewBox="0 0 24 24">
              <path d="M13 2L3 14h8l-2 8 10-12h-8l2-8z"/>
            </svg>
          </div>
          <div v-if="sidebarOpen" class="animate-fade-in">
            <h1 class="text-xl font-bold text-white">EMS Impulse</h1>
            <p class="text-xs text-gray-400">Admin Dashboard</p>
          </div>
        </div>
      </div>

      <!-- Navigation -->
      <nav class="flex-1 p-4 space-y-2 overflow-y-auto">
        <router-link
          v-for="item in menuItems"
          :key="item.path"
          :to="item.path"
          v-slot="{ isActive }"
          class="block"
        >
          <div
            :class="[
              'sidebar-link',
              isActive && 'sidebar-link-active'
            ]"
          >
            <component :is="item.icon" class="w-5 h-5 flex-shrink-0" />
            <span v-if="sidebarOpen" class="animate-fade-in">{{ item.label }}</span>
          </div>
        </router-link>
      </nav>

      <!-- User Info -->
      <div class="p-4 border-t border-dark-700">
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 rounded-full bg-primary-600 flex items-center justify-center flex-shrink-0">
            <User class="w-5 h-5 text-white" />
          </div>
          <div v-if="sidebarOpen" class="flex-1 animate-fade-in">
            <p class="text-sm font-medium text-white">{{ authStore.admin?.username }}</p>
            <p class="text-xs text-gray-400">{{ authStore.admin?.role }}</p>
          </div>
          <button
            v-if="sidebarOpen"
            @click="handleLogout"
            class="p-2 hover:bg-dark-700 rounded-lg transition-colors"
            title="Logout"
          >
            <LogOut class="w-5 h-5 text-gray-400 hover:text-red-400" />
          </button>
        </div>
      </div>

      <!-- Toggle Button -->
      <button
        @click="sidebarOpen = !sidebarOpen"
        class="absolute -right-3 top-20 bg-dark-700 border border-dark-600 rounded-full p-1.5 hover:bg-dark-600 transition-colors"
      >
        <ChevronLeft v-if="sidebarOpen" class="w-4 h-4 text-gray-400" />
        <ChevronRight v-else class="w-4 h-4 text-gray-400" />
      </button>
    </aside>

    <!-- Main Content -->
    <main class="flex-1 overflow-auto">
      <!-- Header -->
      <header class="bg-dark-800 border-b border-dark-700 px-8 py-4 sticky top-0 z-10">
        <div class="flex items-center justify-between">
          <div>
            <h2 class="text-2xl font-bold text-white">{{ currentPageTitle }}</h2>
            <p class="text-sm text-gray-400">{{ currentPageDescription }}</p>
          </div>
          <div class="flex items-center gap-4">
            <!-- Notifications -->
            <button class="relative p-2 hover:bg-dark-700 rounded-lg transition-colors">
              <Bell class="w-6 h-6 text-gray-400" />
              <span class="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full"></span>
            </button>
            
            <!-- Settings -->
            <button class="p-2 hover:bg-dark-700 rounded-lg transition-colors">
              <Settings class="w-6 h-6 text-gray-400" />
            </button>
          </div>
        </div>
      </header>

      <!-- Page Content -->
      <div class="p-8">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import {
  LayoutDashboard,
  ClipboardList,
  Dumbbell,
  Settings as SettingsIcon,
  Calendar,
  User,
  LogOut,
  ChevronLeft,
  ChevronRight,
  Bell,
  Settings
} from 'lucide-vue-next'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const sidebarOpen = ref(true)

const menuItems = [
  {
    path: '/dashboard',
    label: 'Dashboard',
    icon: LayoutDashboard,
    description: 'Overview and member management'
  },
  {
    path: '/evaluation',
    label: 'Starting Evaluation',
    icon: ClipboardList,
    description: 'Member evaluations and assessments'
  },
  {
    path: '/exercise-program',
    label: 'Exercise Program',
    icon: Dumbbell,
    description: 'Workout programs and plans'
  },
  {
    path: '/control',
    label: 'Control',
    icon: SettingsIcon,
    description: 'System control and management'
  },
  {
    path: '/appointment',
    label: 'Appointment',
    icon: Calendar,
    description: 'Schedule and manage appointments'
  }
]

const currentPageTitle = computed(() => {
  const item = menuItems.find(m => m.path === route.path)
  return item?.label || 'Dashboard'
})

const currentPageDescription = computed(() => {
  const item = menuItems.find(m => m.path === route.path)
  return item?.description || ''
})

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>
