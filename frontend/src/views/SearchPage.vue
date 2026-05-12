<template>
  <div class="search-page">
    <h2>搜索</h2>
    <div class="search-bar">
      <el-input
        v-model="query"
        placeholder="输入关键词搜索文档..."
        size="large"
        @keyup.enter="search"
      >
        <template #append>
          <el-button :loading="loading" @click="search">搜索</el-button>
        </template>
      </el-input>
    </div>
    <div v-if="searched" class="results">
      <p class="result-info">找到 {{ results.length }} 条结果</p>
      <el-card v-for="item in results" :key="item.id" class="result-card" @click="$router.push(`/documents/${item.id}`)">
        <h3>{{ item.title }}</h3>
        <p class="snippet">{{ item.content }}</p>
        <div class="result-meta">
          <el-tag size="small">{{ item.source === 'vector' ? '语义匹配' : '关键词匹配' }}</el-tag>
        </div>
      </el-card>
      <el-empty v-if="!results.length && searched" description="未找到相关文档" />
    </div>
    <el-empty v-if="!searched" description="输入关键词开始搜索" />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../api'

const query = ref('')
const results = ref([])
const loading = ref(false)
const searched = ref(false)

async function search() {
  if (!query.value.trim()) return
  loading.value = true
  searched.value = true
  try {
    const res = await api.search({ query: query.value })
    results.value = res.data.results
  } catch {
    results.value = []
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.search-page { padding: 24px; background: #fff; border-radius: 8px; }
.search-page h2 { margin: 0 0 20px; }
.search-bar { max-width: 600px; margin-bottom: 24px; }
.result-info { color: #909399; margin-bottom: 12px; }
.result-card { margin-bottom: 12px; cursor: pointer; }
.result-card:hover { box-shadow: 0 4px 12px rgba(0,0,0,.1); }
.result-card h3 { margin: 0 0 8px; }
.snippet { color: #606266; font-size: 0.9em; margin: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.result-meta { margin-top: 8px; }
</style>
