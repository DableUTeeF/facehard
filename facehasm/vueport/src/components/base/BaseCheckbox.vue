<script>
const BaseCheckbox = {};
export default BaseCheckbox;
</script>

<script setup>
defineProps({
  label: String,
  modelValue: Boolean
});

defineEmits(['update:modelValue']);
</script>

<template>
  <label class="flex items-center space-x-3 cursor-pointer group">
    <div class="relative flex items-center justify-center w-5 h-5 bg-slate-700 border border-slate-600 rounded transition-all group-hover:border-blue-500">
      <input
        type="checkbox"
        :checked="modelValue"
        @change="$emit('update:modelValue', $event.target.checked)"
        class="absolute opacity-0 w-full h-full cursor-pointer z-10"
      />
      <div v-show="modelValue" class="w-3 h-3 bg-blue-500 rounded-sm"></div>
    </div>
    <span class="text-sm text-slate-200 group-hover:text-white transition-colors">{{ label }}</span>
  </label>
</template>
