<script setup lang="ts">
import { ref } from "vue"
import {
  importCsvFile,
  downloadExportCsv,
  type CsvImportResult
} from "../src/api/services"
import { ui } from "../src/ui"

const props = defineProps<{
  token: string
}>()

const selectedFile = ref<File | null>(null)
const loading = ref(false)
const exporting = ref(false)
const result = ref<CsvImportResult | null>(null)
const errorMessage = ref("")

function onFileChange(event: Event) {
  const files = (event.target as HTMLInputElement).files
  selectedFile.value = files?.[0] || null
}

async function uploadFile() {
  if (!selectedFile.value) {
    errorMessage.value = "Please choose a CSV file"
    return
  }

  loading.value = true
  errorMessage.value = ""
  result.value = null

  try {
    result.value = await importCsvFile(props.token, selectedFile.value)
  } catch (error) {
    errorMessage.value = "CSV import failed"
    console.error(error)
  } finally {
    loading.value = false
  }
}

async function downloadFile() {
  exporting.value = true
  errorMessage.value = ""

  try {
    const blob = await downloadExportCsv(props.token)
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement("a")
    link.href = url
    link.download = "dasautoprice-export.csv"
    link.click()
    window.URL.revokeObjectURL(url)
  } catch (error) {
    errorMessage.value = "CSV export failed"
    console.error(error)
  } finally {
    exporting.value = false
  }
}
</script>

<template>
  <div class="card space-y-6">
    <div>
      <h2 class="text-xl font-semibold">CSV Import / Export</h2>
      <p class="mt-1 text-sm text-muted">
        Upload records from CSV or export all stored records.
      </p>
    </div>

    <div>
      <label class="label">Choose CSV file</label>
      <input type="file" accept=".csv,text/csv" class="input" @change="onFileChange" />
    </div>

    <div class="flex gap-3">
      <button :class="ui.buttonPrimary" :disabled="loading" @click="uploadFile">
        {{ loading ? "Importing..." : "Import CSV" }}
      </button>

      <button :class="ui.buttonSecondary" :disabled="exporting" @click="downloadFile">
        {{ exporting ? "Preparing..." : "Download CSV" }}
      </button>
    </div>

    <p v-if="errorMessage" class="text-sm text-danger">
      {{ errorMessage }}
    </p>

    <div v-if="result" class="rounded-lg bg-slate-100 p-4 text-sm">
      <p><strong>Inserted:</strong> {{ result.inserted }}</p>
      <p><strong>Skipped:</strong> {{ result.skipped }}</p>

      <div v-if="result.errors.length" class="mt-3">
        <p class="font-medium">Errors:</p>
        <ul class="mt-2 list-disc pl-5">
          <li v-for="error in result.errors" :key="error">{{ error }}</li>
        </ul>
      </div>
    </div>
  </div>
</template>
