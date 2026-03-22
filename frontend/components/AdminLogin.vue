<script setup lang="ts">
import { ref } from "vue"
import { ui } from "../src/ui"

const emit = defineEmits<{
  submit: [token: string]
  logout: []
}>()

defineProps<{
  isLoggedIn: boolean
}>()

const inputToken = ref("")

function onSubmit() {
  emit("submit", inputToken.value)
  inputToken.value = ""
}
</script>

<template>
  <div class="card">
    <div class="mb-4 flex items-center justify-between">
      <h2 class="text-xl font-semibold">Admin Access</h2>
      <button v-if="isLoggedIn" :class="ui.buttonSecondary" @click="$emit('logout')">
        Logout
      </button>
    </div>

    <div v-if="!isLoggedIn" class="space-y-4">
      <div>
        <label class="label">Admin token</label>
        <input
          v-model="inputToken"
          type="password"
          class="input"
          placeholder="Enter admin token"
        />
      </div>

      <button :class="ui.buttonPrimary" @click="onSubmit">
        Login
      </button>
    </div>

    <p v-else class="text-sm text-muted">
      Token loaded in browser storage.
    </p>
  </div>
</template>
