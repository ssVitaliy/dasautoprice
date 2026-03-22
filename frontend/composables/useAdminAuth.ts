import { computed, ref } from "vue"

const STORAGE_KEY = "dasautoprice_admin_token"
const token = ref("")

export function useAdminAuth() {
  const isLoggedIn = computed(() => token.value.trim().length > 0)

  function loadFromStorage() {
    token.value = localStorage.getItem(STORAGE_KEY) || ""
  }

  function login(newToken: string) {
    token.value = newToken.trim()
    localStorage.setItem(STORAGE_KEY, token.value)
  }

  function logout() {
    token.value = ""
    localStorage.removeItem(STORAGE_KEY)
  }

  return {
    token,
    isLoggedIn,
    loadFromStorage,
    login,
    logout
  }
}
