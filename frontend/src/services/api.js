import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || '/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const gameService = {
  async startGame() {
    const response = await api.post('/game/start')
    return response.data
  },

  async answerQuestion(sessionId, answer) {
    const response = await api.post('/game/answer', {
      session_id: sessionId,
      answer: answer
    })
    return response.data
  },

  async confirmGuess(sessionId, correct) {
    const response = await api.post('/game/confirm', null, {
      params: {
        session_id: sessionId,
        correct: correct
      }
    })
    return response.data
  },

  async getTechnologies() {
    const response = await api.get('/technologies')
    return response.data
  },

  async getAllTechnologies() {
    const response = await api.get('/technologies')
    return response.data
  },

  async compareAnswers(sessionId, techId) {
    const response = await api.get(`/game/${sessionId}/compare/${techId}`)
    return response.data
  }
}

export default api
