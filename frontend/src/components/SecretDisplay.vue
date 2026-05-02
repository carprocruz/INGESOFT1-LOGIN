<template>
  <div class="secret-wrapper">
    <div class="secret-card">
      <div class="success-icon">✅</div>
      <h1>¡Login Exitoso!</h1>
      <p class="subtitle">Has iniciado sesión correctamente. Tu frase secreta es:</p>

      <div class="secret-box">
        <p class="secret-text">{{ secretPhrase }}</p>
      </div>

      <button @click="handleLogout" class="btn-logout">
        🚪 Cerrar Sesión
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'SecretDisplay',
  props: {
    secretPhrase: {
      type: String,
      required: true,
    },
  },
  emits: ['logout'],
  methods: {
    handleLogout() {
      this.$emit('logout')
    },
  },
}
</script>

<style scoped>
.secret-wrapper {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #064e3b 0%, #065f46 50%, #047857 100%);
  padding: 20px;
}

.secret-card {
  background: #ffffff;
  border-radius: 20px;
  padding: 48px 40px;
  width: 100%;
  max-width: 480px;
  text-align: center;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.4);
}

.success-icon {
  font-size: 56px;
  margin-bottom: 16px;
}

h1 {
  font-size: 30px;
  font-weight: 700;
  color: #064e3b;
  margin: 0 0 12px 0;
}

.subtitle {
  color: #6b7280;
  font-size: 15px;
  margin: 0 0 28px 0;
}

.secret-box {
  background: #f0fdf4;
  border: 2px dashed #16a34a;
  border-radius: 14px;
  padding: 24px 20px;
  margin-bottom: 32px;
}

.secret-text {
  color: #15803d;
  font-size: 17px;
  font-weight: 600;
  margin: 0;
  line-height: 1.6;
}

.btn-logout {
  padding: 12px 32px;
  background: transparent;
  color: #374151;
  border: 2px solid #d1d5db;
  border-radius: 10px;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: border-color 0.2s, color 0.2s, transform 0.15s;
}

.btn-logout:hover {
  border-color: #064e3b;
  color: #064e3b;
  transform: translateY(-2px);
}
</style>
