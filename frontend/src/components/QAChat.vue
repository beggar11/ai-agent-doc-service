<template>
  <div class="qa-chat">
    <div class="messages" ref="msgContainer">
      <div v-for="(msg, i) in messages" :key="i" :class="['message', msg.role]">
        <div class="content">
          <div v-if="msg.role === 'assistant'" class="answer" v-html="renderMarkdown(msg.content)"></div>
          <div v-else>{{ msg.content }}</div>
          <div v-if="msg.sources?.length" class="sources">
            <p>参考文档：</p>
            <el-tag v-for="s in msg.sources" :key="s.doc_id" size="small" style="margin: 2px;">
              文档 #{{ s.doc_id }}
            </el-tag>
          </div>
        </div>
      </div>
      <div v-if="loading" class="message assistant">
        <div class="content"><el-icon class="is-loading"><Loading /></el-icon> 思考中...</div>
      </div>
    </div>
    <div class="input-area">
      <el-input
        v-model="question"
        placeholder="输入问题，AI 将基于已有文档回答..."
        @keyup.enter="ask"
      >
        <template #append>
          <el-button :disabled="!question.trim() || loading" @click="ask">提问</el-button>
        </template>
      </el-input>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from 'vue'
import { marked } from 'marked'
import api from '../api'

const question = ref('')
const messages = ref([])
const loading = ref(false)
const msgContainer = ref(null)

function renderMarkdown(text) {
  return marked(text || '')
}

async function ask() {
  const q = question.value.trim()
  if (!q || loading.value) return
  messages.value.push({ role: 'user', content: q })
  question.value = ''
  loading.value = true
  await scrollDown()
  try {
    const res = await api.askQuestion({ question: q })
    messages.value.push({
      role: 'assistant',
      content: res.data.answer,
      sources: res.data.sources,
    })
  } catch {
    messages.value.push({ role: 'assistant', content: '抱歉，问答服务暂时不可用。' })
  } finally {
    loading.value = false
    await scrollDown()
  }
}

async function scrollDown() {
  await nextTick()
  if (msgContainer.value) {
    msgContainer.value.scrollTop = msgContainer.value.scrollHeight
  }
}
</script>

<style scoped>
.qa-chat { display: flex; flex-direction: column; height: 70vh; }
.messages { flex: 1; overflow-y: auto; padding: 16px; }
.message { margin-bottom: 16px; }
.message.user { text-align: right; }
.message.user .content { display: inline-block; background: #409eff; color: #fff; padding: 10px 16px; border-radius: 12px; max-width: 70%; }
.message.assistant .content { background: #fff; padding: 12px 16px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,.1); }
.sources { margin-top: 8px; padding-top: 8px; border-top: 1px solid #ebeef5; }
.input-area { padding: 16px; background: #fff; border-top: 1px solid #ebeef5; }
</style>
