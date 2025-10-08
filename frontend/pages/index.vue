<template>
  <main style="padding:2rem; font-family: system-ui">
    <h1>BookMySeat – Frontend listo ✅</h1>
    <p>SSR Nuxt 3 funcionando detrás de Traefik.</p>
    <p>Ping backend: <code>{{ status }}</code></p>
  </main>
</template>

<script setup lang="ts">
import { useRuntimeConfig, useFetch, computed } from '#imports'

const config = useRuntimeConfig()
const { data, error } = await useFetch(`${config.public.apiBase}/health`, { server: true })
const status = computed(() => (error.value ? 'ERROR' : JSON.stringify(data.value)))
</script>

