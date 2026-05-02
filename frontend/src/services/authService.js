import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

const authService = {
  async login(correo, password) {
    try {
      const response = await api.post('/login', { correo, password })
      return response.data
    } catch (error) {
      if (error.response && error.response.data) {
        return error.response.data
      }
      return { success: false, message: 'Error de conexión con el servidor' }
    }
  },
}

export default authService
