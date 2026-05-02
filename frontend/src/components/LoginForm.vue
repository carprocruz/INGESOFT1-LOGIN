<template>
  <div class="login-wrapper">
    <div class="login-card">
      <div class="login-header">
        <div class="logo-circle">🔐</div>
        <h1>Bienvenido</h1>
        <p>Ingresa tus credenciales para continuar</p>
      </div>

      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label for="correo">Correo electrónico</label>
          <input
            id="correo"
            v-model="correo"
            type="email"
            placeholder="correo@universidad.edu.co"
            required
            autocomplete="email"
          />
        </div>

        <div class="form-group">
          <label for="password">Contraseña</label>
          <input
            id="password"
            v-model="password"
            type="password"
            placeholder="••••••••"
            required
            autocomplete="current-password"
          />
        </div>

        <div v-if="errorMessage" class="error-box">
          <span>⚠️ {{ errorMessage }}</span>
        </div>

        <button type="submit" :disabled="loading" class="btn-login">
          <span v-if="loading">⏳ Ingresando...</span>
          <span v-else>Ingresar</span>
        </button>
      </form>
    </div>
  </div>
</template>

<script>
import authService from '../services/authService'

export default {
  name: 'LoginForm',
  emits: ['login-success'],
  data() {
    return {
      correo: '',
      password: '',
      loading: false,
      errorMessage: '',
    }
  },
  methods: {
    async handleSubmit() {
      this.loading = true
      this.errorMessage = ''

      try {
        const result = await authService.login(this.correo, this.password)

        if (result.success) {
          this.$emit('login-success', result.secret_phrase)
        } else {
          this.errorMessage = result.message || 'Error al iniciar sesión'
        }
      } catch (error) {
        this.errorMessage = 'Error inesperado. Intenta de nuevo.'
      } finally {
        this.loading = false
      }
    },
  },
}
</script>

<style scoped>
.login-wrapper {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  padding: 20px;
}

.login-card {
  background: #ffffff;
  border-radius: 20px;
  padding: 48px 40px;
  width: 100%;
  max-width: 420px;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.4);
}

.login-header {
  text-align: center;
  margin-bottom: 36px;
}

.logo-circle {
  font-size: 48px;
  margin-bottom: 16px;
}

.login-header h1 {
  font-size: 28px;
  font-weight: 700;
  color: #1a1a2e;
  margin: 0 0 8px 0;
}

.login-header p {
  color: #6b7280;
  font-size: 14px;
  margin: 0;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  font-size: 14px;
  font-weight: 600;
  color: #374151;
  margin-bottom: 6px;
}

.form-group input {
  width: 100%;
  padding: 12px 16px;
  border: 2px solid #e5e7eb;
  border-radius: 10px;
  font-size: 15px;
  color: #1f2937;
  background: #f9fafb;
  transition: border-color 0.2s, box-shadow 0.2s;
  box-sizing: border-box;
  outline: none;
}

.form-group input:focus {
  border-color: #0f3460;
  background: #fff;
  box-shadow: 0 0 0 4px rgba(15, 52, 96, 0.1);
}

.error-box {
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 10px;
  padding: 12px 16px;
  margin-bottom: 20px;
  color: #dc2626;
  font-size: 14px;
  font-weight: 500;
}

.btn-login {
  width: 100%;
  padding: 14px;
  background: linear-gradient(135deg, #0f3460, #16213e);
  color: white;
  border: none;
  border-radius: 10px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.15s, box-shadow 0.15s;
  margin-top: 4px;
}

.btn-login:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(15, 52, 96, 0.4);
}

.btn-login:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}
</style>
