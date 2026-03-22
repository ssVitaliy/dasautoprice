<script setup lang="ts">
import { computed, onMounted, ref, watch } from "vue"
import { storeToRefs } from "pinia"
import CarSelectors from "../components/CarSelectors.vue"
import PriceChart from "../components/PriceChart.vue"
import AdminLogin from "../components/AdminLogin.vue"
import CsvImportForm from "../components/CsvImportForm.vue"
import { useCarsStore } from "../stores/cars"
import { useAdminAuth } from "../composables/useAdminAuth"
import { ui } from "./ui"

const currentView = ref<"home" | "admin">("home")

const carsStore = useCarsStore()
const { selectedBrand, selectedModel, selectedYear, chartData, loadingChart, errorMessage } =
  storeToRefs(carsStore)

const { token, isLoggedIn, loadFromStorage, login, logout } = useAdminAuth()

onMounted(async () => {
  await carsStore.loadMetadata()
  loadFromStorage()
})

watch([selectedBrand, selectedModel, selectedYear], async () => {
  if (selectedBrand.value && selectedModel.value && selectedYear.value) {
    await carsStore.loadChart()
  }
})

const hasSelection = computed(() => {
  return Boolean(selectedBrand.value && selectedModel.value && selectedYear.value)
})

function handleLogin(newToken: string) {
  login(newToken)
}
</script>

<template>
  <div class="container-page space-y-8">
    <header class="flex items-center justify-between">
      <div>
        <h1 class="text-3xl font-bold">DasAutoPrice</h1>
        <p class="mt-2 text-muted">Track car price dynamics and manage imports.</p>
      </div>

      <nav class="flex gap-3">
        <button :class="ui.buttonSecondary" @click="currentView = 'home'">Home</button>
        <button :class="ui.buttonSecondary" @click="currentView = 'admin'">Admin</button>
      </nav>
    </header>

    <template v-if="currentView === 'home'">
      <div class="card space-y-6">
        <CarSelectors />
        <p v-if="errorMessage" class="text-sm text-danger">{{ errorMessage }}</p>
      </div>

      <div class="card">
        <h2 class="mb-4 text-xl font-semibold">Price Trend</h2>

        <div v-if="!hasSelection" class="text-sm text-muted">
          Select brand, model, and year to view the chart.
        </div>

        <div v-else-if="loadingChart" class="text-sm text-muted">
          Loading chart...
        </div>

        <div v-else-if="!chartData.length" class="text-sm text-muted">
          No data found for selected car.
        </div>

        <PriceChart v-else :points="chartData" />
      </div>
    </template>

    <template v-else>
      <AdminLogin :is-logged-in="isLoggedIn" @submit="handleLogin" @logout="logout" />

      <CsvImportForm v-if="isLoggedIn" :token="token" />

      <div v-else class="card text-sm text-muted">
        Login with admin token to access CSV tools.
      </div>
    </template>
  </div>
</template>
