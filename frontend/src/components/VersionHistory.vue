<template>
  <el-dialog
    :model-value="visible"
    title="版本历史"
    width="700px"
    @update:model-value="$emit('update:visible', $event)"
  >
    <el-timeline v-if="versions.length">
      <el-timeline-item
        v-for="v in versions"
        :key="v.id"
        :timestamp="new Date(v.created_at).toLocaleString()"
        placement="top"
      >
        <el-card>
          <p><strong>版本 {{ v.version_number }}</strong></p>
          <p v-if="v.message" style="color: #909399">{{ v.message }}</p>
          <pre style="max-height: 200px; overflow: auto; background: #f5f7fa; padding: 12px;">{{ v.content }}</pre>
        </el-card>
      </el-timeline-item>
    </el-timeline>
    <el-empty v-else description="暂无版本记录" />
  </el-dialog>
</template>

<script setup>
import { ref, watch } from 'vue'
import api from '../api'

const props = defineProps({
  visible: Boolean,
  documentId: Number,
})
defineEmits(['update:visible'])

const versions = ref([])

watch(() => props.visible, async (val) => {
  if (val && props.documentId) {
    const res = await api.listVersions(props.documentId)
    versions.value = res.data
  }
})
</script>
