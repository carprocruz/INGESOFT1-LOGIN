<template>
  <SecretDisplay :secretPhrase="secretPhrase" @logout="onLogout" />
</template>

<script>
import SecretDisplay from '../components/SecretDisplay.vue'

export default {
  name: 'SecretView',
  components: { SecretDisplay },
  data() {
    return {
      secretPhrase: '',
    }
  },
  created() {
    const phrase = this.$route.params.secretPhrase
    if (!phrase) {
      this.$router.push('/')
      return
    }
    this.secretPhrase = phrase
  },
  methods: {
    onLogout() {
      this.$router.push('/')
    },
  },
}
</script>
