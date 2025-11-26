<template>
  <div class="technologies-view">
    <div class="header">
      <h1>🔍 Base de Datos de Tecnologías</h1>
      <button @click="$emit('back')" class="btn-back">← Volver al Juego</button>
    </div>

    <div v-if="loading" class="loading">Cargando tecnologías...</div>

    <div v-else-if="error" class="error">
      Error al cargar: {{ error }}
    </div>

    <div v-else class="technologies-list">
      <div class="stats-summary">
        <div class="stat-card">
          <div class="stat-number">{{ technologies.length }}</div>
          <div class="stat-label">Tecnologías</div>
        </div>
        <div class="stat-card">
          <div class="stat-number">106</div>
          <div class="stat-label">Preguntas</div>
        </div>
      </div>

      <div class="search-box">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="🔎 Buscar tecnología..."
          class="search-input"
        />
      </div>

      <div class="tech-grid">
        <div
          v-for="tech in filteredTechnologies"
          :key="tech.id"
          class="tech-card"
          :class="{ 'expanded': expandedTech === tech.id }"
        >
          <div class="tech-header" @click="toggleTech(tech.id)">
            <div class="tech-info">
              <h3>{{ tech.name }}</h3>
              <p class="tech-description">{{ tech.description }}</p>
              <span class="tech-category">{{ tech.category }}</span>
            </div>
            <div class="tech-stats">
              <div class="stat-item yes">✓ {{ tech.stats.yes_count }}</div>
              <div class="stat-item no">✗ {{ tech.stats.no_count }}</div>
              <div class="stat-item unknown">? {{ tech.stats.unknown_count }}</div>
              <div class="coverage-badge">{{ tech.stats.coverage_percent }}% datos</div>
            </div>
            <div class="expand-icon">{{ expandedTech === tech.id ? '▼' : '▶' }}</div>
          </div>

          <div v-if="expandedTech === tech.id" class="tech-details">
            <div v-if="loadingDetails" class="loading-details">
              Cargando detalles...
            </div>
            <div v-else-if="techDetails" class="characteristics-list">
              <h4>Características ({{ techDetails.characteristics.length }})</h4>

              <div class="filter-buttons">
                <button
                  @click="filterAnswer = 'all'"
                  :class="{ active: filterAnswer === 'all' }"
                  class="filter-btn"
                >
                  Todas
                </button>
                <button
                  @click="filterAnswer = 'Sí'"
                  :class="{ active: filterAnswer === 'Sí' }"
                  class="filter-btn yes"
                >
                  ✓ Sí
                </button>
                <button
                  @click="filterAnswer = 'No'"
                  :class="{ active: filterAnswer === 'No' }"
                  class="filter-btn no"
                >
                  ✗ No
                </button>
              </div>

              <div class="characteristics-table">
                <div
                  v-for="char in filteredCharacteristics"
                  :key="char.question_id"
                  class="char-row"
                  :class="'answer-' + char.answer.toLowerCase().replace(' ', '-')"
                >
                  <div class="char-header-row">
                    <div class="char-question">
                      <span class="answer-badge">{{ char.answer === 'Sí' ? '✓' : char.answer === 'No' ? '✗' : '?' }}</span>
                      {{ char.question }}
                    </div>
                    <div class="edit-buttons">
                      <button
                        @click="updateAnswer(char.question_id, true)"
                        class="edit-btn yes"
                        :class="{ active: char.answer === 'Sí' }"
                        title="Marcar como Sí"
                      >
                        ✓
                      </button>
                      <button
                        @click="updateAnswer(char.question_id, false)"
                        class="edit-btn no"
                        :class="{ active: char.answer === 'No' }"
                        title="Marcar como No"
                      >
                        ✗
                      </button>
                    </div>
                  </div>
                  <div class="char-category">{{ char.category }}</div>
                  <div v-if="char.description" class="char-description">
                    💡 {{ char.description }}
                  </div>

                  <!-- Justificación/Motivo -->
                  <div class="char-reason-section">
                    <label class="reason-label">
                      📝 Justificación:
                    </label>
                    <textarea
                      v-model="char.reason"
                      @blur="updateReason(char.question_id, char.reason)"
                      class="reason-input"
                      placeholder="Explica por qué es Sí o No..."
                      rows="2"
                    ></textarea>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

export default {
  name: 'TechnologiesView',
  emits: ['back'],
  setup() {
    const technologies = ref([])
    const loading = ref(true)
    const error = ref(null)
    const expandedTech = ref(null)
    const techDetails = ref(null)
    const loadingDetails = ref(false)
    const searchQuery = ref('')
    const filterAnswer = ref('all')

    const API_URL = import.meta.env.VITE_API_URL || '/api'

    const loadTechnologies = async () => {
      try {
        loading.value = true
        error.value = null
        const response = await axios.get(`${API_URL}/technologies/detailed`)
        technologies.value = response.data.technologies
      } catch (err) {
        error.value = err.message
      } finally {
        loading.value = false
      }
    }

    const loadTechDetails = async (techId) => {
      try {
        loadingDetails.value = true
        const response = await axios.get(`${API_URL}/technologies/${techId}/characteristics`)
        techDetails.value = response.data
      } catch (err) {
        error.value = err.message
      } finally {
        loadingDetails.value = false
      }
    }

    const toggleTech = async (techId) => {
      if (expandedTech.value === techId) {
        expandedTech.value = null
        techDetails.value = null
      } else {
        expandedTech.value = techId
        await loadTechDetails(techId)
        filterAnswer.value = 'all'
      }
    }

    const filteredTechnologies = computed(() => {
      if (!searchQuery.value) return technologies.value
      const query = searchQuery.value.toLowerCase()
      return technologies.value.filter(tech =>
        tech.name.toLowerCase().includes(query) ||
        tech.description.toLowerCase().includes(query) ||
        tech.category.toLowerCase().includes(query)
      )
    })

    const filteredCharacteristics = computed(() => {
      if (!techDetails.value) return []
      if (filterAnswer.value === 'all') return techDetails.value.characteristics
      return techDetails.value.characteristics.filter(
        char => char.answer === filterAnswer.value
      )
    })

    const updateAnswer = async (questionId, answer) => {
      if (!expandedTech.value) return

      try {
        // Buscar la característica actual para mantener el reason
        const currentChar = techDetails.value?.characteristics.find(
          c => c.question_id === questionId
        )

        await axios.put(
          `${API_URL}/technologies/${expandedTech.value}/characteristics/${questionId}`,
          { answer: answer, reason: currentChar?.reason || null }
        )

        // Recargar detalles de la tecnología
        await loadTechDetails(expandedTech.value)

        // Recargar lista de tecnologías para actualizar estadísticas
        await loadTechnologies()
      } catch (err) {
        error.value = 'Error al actualizar: ' + err.message
      }
    }

    const updateReason = async (questionId, reason) => {
      if (!expandedTech.value) return

      try {
        // Buscar la característica actual para mantener el answer
        const currentChar = techDetails.value?.characteristics.find(
          c => c.question_id === questionId
        )

        if (!currentChar) return

        // Convertir la respuesta a boolean
        const answerValue = currentChar.answer === 'Sí' ? true :
                           currentChar.answer === 'No' ? false : null

        await axios.put(
          `${API_URL}/technologies/${expandedTech.value}/characteristics/${questionId}`,
          { answer: answerValue, reason: reason || null }
        )
      } catch (err) {
        error.value = 'Error al actualizar justificación: ' + err.message
      }
    }

    onMounted(() => {
      loadTechnologies()
    })

    return {
      technologies,
      loading,
      error,
      expandedTech,
      techDetails,
      loadingDetails,
      searchQuery,
      filterAnswer,
      toggleTech,
      filteredTechnologies,
      filteredCharacteristics,
      updateAnswer,
      updateReason
    }
  }
}
</script>

<style scoped>
.technologies-view {
  padding: 20px;
  max-width: 1400px;
  margin: 0 auto;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.header h1 {
  font-size: 2.5rem;
  color: var(--primary-color);
  margin: 0;
}

.btn-back {
  padding: 12px 24px;
  background: var(--primary-color);
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 600;
  transition: all 0.3s;
}

.btn-back:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.3);
}

.stats-summary {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 20px;
  margin-bottom: 30px;
}

.stat-card {
  background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
  padding: 25px;
  border-radius: 15px;
  text-align: center;
  color: white;
}

.stat-number {
  font-size: 3rem;
  font-weight: bold;
  margin-bottom: 5px;
}

.stat-label {
  font-size: 1rem;
  opacity: 0.9;
}

.search-box {
  margin-bottom: 25px;
}

.search-input {
  width: 100%;
  padding: 15px 20px;
  font-size: 1.1rem;
  border: 2px solid #e0e0e0;
  border-radius: 10px;
  transition: all 0.3s;
}

.search-input:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.tech-grid {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.tech-card {
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  overflow: hidden;
  transition: all 0.3s;
}

.tech-card:hover {
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.15);
}

.tech-header {
  display: grid;
  grid-template-columns: 1fr auto auto;
  gap: 20px;
  padding: 20px;
  cursor: pointer;
  align-items: center;
}

.tech-info h3 {
  margin: 0 0 8px 0;
  font-size: 1.5rem;
  color: var(--primary-color);
}

.tech-description {
  margin: 0 0 8px 0;
  color: #666;
}

.tech-category {
  display: inline-block;
  padding: 4px 12px;
  background: #f0f0f0;
  border-radius: 12px;
  font-size: 0.85rem;
  color: #666;
}

.tech-stats {
  display: flex;
  gap: 12px;
  align-items: center;
}

.stat-item {
  padding: 6px 12px;
  border-radius: 8px;
  font-weight: 600;
  font-size: 0.9rem;
}

.stat-item.yes {
  background: #d4edda;
  color: #155724;
}

.stat-item.no {
  background: #f8d7da;
  color: #721c24;
}

.stat-item.unknown {
  background: #fff3cd;
  color: #856404;
}

.coverage-badge {
  padding: 6px 12px;
  background: var(--primary-color);
  color: white;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
}

.expand-icon {
  font-size: 1.5rem;
  color: var(--primary-color);
  transition: transform 0.3s;
}

.tech-card.expanded .expand-icon {
  transform: rotate(0deg);
}

.tech-details {
  border-top: 2px solid #f0f0f0;
  padding: 20px;
  background: #fafafa;
}

.characteristics-list h4 {
  margin: 0 0 15px 0;
  font-size: 1.3rem;
  color: var(--primary-color);
}

.filter-buttons {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
  flex-wrap: wrap;
}

.filter-btn {
  padding: 8px 16px;
  border: 2px solid #e0e0e0;
  background: white;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: all 0.3s;
}

.filter-btn:hover {
  border-color: var(--primary-color);
}

.filter-btn.active {
  background: var(--primary-color);
  color: white;
  border-color: var(--primary-color);
}

.filter-btn.yes.active {
  background: #28a745;
  border-color: #28a745;
}

.filter-btn.no.active {
  background: #dc3545;
  border-color: #dc3545;
}

.filter-btn.unknown.active {
  background: #ffc107;
  border-color: #ffc107;
}

.characteristics-table {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.char-row {
  padding: 15px;
  background: white;
  border-radius: 8px;
  border-left: 4px solid #ccc;
}

.char-row.answer-sí {
  border-left-color: #28a745;
  background: #f8fff9;
}

.char-row.answer-no {
  border-left-color: #dc3545;
  background: #fff8f8;
}

.char-row.answer-sin-información {
  border-left-color: #ffc107;
  background: #fffef8;
}

.char-header-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 5px;
}

.char-question {
  font-size: 1.1rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 10px;
  flex: 1;
  color: #1a1a1a;
}

.edit-buttons {
  display: flex;
  gap: 8px;
  flex-shrink: 0;
}

.edit-btn {
  min-width: 40px;
  height: 40px;
  padding: 0 10px;
  border: 2px solid #ccc;
  background: white;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1.2rem;
  font-weight: 600;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #333;
}

.edit-btn:hover {
  transform: scale(1.05);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.edit-btn.yes {
  border-color: #28a745;
  color: #28a745;
}

.edit-btn.yes:hover {
  background: #e8f5e9;
}

.edit-btn.no {
  border-color: #dc3545;
  color: #dc3545;
}

.edit-btn.no:hover {
  background: #ffebee;
}

.edit-btn.delete {
  border-color: #ff9800;
  color: #ff9800;
}

.edit-btn.delete:hover {
  background: #fff3e0;
}

.edit-btn.active {
  font-weight: bold;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

.edit-btn.yes.active {
  background: #28a745;
  border-color: #28a745;
  color: white;
}

.edit-btn.no.active {
  background: #dc3545;
  border-color: #dc3545;
  color: white;
}

.edit-btn.delete.active {
  background: #ff9800;
  border-color: #ff9800;
  color: white;
}

.answer-badge {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  font-size: 0.9rem;
  font-weight: bold;
}

.answer-sí .answer-badge {
  background: #28a745;
  color: white;
}

.answer-no .answer-badge {
  background: #dc3545;
  color: white;
}

.answer-sin-información .answer-badge {
  background: #ffc107;
  color: white;
}

.char-category {
  font-size: 0.85rem;
  color: #666;
  margin-bottom: 8px;
  font-style: italic;
}

.char-description {
  font-size: 0.9rem;
  color: #555;
  background: #fff;
  padding: 10px;
  border-radius: 6px;
  margin-top: 8px;
  border-left: 3px solid var(--primary-color);
}

.char-reason-section {
  margin-top: 12px;
  padding-top: 12px;
  border-top: 1px solid #e0e0e0;
}

.reason-label {
  display: block;
  font-size: 0.9rem;
  font-weight: 600;
  color: #444;
  margin-bottom: 6px;
}

.reason-input {
  width: 100%;
  padding: 10px;
  border: 2px solid #e0e0e0;
  border-radius: 6px;
  font-size: 0.95rem;
  font-family: inherit;
  resize: vertical;
  transition: all 0.3s;
  color: #333;
  background: #fafafa;
}

.reason-input:focus {
  outline: none;
  border-color: var(--primary-color);
  background: white;
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.reason-input::placeholder {
  color: #999;
  font-style: italic;
}

.loading, .error {
  text-align: center;
  padding: 40px;
  font-size: 1.2rem;
}

.error {
  color: #dc3545;
}

.loading-details {
  text-align: center;
  padding: 20px;
  color: #666;
}
</style>
