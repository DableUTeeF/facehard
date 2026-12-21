<script>
const BaseSelect = {};
export default BaseSelect;
</script>

<script setup>
defineProps({
  label: String,
  modelValue: [String, Number],
  options: {
    type: Array,
    default: () => []
  },
  key: {
    type: String,
    default: "key"
  },
});

defineEmits(['update:modelValue']);
</script>

<template>
  <div class="space-y-2">
    <label class="block text-sm font-medium text-slate-200">{{ label }}</label>
    <select
      :value="modelValue"
      @change="$emit('update:modelValue', $event.target.value)"
      class="w-full h-11 px-3 bg-slate-800 border border-slate-700 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all appearance-none"
    >
      <option v-for="opt in options" :key="opt['key']">
        {{ typeof opt === 'object' ? opt.label : opt }}
      </option>
    </select>
  </div>
</template>
