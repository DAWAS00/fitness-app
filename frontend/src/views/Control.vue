<template>
  <div class="space-y-6">
    <div class="card">
      <h3 class="text-xl font-bold text-white mb-4">Control Panel</h3>
      <p class="text-gray-400 mb-6">Manage system data and configurations</p>
      
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <Database class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">Database Management</h4>
          <p class="text-sm text-gray-400">Backup and restore database</p>
        </div>

        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <Settings class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">System Settings</h4>
          <p class="text-sm text-gray-400">Configure system parameters</p>
        </div>

        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <Users class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">User Management</h4>
          <p class="text-sm text-gray-400">Manage admin accounts</p>
        </div>

        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <FileText class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">Reports</h4>
          <p class="text-sm text-gray-400">Generate system reports</p>
        </div>

        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <Activity class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">Activity Logs</h4>
          <p class="text-sm text-gray-400">View system activity</p>
        </div>

        <div class="p-6 bg-dark-700 rounded-lg hover:bg-dark-600 transition-all cursor-pointer">
          <Shield class="w-12 h-12 text-primary-500 mb-4" />
          <h4 class="text-lg font-semibold text-white mb-2">Security</h4>
          <p class="text-sm text-gray-400">Security settings and logs</p>
        </div>
      </div>
    </div>

    <div class="card">
      <h4 class="text-lg font-bold text-white mb-4">System Information</h4>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="p-4 bg-dark-700 rounded-lg">
          <p class="text-gray-400 text-sm">Version</p>
          <p class="text-white font-semibold">1.0.0</p>
        </div>
        <div class="p-4 bg-dark-700 rounded-lg">
          <p class="text-gray-400 text-sm">Last Backup</p>
          <p class="text-white font-semibold">{{ new Date().toLocaleDateString() }}</p>
        </div>
        <div class="p-4 bg-dark-700 rounded-lg">
          <p class="text-gray-400 text-sm">Total Storage</p>
          <p class="text-white font-semibold">2.5 GB</p>
        </div>
        <div class="p-4 bg-dark-700 rounded-lg">
          <p class="text-gray-400 text-sm">Active Sessions</p>
          <p class="text-white font-semibold">3</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { Database, Settings, Users, FileText, Activity, Shield } from 'lucide-vue-next'
</script>
