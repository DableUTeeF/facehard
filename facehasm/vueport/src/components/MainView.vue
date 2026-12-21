<script setup>
import init, {
  get_drag_tables,
  get_projectiles,
  get_projectile_props,
  get_armor,
  calc_pen_ranges,
  calc_ob_pen
} from '../pkg/facehasm.js';
import { ref, reactive, computed, onMounted, watch, shallowRef } from 'vue';

import BaseInput from './base/BaseInput.vue';
import BaseSelect from './base/BaseSelect.vue';
import BaseCheckbox from './base/BaseCheckbox.vue';
import BaseRadioGroup from './base/BaseRadioGroup.vue';

const params = reactive({
  ta: 12,
  d: 15,
  wt: 1764,
  vi: 2690,
  ff: 0.8781,
  ob_k: 12,
  air_density: 1.2225,
  drag_type: 'KD8',
  caprmv: 0,
  chwt: 188,
  wwt: 24,
  vs: 2690,
  ob: 0
});

const wasmReady = ref(false);
const activeMode = ref('oneone');
const projTab = ref('ship');
const calcTab = ref('range');
const activeResultTab = ref('range-pen-vs');
const projDmgShow = ref(false);

const projectiles = ref([]);
const projectileProps = ref([]);
const armorMap = ref(new Map());
const dragTypes = ref([]);

onMounted(async () => {
  await init();
  wasmReady.value = true;

  projectiles.value = await get_projectiles();
  projectileProps.value = await get_projectile_props();
  armorMap.value = await get_armor();
  dragTypes.value = await get_drag_tables();
  console.log(dragTypes.value, projectileProps.value, armorMap.value)

});

const modes = [
  { id: 'oneone', label: 'One on One' },
  { id: 'onemany', label: 'One on Many' },
  { id: 'manyone', label: 'Many on One' }
];

const projTabs = [
  { id: 'ship', label: 'By Ship' },
  { id: 'preset', label: 'From Projectile Preset' }
];

const calcTabs = [
  { id: 'range', label: 'Range Table' },
  { id: 'original', label: 'Original FaceHard80' }
];

const resultTabs = [
  { id: 'range-pen-vs', label: 'Striking Velocity' },
  { id: 'range-pen-ob', label: 'Striking Angle' },
  { id: 'ob-pen', label: 'Fixed Thickness Angles' }
];

let armorOptions = [];

function switchModeTab(tab) {
  activeMode.value = tab;
}

function switchProjTab(tab) {
  projTab.value = tab;
}

function switchCalcTab(tab) {
  calcTab.value = tab;
}

function switchResultTab(tab) {
  activeResultTab.value = tab;
  if (wasmReady.value) {
    calculate();
  }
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

    <div class="min-[2000px]:grid min-[2000px]:grid-cols-2 gap-6">
      <!-- Left: Configuration -->
      <div class="space-y-6">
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

        <!-- Projectile Section -->
        <section>
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-5">
            <div>
              <h2 class="text-lg font-semibold">Projectile</h2>
              <p class="text-slate-400 text-sm">Projectile specifications</p>
            </div>

            <div class="flex border-b border-slate-800">
              <button
                v-for="tab in projTabs"
                :key="tab.id"
                class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
                :class="projTab === tab.id
                  ? 'border-blue-500 text-blue-400'
                  : 'border-transparent text-slate-400 hover:text-slate-200'"
                @click="switchProjTab(tab.id)"
              >
                {{ tab.label }}
              </button>
            </div>

            <BaseSelect
              id="projectile"
              v-if="projTab === 'ship'"
              v-model="selectedProjectileId"
              :label="projTab === 'ship' ? 'Ship Name' : 'Projectile Type'"
              :options="projectileOptions"
              :key="'description'"
            />

            <BaseSelect
              id="projectile"
              v-if="projTab !== 'ship'"
              v-model="selectedProjectileId"
              :label="projTab === 'ship' ? 'Ship Name' : 'Projectile Type'"
              :options="projectileOptions"
              :key="'ship'"
            />

            <div class="grid grid-cols-4 gap-4">
              <BaseInput
                v-if="projTab === 'preset'"
                label="Diameter"
                v-model.number="params.d"
                type="number"
                unit="in"
              />
              <BaseInput
                v-if="projTab === 'preset'"
                label="Weight Total"
                v-model.number="params.wt"
                type="number"
                unit="lb"
              />
              <BaseSelect
                v-if="projTab === 'preset'"
                label="Drag type"
                v-model="params.drag_type"
                :options="dragTypes.map(dt => dt.name)"
              />
              <BaseInput
                v-if="projTab === 'preset'"
                label="Form Factor"
                v-model.number="params.ff"
                type="number"
              />

              <div class="space-y-2 col-span-2">
                <label class="block text-sm font-medium">Options</label>
                <div class="flex items-center w-full h-11.5 px-3 bg-slate-800 border border-slate-700 rounded-lg">
                  <BaseCheckbox
                    label="Damaged Projectile"
                    v-model="projDmgShow"
                  />
                </div>
              </div>

              <template v-if="projDmgShow">
                <BaseRadioGroup
                  label="AP Cap Status"
                  v-model.number="params.caprmv"
                  :options="capOptions"
                  class="col-span-2"
                />
                <BaseInput
                  label="Windscreen Weight"
                  v-model.number="params.wwt"
                  type="number"
                  unit="lb"
                />
                <BaseInput
                  label="Cap Weight"
                  v-model.number="params.chwt"
                  type="number"
                  unit="lb"
                />
              </template>
            </div>
          </div>
        </section>

        <!-- Impact Conditions & Armor Section -->
        <div class="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden">
          <div class="flex border-b border-slate-800">
            <button
              v-for="tab in calcTabs"
              :key="tab.id"
              class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
              :class="calcTab === tab.id
                ? 'border-blue-500 text-blue-400'
                : 'border-transparent text-slate-400 hover:text-slate-200'"
              @click="switchCalcTab(tab.id)"
            >
              {{ tab.label }}
            </button>
          </div>

          <!-- Original Panel -->
          <section v-if="calcTab === 'original'" class="p-6 space-y-5">
            <div>
              <h2 class="text-lg font-semibold">Impact Conditions</h2>
              <p class="text-slate-400 text-sm">Projectile impact parameters</p>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <BaseInput
                label="Striking velocity"
                v-model.number="params.vs"
                type="number"
                unit="ft/s"
              />
              <BaseInput
                label="Impact angle"
                v-model.number="params.ob"
                type="number"
                unit="deg"
              />
            </div>
            <div class="flex justify-end pt-2">
              <button @click="calculate"
                      class="w-full sm:w-auto px-8 py-3 m-4 bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-medium text-sm rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-900">
                Calculate
              </button>
            </div>
          </section>

          <!-- Range Table Panel -->
          <section v-if="calcTab === 'range'" class="p-6 space-y-5 grid grid-cols-1 md:grid-cols-2 min-[2000px]:grid-cols-1 gap-6">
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
                  label="Impact Angle Adjustment"
                  v-model.number="params.ob_k"
                  type="number"
                  unit="deg"
                />
              </div>
              <div class="flex justify-end pt-2">
                <button @click="calculate"
                        class="w-full sm:w-auto px-8 py-3 bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-medium text-sm rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-900">
                  Calculate
                </button>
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
                :options="armorOptions.map(a => ({ value: a.key, label: a.val }))"
              />
              <BaseInput
                label="Thickness"
                v-model.number="params.ta"
                type="number"
                unit="in"
              />
            </div>
          </section>
        </div>
      </div>

      <!-- Right: Results -->
      <section class="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-5 min-w-0 max-[2000px]:mt-6">
        <div>
          <h2 class="text-lg font-semibold">Results</h2>
          <p class="text-slate-400 text-sm">Calculation output</p>
        </div>

        <div class="flex border-b border-slate-800">
          <button
            v-for="tab in resultTabs"
            :key="tab.id"
            class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
            :class="activeResultTab === tab.id
              ? 'border-blue-500 text-blue-400'
              : 'border-transparent text-slate-400 hover:text-slate-200'"
            @click="switchResultTab(tab.id)"
          >
            {{ tab.label }}
          </button>
        </div>

        <div class="space-y-4">
          <div class="w-full h-96 min-[2000px]:h-[80vh]">
            <canvas ref="chartCanvas"></canvas>
          </div>
        </div>
      </section>
    </div>
  </main>
</template>
