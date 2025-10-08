<template>
  <main style="padding:2rem; font-family: system-ui">
    <h1>Evento {{ id }}</h1>
    <p>Detalle de evento (placeholder).</p>
  </main>
</template>

<script setup lang="ts">
const route = useRoute()
const id = route.params.id
</script>
