<template>
  <div class="app-wrapper">
    <TechnologiesView v-if="currentView === 'technologies'" @back="currentView = 'game'" />

    <div v-else class="container">
      <div class="header-nav">
        <h1>Akinator de Tecnologías</h1>
        <button
          @click="currentView = 'technologies'"
          class="btn-icon-tech"
          title="Ver Tecnologías"
        >
          📖
        </button>
      </div>

      <p v-if="!gameStarted && !loading">Piensa en una tecnología y yo intentaré adivinarla!</p>

      <div v-if="error" class="error">
        {{ error }}
      </div>

      <div v-if="loading" class="loading">
        Cargando...
      </div>

      <div v-if="!gameStarted && !loading">
        <button @click="startNewGame" class="btn-primary">Comenzar Juego</button>
      </div>

    <div v-if="gameStarted && currentQuestion && !result && status === 'active'" class="game-container">
      <div class="question-section">
        <div class="question-box">
          <div class="question-text">{{ currentQuestion }}</div>
          <div class="possible-count" v-if="possibleCount > 0">
            Posibilidades restantes: {{ possibleCount }}
          </div>
        </div>

        <div class="button-group">
          <button @click="answerQuestion(true)" class="btn-yes" :disabled="loading">
            ✓ Sí
          </button>
          <button @click="answerQuestion(false)" class="btn-no" :disabled="loading">
            ✗ No
          </button>
          <button @click="answerQuestion(null)" class="btn-idk" :disabled="loading">
            ? No sé
          </button>
        </div>
      </div>

      <div v-if="questionDescription" class="description-panel">
        <div class="description-header">
          <span class="info-icon">💡</span>
          <span class="description-title">¿Qué significa esto?</span>
        </div>
        <div class="description-content">{{ questionDescription }}</div>
      </div>
    </div>

    <div v-if="result && status === 'guessed'" class="result-box">
      <div class="result-title">Creo que es...</div>
      <div class="technology-name">{{ result.name }}</div>
      <div class="technology-description">{{ result.description }}</div>
      <div class="technology-category">{{ result.category.replace('_', ' ') }}</div>

      <h2>¿Adiviné correctamente?</h2>
      <div class="button-group">
        <button @click="confirmResult(true)" class="btn-yes">Sí, correcto!</button>
        <button @click="confirmResult(false)" class="btn-no">No, fallaste</button>
      </div>
    </div>

    <div v-if="status === 'won' && !result" class="won-message">
      <div class="won-title">¡Ganaste!</div>
      <p>No pude adivinar tu tecnología. ¡Eres muy bueno!</p>
      <button @click="startNewGame" class="btn-secondary">Jugar de nuevo</button>
    </div>

    <div v-if="gameEnded" class="result-box">
      <div class="result-title" v-if="wonGame">¡Gané! 🎉</div>
      <div class="won-title" v-else>¡Ganaste! 😮</div>
      <p v-if="wonGame">¡Sabía que era {{ result.name }}!</p>
      <p v-else>Me venciste esta vez. ¡Juega de nuevo!</p>

      <div class="button-group">
        <button @click="startNewGame" class="btn-primary">Jugar de nuevo</button>
        <button @click="showComparison = !showComparison" class="btn-secondary">
          {{ showComparison ? 'Ocultar' : 'Verificar respuestas' }}
        </button>
      </div>

      <!-- Sección de comparación -->
      <div v-if="showComparison" class="comparison-section">
        <h3>Comparar con tecnología:</h3>
        <select v-model="selectedTechForComparison" @change="loadComparison" class="tech-selector">
          <option value="">-- Selecciona una tecnología --</option>
          <option v-for="tech in allTechnologies" :key="tech.id" :value="tech.id">
            {{ tech.name }}
          </option>
        </select>

        <div v-if="comparisonData" class="comparison-results">
          <div class="comparison-header">
            <h4>{{ comparisonData.technology.name }}</h4>
            <div class="comparison-stats">
              <span class="stat-match">✓ {{ comparisonData.summary.matches }} coinciden</span>
              <span class="stat-mismatch">✗ {{ comparisonData.summary.mismatches }} difieren</span>
              <span class="stat-skipped">? {{ comparisonData.summary.skipped }} salteadas</span>
              <span class="stat-percentage">{{ comparisonData.summary.match_percentage }}% coincidencia</span>
            </div>
          </div>

          <div class="comparison-table">
            <div
              v-for="(item, index) in comparisonData.comparison"
              :key="index"
              class="comparison-row"
              :class="'status-' + item.match"
            >
              <div class="comparison-question">
                <span class="match-icon">
                  {{ item.match === 'match' ? '✓' : item.match === 'mismatch' ? '✗' : '?' }}
                </span>
                {{ item.question }}
              </div>
              <div class="comparison-answers">
                <div class="answer-col">
                  <span class="answer-label">Tu respuesta:</span>
                  <span class="answer-value">{{ item.user_answer }}</span>
                </div>
                <div class="answer-col">
                  <span class="answer-label">{{ comparisonData.technology.name }}:</span>
                  <span class="answer-value">{{ item.tech_answer }}</span>
                </div>
              </div>
              <div v-if="item.reason" class="comparison-reason">
                💡 {{ item.reason }}
              </div>
            </div>
          </div>
        </div>

        <div v-if="comparisonLoading" class="loading">Cargando comparación...</div>
        <div v-if="comparisonError" class="error">{{ comparisonError }}</div>
      </div>
    </div>
  </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { gameService } from './services/api'
import TechnologiesView from './components/TechnologiesView.vue'

export default {
  name: 'App',
  components: {
    TechnologiesView
  },
  setup() {
    const currentView = ref('game')
    const gameStarted = ref(false)
    const sessionId = ref(null)
    const currentQuestion = ref('')
    const questionDescription = ref(null)
    const result = ref(null)
    const status = ref('')
    const possibleCount = ref(0)
    const loading = ref(false)
    const error = ref('')
    const gameEnded = ref(false)
    const wonGame = ref(false)

    const startNewGame = async () => {
      try {
        loading.value = true
        error.value = ''
        gameStarted.value = false
        result.value = null
        gameEnded.value = false
        wonGame.value = false

        const response = await gameService.startGame()
        sessionId.value = response.session_id
        currentQuestion.value = response.question
        questionDescription.value = response.question_description
        gameStarted.value = true
        status.value = 'active'
      } catch (err) {
        error.value = 'Error al iniciar el juego: ' + (err.response?.data?.detail || err.message)
      } finally {
        loading.value = false
      }
    }

    const answerQuestion = async (answer) => {
      try {
        loading.value = true
        error.value = ''

        const response = await gameService.answerQuestion(sessionId.value, answer)

        status.value = response.status
        possibleCount.value = response.possible_count

        if (response.status === 'active') {
          currentQuestion.value = response.question
          questionDescription.value = response.question_description
        } else if (response.status === 'guessed') {
          result.value = response.result
        } else if (response.status === 'won') {
          gameEnded.value = true
          wonGame.value = false
        }
      } catch (err) {
        error.value = 'Error al procesar la respuesta: ' + (err.response?.data?.detail || err.message)
      } finally {
        loading.value = false
      }
    }

    const confirmResult = async (correct) => {
      try {
        loading.value = true
        error.value = ''

        await gameService.confirmGuess(sessionId.value, correct)

        gameEnded.value = true
        wonGame.value = correct

        // Cargar tecnologías para la comparación
        loadAllTechnologies()
      } catch (err) {
        error.value = 'Error al confirmar el resultado: ' + (err.response?.data?.detail || err.message)
      } finally {
        loading.value = false
      }
    }

    // Variables para la comparación de respuestas
    const showComparison = ref(false)
    const allTechnologies = ref([])
    const selectedTechForComparison = ref('')
    const comparisonData = ref(null)
    const comparisonLoading = ref(false)
    const comparisonError = ref('')

    const loadAllTechnologies = async () => {
      try {
        const response = await gameService.getAllTechnologies()
        allTechnologies.value = response
      } catch (err) {
        console.error('Error al cargar tecnologías:', err)
      }
    }

    const loadComparison = async () => {
      if (!selectedTechForComparison.value || !sessionId.value) return

      try {
        comparisonLoading.value = true
        comparisonError.value = ''
        comparisonData.value = null

        const response = await gameService.compareAnswers(
          sessionId.value,
          selectedTechForComparison.value
        )
        comparisonData.value = response
      } catch (err) {
        comparisonError.value = 'Error al cargar la comparación: ' + (err.response?.data?.detail || err.message)
      } finally {
        comparisonLoading.value = false
      }
    }

    return {
      currentView,
      gameStarted,
      currentQuestion,
      questionDescription,
      result,
      status,
      possibleCount,
      loading,
      error,
      gameEnded,
      wonGame,
      startNewGame,
      answerQuestion,
      confirmResult,
      showComparison,
      allTechnologies,
      selectedTechForComparison,
      comparisonData,
      comparisonLoading,
      comparisonError,
      loadComparison
    }
  }
}
</script>
