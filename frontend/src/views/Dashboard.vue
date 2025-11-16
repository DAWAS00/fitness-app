<template>
  <div class="space-y-6">
    <!-- Stats Cards -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6">
      <div class="card card-hover">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-400 text-sm">Total Members</p>
            <p class="text-3xl font-bold text-white mt-2">{{ viewModel.stats.value.total_members }}</p>
          </div>
          <div class="w-12 h-12 bg-primary-600/20 rounded-lg flex items-center justify-center">
            <Users class="w-6 h-6 text-primary-500" />
          </div>
        </div>
      </div>

      <div class="card card-hover">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-400 text-sm">Active</p>
            <p class="text-3xl font-bold text-green-400 mt-2">{{ viewModel.stats.value.active_members }}</p>
          </div>
          <div class="w-12 h-12 bg-green-600/20 rounded-lg flex items-center justify-center">
            <CheckCircle class="w-6 h-6 text-green-500" />
          </div>
        </div>
      </div>

      <div class="card card-hover">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-400 text-sm">Expiring Soon</p>
            <p class="text-3xl font-bold text-yellow-400 mt-2">{{ viewModel.stats.value.expiring_soon }}</p>
          </div>
          <div class="w-12 h-12 bg-yellow-600/20 rounded-lg flex items-center justify-center">
            <AlertCircle class="w-6 h-6 text-yellow-500" />
          </div>
        </div>
      </div>

      <div class="card card-hover">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-400 text-sm">Inactive</p>
            <p class="text-3xl font-bold text-red-400 mt-2">{{ viewModel.stats.value.inactive_members }}</p>
          </div>
          <div class="w-12 h-12 bg-red-600/20 rounded-lg flex items-center justify-center">
            <XCircle class="w-6 h-6 text-red-500" />
          </div>
        </div>
      </div>

      <div class="card card-hover">
        <div class="flex items-center justify-between">
          <div>
            <p class="text-gray-400 text-sm">Today's Appointments</p>
            <p class="text-3xl font-bold text-primary-400 mt-2">{{ viewModel.stats.value.today_appointments }}</p>
          </div>
          <div class="w-12 h-12 bg-primary-600/20 rounded-lg flex items-center justify-center">
            <Calendar class="w-6 h-6 text-primary-500" />
          </div>
        </div>
      </div>
    </div>

    <!-- Search and Filters -->
    <div class="card">
      <div class="flex flex-col md:flex-row gap-4 items-center justify-between">
        <div class="flex-1 w-full md:w-auto">
          <div class="relative">
            <Search class="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input
              v-model="viewModel.searchQuery.value"
              @input="viewModel.fetchMembers()"
              type="text"
              placeholder="Search members by name or email..."
              class="pl-10 w-full"
            />
          </div>
        </div>

        <div class="flex gap-3 w-full md:w-auto">
          <select
            v-model="viewModel.statusFilter.value"
            @change="viewModel.fetchMembers()"
            class="flex-1 md:flex-initial"
          >
            <option value="">All Status</option>
            <option value="active">Active</option>
            <option value="expiring-soon">Expiring Soon</option>
            <option value="inactive">Inactive</option>
          </select>

          <button @click="viewModel.openAddModal()" class="btn-primary whitespace-nowrap">
            <Plus class="w-5 h-5 inline mr-2" />
            Add Member
          </button>
        </div>
      </div>
    </div>

    <!-- Members Table -->
    <div class="card">
      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="border-b border-dark-700">
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Name</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Gender</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Subscription</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Join Date</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Expires</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Status</th>
              <th class="text-left py-4 px-4 text-gray-400 font-medium">Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="member in viewModel.filteredMembers.value"
              :key="member.id"
              class="border-b border-dark-700 hover:bg-dark-700/50 transition-colors"
            >
              <td class="py-4 px-4">
                <div>
                  <p class="font-medium text-white">{{ member.full_name }}</p>
                  <p class="text-sm text-gray-400">{{ member.email }}</p>
                </div>
              </td>
              <td class="py-4 px-4 text-gray-300">{{ member.gender }}</td>
              <td class="py-4 px-4 text-gray-300">{{ member.subscription_type }}</td>
              <td class="py-4 px-4 text-gray-300">{{ formatDate(member.join_date) }}</td>
              <td class="py-4 px-4 text-gray-300">{{ formatDate(member.subscription_end_date) }}</td>
              <td class="py-4 px-4">
                <span :class="['badge', viewModel.getStatusBadgeClass(member.status)]">
                  {{ viewModel.getStatusText(member.status) }}
                </span>
              </td>
              <td class="py-4 px-4">
                <div class="flex gap-2">
                  <button
                    @click="viewModel.openEditModal(member)"
                    class="p-2 hover:bg-primary-600/20 rounded-lg transition-colors"
                    title="Edit"
                  >
                    <Edit class="w-4 h-4 text-primary-500" />
                  </button>
                  <button
                    v-if="authStore.isFullAccess"
                    @click="handleDelete(member)"
                    class="p-2 hover:bg-red-600/20 rounded-lg transition-colors"
                    title="Delete"
                  >
                    <Trash2 class="w-4 h-4 text-red-500" />
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>

        <div v-if="viewModel.loading.value" class="text-center py-8">
          <Loader2 class="w-8 h-8 animate-spin text-primary-500 mx-auto" />
        </div>

        <div v-if="!viewModel.loading.value && viewModel.filteredMembers.value.length === 0" class="text-center py-8">
          <p class="text-gray-400">No members found</p>
        </div>
      </div>
    </div>

    <!-- Add/Edit Member Modal -->
    <MemberModal
      v-if="viewModel.showAddModal.value"
      :member="viewModel.selectedMember.value"
      @close="viewModel.closeModal()"
      @save="handleSaveMember"
    />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { DashboardViewModel } from '@/viewmodels/DashboardViewModel'
import MemberModal from '@/components/MemberModal.vue'
import {
  Users,
  CheckCircle,
  AlertCircle,
  XCircle,
  Calendar,
  Search,
  Plus,
  Edit,
  Trash2,
  Loader2
} from 'lucide-vue-next'
import { format } from 'date-fns'

const authStore = useAuthStore()
const viewModel = new DashboardViewModel()

const formatDate = (dateString) => {
  return format(new Date(dateString), 'MMM dd, yyyy')
}

const handleSaveMember = async (memberData) => {
  if (viewModel.selectedMember.value) {
    await viewModel.updateMember(viewModel.selectedMember.value.id, memberData)
  } else {
    await viewModel.createMember(memberData)
  }
}

const handleDelete = async (member) => {
  if (confirm(`Are you sure you want to delete ${member.full_name}?`)) {
    await viewModel.deleteMember(member.id)
  }
}

onMounted(() => {
  viewModel.initialize()
})
</script>
