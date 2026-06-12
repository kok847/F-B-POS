import axios from 'axios'

// Point to the running Java backend on host port 8081 (host:container mapping)
// Update if you map a different host port.
const api = axios.create({ baseURL: 'http://localhost:8081/api' })

export const listProducts = () => api.get('/products')
export const createProduct = (payload) => api.post('/products', payload)
export const createOrder = (items, userId) => api.post(`/orders${userId?`?userId=${encodeURIComponent(userId)}`:''}`, items)
export const getRecommendations = (userId) => api.get(`/recommendations?userId=${encodeURIComponent(userId)}`)
