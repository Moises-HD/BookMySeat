export default defineNuxtPlugin(() => {
  const apiBase = useRuntimeConfig().public.apiBase
  const getToken = () => (process.client ? localStorage.getItem('token') : null)
  return {
    provide: {
      api: async (path: string, opts: RequestInit = {}) => {
        const headers = new Headers(opts.headers || {})
        const t = getToken()
        if (t) headers.set('Authorization', `Bearer ${t}`)
        if (!headers.has('Content-Type')) headers.set('Content-Type', 'application/json')
        const res = await fetch(`${apiBase}${path}`, { ...opts, headers })
        if (!res.ok) throw new Error(await res.text())
        return res.json()
      }
    }
  }
})
