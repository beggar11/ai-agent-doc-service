<template>
  <div class="document-page">
    <div v-if="docStore.loading" style="text-align: center; padding: 60px;">
      <el-icon class="is-loading" :size="32"><Loading /></el-icon>
    </div>
    <template v-else-if="docStore.currentDocument">
      <div class="page-header">
        <el-button @click="$router.push('/')" :icon="'ArrowLeft'">返回列表</el-button>
        <div>
          <el-button @click="showEditor = true">编辑</el-button>
          <el-button @click="showVersions = true">版本历史</el-button>
        </div>
      </div>
      <div class="document-content">
        <h1>{{ docStore.currentDocument.title }}</h1>
        <div class="meta">
          <el-tag size="small">{{ docStore.currentDocument.format }}</el-tag>
          <span>更新于 {{ new Date(docStore.currentDocument.updated_at).toLocaleString() }}</span>
        </div>
        <div class="body" v-html="renderContent()"></div>
      </div>
    </template>
    <el-empty v-else description="文档不存在" />

    <DocumentEditor
      :visible="showEditor"
      :document="docStore.currentDocument"
      @update:visible="showEditor = $event"
      @save="handleUpdate"
    />
    <VersionHistory
      :visible="showVersions"
      :document-id="Number($route.params.id)"
      @update:visible="showVersions = $event"
    />
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import { marked } from 'marked'
import { useDocumentStore } from '../stores/documents'
import DocumentEditor from '../components/DocumentEditor.vue'
import VersionHistory from '../components/VersionHistory.vue'
import { ElMessage } from 'element-plus'

const route = useRoute()
const docStore = useDocumentStore()
const showEditor = ref(false)
const showVersions = ref(false)

onMounted(() => loadDocument())
watch(() => route.params.id, () => loadDocument())

function loadDocument() {
  const id = Number(route.params.id)
  if (id) docStore.fetchDocument(id)
}

function renderContent() {
  if (!docStore.currentDocument) return ''
  if (docStore.currentDocument.format === 'markdown') {
    return marked(docStore.currentDocument.content || '')
  }
  return `<pre>${escapeHtml(docStore.currentDocument.content || '')}</pre>`
}

function escapeHtml(text) {
  return text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
}

async function handleUpdate(data) {
  try {
    const id = Number(route.params.id)
    await docStore.editDocument(id, { title: data.title, content: data.content, message: data.message })
    ElMessage.success('保存成功')
    showEditor.value = false
    loadDocument()
  } catch {
    ElMessage.error('保存失败')
  }
}
</script>

<style scoped>
.document-page { padding: 24px; background: #fff; border-radius: 8px; }
.page-header { display: flex; justify-content: space-between; margin-bottom: 24px; }
.document-content h1 { margin: 0 0 8px; font-size: 1.8em; }
.meta { display: flex; align-items: center; gap: 12px; color: #909399; margin-bottom: 24px; }
.body { line-height: 1.8; }
.body :deep(pre) { background: #f5f7fa; padding: 16px; border-radius: 4px; overflow-x: auto; }
.body :deep(code) { background: #f5f7fa; padding: 2px 6px; border-radius: 3px; }
.body :deep(blockquote) { border-left: 4px solid #409eff; padding-left: 16px; color: #606266; }
</style>
