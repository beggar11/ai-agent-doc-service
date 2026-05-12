<template>
  <div class="qa-page">
    <h2>AI 问答</h2>
    <p class="subtitle">基于已存储的文档内容，向 AI 提问获取答案。</p>
    <QAChat />
  </div>
</template>

<script setup>
import QAChat from '../components/QAChat.vue'
</script>

<style scoped>
.qa-page { padding: 24px; background: #fff; border-radius: 8px; }
.qa-page h2 { margin: 0 0 8px; }
.subtitle { color: #909399; margin: 0 0 20px; }
</style>
