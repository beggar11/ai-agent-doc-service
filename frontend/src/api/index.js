import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
})

export default {
  // Documents
  createDocument(data) { return api.post('/documents', data) },
  listDocuments() { return api.get('/documents') },
  getDocument(id) { return api.get(`/documents/${id}`) },
  updateDocument(id, data) { return api.put(`/documents/${id}`, data) },
  deleteDocument(id) { return api.delete(`/documents/${id}`) },

  // Versions
  listVersions(docId) { return api.get(`/documents/${docId}/versions`) },
  getVersion(docId, versionId) { return api.get(`/documents/${docId}/versions/${versionId}`) },

  // Search
  search(params) { return api.post('/search', params) },

  // QA
  askQuestion(data) { return api.post('/qa', data) },

  // Generate
  generateDocument(data) { return api.post('/generate', data) },
}
