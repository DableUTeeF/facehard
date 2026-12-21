<script>
const BaseInput = {};
export default BaseInput;
</script>

<script setup>
defineProps({
  label: String,
  modelValue: [String, Number],
  type: {
    type: String,
    default: 'text'
  },
  unit: String
});

defineEmits(['update:modelValue']);
</script>

<template>
  <div class="space-y-2">
    <label class="block text-sm font-medium text-slate-200">{{ label }}</label>
    <div class="relative">
      <input
        :type="type"
        :value="modelValue"
        @input="$emit('update:modelValue', $event.target.value)"
        class="w-full h-11 px-3 bg-slate-800 border border-slate-700 rounded-lg text-white focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
      />
      <span v-if="unit" class="absolute right-3 top-2.5 text-slate-500 text-sm">
        {{ unit }}
      </span>
    </div>
  </div>
</template>
