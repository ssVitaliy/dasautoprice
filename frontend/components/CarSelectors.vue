<script setup lang="ts">
import { computed } from "vue"
import { storeToRefs } from "pinia"
import { useCarsStore } from "../stores/cars"

const carsStore = useCarsStore()
const { selectedBrand, selectedModel, selectedYear } = storeToRefs(carsStore)

const brandOptions = computed(() => carsStore.brandOptions)
const modelOptions = computed(() => carsStore.modelOptions)
const yearOptions = computed(() => carsStore.yearOptions)

function onBrandChange(event: Event) {
  carsStore.setBrand((event.target as HTMLSelectElement).value)
}

function onModelChange(event: Event) {
  carsStore.setModel((event.target as HTMLSelectElement).value)
}

function onYearChange(event: Event) {
  const value = (event.target as HTMLSelectElement).value
  carsStore.setYear(value ? Number(value) : null)
}
</script>

<template>
  <div class="grid gap-4 md:grid-cols-3">
    <div>
      <label class="label">Brand</label>
      <select class="input" :value="selectedBrand" @change="onBrandChange">
        <option value="">Select brand</option>
        <option v-for="brand in brandOptions" :key="brand" :value="brand">
          {{ brand }}
        </option>
      </select>
    </div>

    <div>
      <label class="label">Model</label>
      <select class="input" :value="selectedModel" :disabled="!selectedBrand" @change="onModelChange">
        <option value="">Select model</option>
        <option v-for="model in modelOptions" :key="model" :value="model">
          {{ model }}
        </option>
      </select>
    </div>

    <div>
      <label class="label">Year</label>
      <select class="input" :value="selectedYear ?? ''" :disabled="!selectedModel" @change="onYearChange">
        <option value="">Select year</option>
        <option v-for="year in yearOptions" :key="year" :value="year">
          {{ year }}
        </option>
      </select>
    </div>
  </div>
</template>
