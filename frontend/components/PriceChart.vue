<script setup lang="ts">
import { computed } from "vue"
import { Line } from "vue-chartjs"
import type { PricePoint } from "../src/api/services"

const props = defineProps<{
  points: PricePoint[]
}>()

const chartData = computed(() => ({
  labels: props.points.map((point) => point.recorded_at),
  datasets: [
    {
      label: "Price",
      data: props.points.map((point) => point.price),
      borderWidth: 2,
      tension: 0.25
    }
  ]
}))

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false
}
</script>

<template>
  <div class="h-96">
    <Line :data="chartData" :options="chartOptions" />
  </div>
</template>
