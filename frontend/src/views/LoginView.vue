<template>
  <LoginForm @login-success="onLoginSuccess" />
</template>

<script>
import LoginForm from '../components/LoginForm.vue'

export default {
  name: 'LoginView',
  components: { LoginForm },
  methods: {
    onLoginSuccess(secretPhrase) {
      this.$router.push({
        name: 'secret',
        params: { secretPhrase },
      })
    },
  },
}
</script>
