import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../api'

export const useDocumentStore = defineStore('documents', () => {
  const documents = ref([])
  const currentDocument = ref(null)
  const loading = ref(false)

  async function fetchDocuments() {
    loading.value = true
    try {
      const res = await api.listDocuments()
      documents.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function fetchDocument(id) {
    loading.value = true
    try {
      const res = await api.getDocument(id)
      currentDocument.value = res.data
    } finally {
      loading.value = false
    }
  }

  async function saveDocument(data) {
    const res = await api.createDocument(data)
    return res.data
  }

  async function editDocument(id, data) {
    const res = await api.updateDocument(id, data)
    return res.data
  }

  async function removeDocument(id) {
    await api.deleteDocument(id)
    documents.value = documents.value.filter(d => d.id !== id)
  }

  return {
    documents, currentDocument, loading,
    fetchDocuments, fetchDocument, saveDocument, editDocument, removeDocument,
  }
})
