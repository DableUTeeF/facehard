<script setup>

import BaseSelect from "./base/BaseSelect.vue";
import BaseInput from "./base/BaseInput.vue";


const props = defineProps({
  armors: Array,
});
const params = defineModel('params')
const selectedArmor = defineModel('selectedArmor')

</script>

<template>

  <!-- Range Table Panel -->
  <section class="p-6 space-y-5 grid grid-cols-1 md:grid-cols-2 min-[2000px]:grid-cols-1 gap-6">
    <div class="bg-slate-900 space-y-5">
      <div>
        <h2 class="text-lg font-semibold">Range Table</h2>
        <p class="text-slate-400 text-sm">Configure range table parameters</p>
      </div>
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
        <BaseInput
            label="Initial velocity"
            v-model.number="params.vi"
            type="number"
            unit="ft/s"
        />
        <BaseInput
            label="Air Density"
            v-model.number="params.air_density"
            type="number"
            unit="kg/m³"
        />
        <BaseInput
            label="Approach Angle"
            v-model.number="params.ob_apr"
            type="number"
            unit="deg"
        />
        <BaseInput
            label="Armor Obliquity"
            v-model.number="params.ob_k"
            type="number"
            unit="deg"
        />
        <BaseInput
            label="PENTP"
            v-model.number="params.pentp"
            type="number"
        />
      </div>
    </div>

    <div class="bg-slate-900 space-y-5">
      <div>
        <h2 class="text-lg font-semibold">Armor</h2>
        <p class="text-slate-400 text-sm">Target armor properties</p>
      </div>
      <BaseSelect
          label="Armor type"
          v-model="selectedArmor"
          :options="armors"
      />
      <BaseInput
          label="Thickness"
          v-model.number="params.ta"
          type="number"
          unit="in"
      />
    </div>

  </section>

</template>

<style scoped>

</style>
