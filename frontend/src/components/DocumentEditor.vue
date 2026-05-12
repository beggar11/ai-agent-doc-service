<template>
  <el-dialog
    :model-value="visible"
    :title="isEdit ? '编辑文档' : '新建文档'"
    width="700px"
    @update:model-value="$emit('update:visible', $event)"
    @open="resetForm"
  >
    <el-form :model="form" label-position="top">
      <el-form-item label="标题">
        <el-input v-model="form.title" placeholder="输入文档标题" />
      </el-form-item>
      <el-form-item label="格式">
        <el-select v-model="form.format">
          <el-option label="Markdown" value="markdown" />
          <el-option label="纯文本" value="text" />
        </el-select>
      </el-form-item>
      <el-form-item label="内容">
        <el-input
          v-model="form.content"
          type="textarea"
          :rows="16"
          placeholder="输入文档内容（支持 Markdown）"
        />
      </el-form-item>
      <el-form-item v-if="isEdit" label="变更说明">
        <el-input v-model="form.message" placeholder="本次修改的说明" />
      </el-form-item>
    </el-form>
    <template #footer>
      <el-button @click="$emit('update:visible', false)">取消</el-button>
      <el-button type="primary" :loading="saving" @click="handleSave">
        {{ isEdit ? '保存' : '创建' }}
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup>
import { reactive, ref, watch } from 'vue'

const props = defineProps({
  visible: Boolean,
  document: Object,
})
const emit = defineEmits(['update:visible', 'save'])

const saving = ref(false)
const form = reactive({
  title: '',
  content: '',
  format: 'markdown',
  message: '',
})

const isEdit = ref(false)

function resetForm() {
  isEdit.value = !!props.document
  if (props.document) {
    form.title = props.document.title
    form.content = props.document.content
    form.format = props.document.format
    form.message = ''
  } else {
    form.title = ''
    form.content = ''
    form.format = 'markdown'
    form.message = ''
  }
}

async function handleSave() {
  saving.value = true
  try {
    emit('save', { ...form, isEdit: isEdit.value })
  } finally {
    saving.value = false
  }
}
</script>
