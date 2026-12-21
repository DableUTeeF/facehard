<script>
const BaseRadioGroup = {};
export default BaseRadioGroup;
</script>

<script setup>
defineProps({
  label: String,
  modelValue: [String, Number],
  options: {
    type: Array,
    required: true
  }
})

defineEmits(['update:modelValue'])
</script>

<template>
  <div class="space-y-2">
    <label v-if="label" class="block text-sm font-medium">{{ label }}</label>
    <div class="flex w-full h-[46px] bg-slate-800 border border-slate-700 rounded-lg overflow-hidden">
      <label
        v-for="opt in options"
        :key="opt.value"
        class="flex-1 flex items-center justify-center gap-2 text-sm text-slate-100 cursor-pointer hover:bg-slate-700 border-l first:border-l-0 border-slate-700 transition-colors"
        :class="{ 'bg-slate-700': modelValue === opt.value }"
      >
        <input
          type="radio"
          :name="label"
          :value="opt.value"
          :checked="modelValue === opt.value"
          @change="$emit('update:modelValue', opt.value)"
          class="text-blue-500 bg-slate-800 border-slate-600 focus:ring-blue-500"
        />
        {{ opt.label }}
      </label>
    </div>
  </div>
</template>
