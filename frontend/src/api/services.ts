export interface CarMetadata {
  [brand: string]: {
    [model: string]: number[]
  }
}

export interface PricePoint {
  recorded_at: string
  price: number
}

export interface CsvImportResult {
  inserted: number
  skipped: number
  errors: string[]
}

const API_BASE = import.meta.env.VITE_API_BASE

export async function fetchMetadata(): Promise<CarMetadata> {
  const response = await fetch(`${API_BASE}/api/cars/metadata`)
  if (!response.ok) throw new Error("Failed to load metadata")
  return await response.json()
}

export async function fetchPriceHistory(
  brand: string,
  model: string,
  year: number
): Promise<PricePoint[]> {
  const response = await fetch(
    `${API_BASE}/api/prices/${encodeURIComponent(brand)}/${encodeURIComponent(model)}/${year}`
  )
  if (!response.ok) throw new Error("Failed to load price history")
  return await response.json()
}

export async function importCsvFile(
  token: string,
  file: File
): Promise<CsvImportResult> {
  const formData = new FormData()
  formData.append("file", file)

  const response = await fetch(`${API_BASE}/api/admin/import`, {
    method: "POST",
    headers: {
      "X-Admin-Token": token
    },
    body: formData
  })

  if (!response.ok) throw new Error("CSV import failed")
  return await response.json()
}

export async function downloadExportCsv(token: string): Promise<Blob> {
  const response = await fetch(`${API_BASE}/api/admin/export`, {
    headers: {
      "X-Admin-Token": token
    }
  })

  if (!response.ok) throw new Error("CSV export failed")
  return await response.blob()
}
