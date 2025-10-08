<template>
  <main style="padding:2rem; font-family: system-ui">
    <h1>BookMySeat – Frontend listo ✅</h1>
    <p>SSR Nuxt 3 funcionando detrás de Traefik.</p>
    <p>Ping backend: <code>{{ status }}</code></p>
  </main>
</template>

<script setup lang="ts">
const config = useRuntimeConfig()
const { data } = await useFetch(`${config.public.apiBase}/health`)
const status = computed(() => JSON.stringify(data.value))
</script>
