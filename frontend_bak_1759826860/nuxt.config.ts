// frontend/nuxt.config.ts
import { defineNuxtConfig } from 'nuxt/config'

export default defineNuxtConfig({
  modules: ['@pinia/nuxt'],
  runtimeConfig: { public: { apiBase: process.env.BASE_URL || 'http://api.localhost' } },
  ssr: true,
})
