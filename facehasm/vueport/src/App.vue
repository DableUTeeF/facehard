<script setup>
import init, {get_armor, get_drag_tables, get_projectile_props, get_projectiles} from './pkg/facehasm.js';
import MainView from './components/MainView.vue';
import SmartView from './components/SmartView.vue';
import {onMounted, ref} from "vue";
import BaseSelect from "./components/base/BaseSelect.vue";
import LineChart from "./components/base/LineChart.vue";
window.litIssuedWarnings = new Set(['dev-mode']);

const wasmReady = ref(false);
const projectiles = ref([]);
const projectileProps = ref([]);
const armors = ref([]);
const dragTypes = ref([]);

onMounted(async () => {
  await init();
  projectiles.value = await get_projectiles();
  projectileProps.value = await get_projectile_props();
  const m  = await get_armor();
  armors.value = [...m.keys()].map(x => ({key: x, label: m.get(x)}));
  dragTypes.value = await get_drag_tables();
  wasmReady.value = true;
});

const activeMode = ref('oneone');

const modes = [
  { id: 'oneone', label: 'One on One' },
  { id: 'manyone', label: 'Many on One' },
  { id: 'onemany', label: 'One on Many' },
];

function switchModeTab(tab) {
  activeMode.value = tab;
}


</script>

<template>
  <main class="mx-16 px-6 md:px-12 py-8 space-y-8">
    <header class="space-y-1">
      <h1 class="text-4xl font-semibold tracking-tight">Faceharder (Vue Port)</h1>
      <p class="text-slate-400 text-sm">
        A Rust + Web Assembly implementation of FaceHard80
      </p>
    </header>
    <div class="flex flex-col gap-2">
      <!-- Mode Tabs -->
      <div class="flex border-b border-slate-800">
        <button
            v-for="tab in modes"
            :key="tab.id"
            class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
            :class="activeMode === tab.id
                ? 'border-blue-500 text-blue-400'
                : 'border-transparent text-slate-400 hover:text-slate-200'"
            @click="switchModeTab(tab.id)"
        >
          {{ tab.label }}
        </button>
      </div>
      <MainView
          v-if="activeMode === 'oneone' && wasmReady"
          :wasmReady="wasmReady"
          :projectiles="projectiles"
          :projectileProps="projectileProps"
          :armors="armors"
          :dragTypes="dragTypes"

      />
      <SmartView
          v-if="activeMode === 'manyone' && wasmReady"
          :wasmReady="wasmReady"
          :projectiles="projectiles"
          :projectileProps="projectileProps"
          :armors="armors"
          :dragTypes="dragTypes"

      />
    </div>
  </main>
</template>

<style>
/* Orchestrator level styles */
</style>
