import { defineStore } from "pinia"
import {
  fetchMetadata,
  fetchPriceHistory,
  type CarMetadata,
  type PricePoint
} from "../src/api/services"

interface CarsState {
  metadata: CarMetadata
  selectedBrand: string
  selectedModel: string
  selectedYear: number | null
  chartData: PricePoint[]
  loadingMetadata: boolean
  loadingChart: boolean
  errorMessage: string
}

export const useCarsStore = defineStore("cars", {
  state: (): CarsState => ({
    metadata: {},
    selectedBrand: "",
    selectedModel: "",
    selectedYear: null,
    chartData: [],
    loadingMetadata: false,
    loadingChart: false,
    errorMessage: ""
  }),

  getters: {
    brandOptions(state): string[] {
      return Object.keys(state.metadata)
    },

    modelOptions(state): string[] {
      if (!state.selectedBrand) return []
      return Object.keys(state.metadata[state.selectedBrand] || {})
    },

    yearOptions(state): number[] {
      if (!state.selectedBrand || !state.selectedModel) return []
      return state.metadata[state.selectedBrand]?.[state.selectedModel] || []
    }
  },

  actions: {
    async loadMetadata() {
      this.loadingMetadata = true
      this.errorMessage = ""

      try {
        this.metadata = await fetchMetadata()
      } catch (error) {
        this.errorMessage = "Failed to load car metadata"
        console.error(error)
      } finally {
        this.loadingMetadata = false
      }
    },

    setBrand(brand: string) {
      this.selectedBrand = brand
      this.selectedModel = ""
      this.selectedYear = null
      this.chartData = []
    },

    setModel(model: string) {
      this.selectedModel = model
      this.selectedYear = null
      this.chartData = []
    },

    setYear(year: number | null) {
      this.selectedYear = year
      this.chartData = []
    },

    async loadChart() {
      if (!this.selectedBrand || !this.selectedModel || !this.selectedYear) {
        this.chartData = []
        return
      }

      this.loadingChart = true
      this.errorMessage = ""

      try {
        this.chartData = await fetchPriceHistory(
          this.selectedBrand,
          this.selectedModel,
          this.selectedYear
        )
      } catch (error) {
        this.errorMessage = "Failed to load chart data"
        console.error(error)
      } finally {
        this.loadingChart = false
      }
    }
  }
})
