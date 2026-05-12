<template>
  <div class="home-page">
    <div class="page-header">
      <h2>文档列表</h2>
      <div>
        <el-button type="primary" @click="showEditor = true">新建文档</el-button>
        <el-button @click="showGenerate = true">AI 生成</el-button>
      </div>
    </div>

    <el-table :data="docStore.documents" v-loading="docStore.loading" stripe>
      <el-table-column prop="id" label="ID" width="80" />
      <el-table-column prop="title" label="标题">
        <template #default="{ row }">
          <el-link type="primary" @click="$router.push(`/documents/${row.id}`)">{{ row.title }}</el-link>
        </template>
      </el-table-column>
      <el-table-column prop="format" label="格式" width="100" />
      <el-table-column label="更新时间" width="180">
        <template #default="{ row }">{{ new Date(row.updated_at).toLocaleString() }}</template>
      </el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="{ row }">
          <el-button size="small" @click="editDocument(row)">编辑</el-button>
          <el-popconfirm title="确认删除？" @confirm="handleDelete(row.id)">
            <template #reference>
              <el-button size="small" type="danger">删除</el-button>
            </template>
          </el-popconfirm>
        </template>
      </el-table-column>
    </el-table>

    <DocumentEditor
      :visible="showEditor"
      :document="editingDoc"
      @update:visible="showEditor = $event"
      @save="handleSave"
    />

    <!-- AI Generate Dialog -->
    <el-dialog v-model="showGenerate" title="AI 生成文档" width="500px">
      <el-form label-position="top">
        <el-form-item label="主题">
          <el-input v-model="genTopic" placeholder="输入文档主题，AI 将自动生成..." />
        </el-form-item>
        <el-form-item label="格式">
          <el-select v-model="genFormat">
            <el-option label="Markdown" value="markdown" />
            <el-option label="纯文本" value="text" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showGenerate = false">取消</el-button>
        <el-button type="primary" :loading="genLoading" @click="handleGenerate">生成</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useDocumentStore } from '../stores/documents'
import DocumentEditor from '../components/DocumentEditor.vue'
import api from '../api'
import { ElMessage } from 'element-plus'

const docStore = useDocumentStore()
const showEditor = ref(false)
const editingDoc = ref(null)
const showGenerate = ref(false)
const genTopic = ref('')
const genFormat = ref('markdown')
const genLoading = ref(false)

onMounted(() => docStore.fetchDocuments())

function editDocument(doc) {
  editingDoc.value = doc
  showEditor.value = true
}

async function handleSave({ isEdit, ...data }) {
  try {
    if (isEdit) {
      await docStore.editDocument(editingDoc.value.id, data)
      ElMessage.success('保存成功')
    } else {
      await docStore.saveDocument(data)
      ElMessage.success('创建成功')
    }
    showEditor.value = false
    editingDoc.value = null
    docStore.fetchDocuments()
  } catch {
    ElMessage.error('操作失败')
  }
}

async function handleDelete(id) {
  try {
    await docStore.removeDocument(id)
    ElMessage.success('已删除')
  } catch {
    ElMessage.error('删除失败')
  }
}

async function handleGenerate() {
  genLoading.value = true
  try {
    const res = await api.generateDocument({ topic: genTopic.value, format: genFormat.value })
    await docStore.saveDocument({ title: res.data.title, content: res.data.content, format: genFormat.value })
    ElMessage.success('AI 文档已生成并保存')
    showGenerate.value = false
    genTopic.value = ''
    docStore.fetchDocuments()
  } catch {
    ElMessage.error('生成失败，请检查 OpenAI 配置')
  } finally {
    genLoading.value = false
  }
}
</script>

<style scoped>
.home-page { padding: 24px; background: #fff; border-radius: 8px; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.page-header h2 { margin: 0; }
</style>
