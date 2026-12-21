<script setup>
import init, {
  get_drag_tables,
  get_projectiles,
  get_projectile_props,
  get_armor,
  calc_pen_ranges,
  calc_ob_pen, run_preset
} from '../pkg/facehasm.js';
import {interpolate} from './utils.js';
import {Armor, ArmorProps} from '../pkg/facehasm.d.ts'
import {ref, reactive, onMounted, nextTick} from 'vue';

import BaseInput from './base/BaseInput.vue';
import BaseSelect from './base/BaseSelect.vue';
import BaseCheckbox from './base/BaseCheckbox.vue';
import BaseRadioGroup from './base/BaseRadioGroup.vue';
import LineChart from './base/LineChart.vue';
import '@alenaksu/json-viewer';
window.litIssuedWarnings = new Set(['dev-mode']);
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
  wchwt: 188,
  wwt: 24,
  vs: 2690,
  ob: 0,
  pentp: 6,
});

const wasmReady = ref(false);
const activeMode = ref('oneone');
const projTab = ref('ship');
const calcTab = ref('range');
const activeResultTab = ref('range-pen-vs');
const show_ob = ref(false);
const show_ob_fixed_r = ref(false);
const projDmgShow = ref(false);
const pen_range = ref(0);

const lineChart = ref(null);
const facehasm = ref({});

const projectiles = ref([]);
const projectileProps = ref([]);
const armors = ref([]);
const dragTypes = ref([]);
const datasets = ref([]);

const selectedProjectilePropKey = ref('38CM PSGR');
const selectedProjectileKey = ref('Bismarck');
const selectedArmor = ref('BRWWIKC');

onMounted(async () => {
  await init();
  wasmReady.value = true;

  projectiles.value = await get_projectiles();
  projectileProps.value = await get_projectile_props();

  const m  = await get_armor();
  armors.value = [...m.keys()].map(x => ({key: x, label: m.get(x)}));
  dragTypes.value = await get_drag_tables();
  await calculate_preset('range-pen-vs')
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
  { id: 'range-pen-vs', label: 'Penetration and Striking Velocity' },
  { id: 'range-pen-ob', label: 'Penetration and Striking Angle' },
  { id: 'range-vs-ob', label: 'Striking Angle and Velocity' },
  { id: 'ob-pen', label: 'Penetration with Fixed Thickness Angles' }
];

async function calculate(tab){
  let chosen_projectile = selectedProjectilePropKey.value;
  if (projTab.value === 'ship'){
    let proj = await projectiles.value.filter(pp => pp.ship === selectedProjectileKey.value)[0];
    chosen_projectile = proj.props.description
    params.d = proj.d;
    params.wt = proj.wt;
  }
  let range_pen_vals;
  show_ob.value = tab === "range-pen-ob";
  show_ob_fixed_r.value = tab === "ob-pen";
  await nextTick();
  if (show_ob_fixed_r.value){
    range_pen_vals = await calc_ob_pen(selectedArmor.value, chosen_projectile, params).filter(rp => rp.penetration >= 1)
  } else {
    range_pen_vals = await calc_pen_ranges(selectedArmor.value, chosen_projectile, params).filter(rp => rp.penetration >= 1)
  }
  return range_pen_vals
}

async function calculate_original(tab){
  let chosen_projectile = selectedProjectilePropKey.value;
  if (projTab === 'ship'){
    let proj = await projectiles.value.filter(pp => pp.ship === selectedProjectileKey.value)[0];
    chosen_projectile = proj.props.description
    params.d = proj.d;
    params.wt = proj.wt;
  }
  await nextTick();
  facehasm.value = await run_preset(selectedArmor.value, chosen_projectile, params);
}

async function calculate_preset(tab){
  const range_pen_vals = await calculate(tab);

  const points = range_pen_vals.map(rp => ([rp.range, rp.penetration]));
  const indices = points
      .map((p, i) => i)
      .sort((a, b) => Math.abs(points[a][1] - params.ta) - Math.abs(points[b][1] - params.ta));
  pen_range.value = interpolate([points[indices[0]], points[indices[1]]], params.ta)
  datasets.value = [
    {
      label: "Penetration",
      data: range_pen_vals.map(rp => ({
        x: rp.range,
        y: rp.penetration
      })),
      borderColor: "#38bdf8",
      yAxisID: 'pen',
    },
  ];
  if (show_ob_fixed_r.value){
    datasets.value = [
      {
        label: "Initial Angle",
        data: range_pen_vals.map(rp => ({
          x: rp.range,
          y: rp.penetration,
        })),
        borderColor: "#fb923c",
        yAxisID: 'pen',
      },
      {
        label: "Impact Angle (includes angle of fall)",
        data: range_pen_vals.map(rp => ({
          x: rp.range,
          y: rp.ob,
        })),
        borderColor: "#a78bfa",
        yAxisID: 'pen',
      },
    ];

  }
  if (show_ob.value){
    datasets.value = datasets.value.concat({
      label: "Striking Angle",
      data: range_pen_vals.map(rp => ({
        x: rp.range,
        y: rp.ob,
      })),
      borderColor: "#4ade80",
      yAxisID: 'vs',
    },)
  } else if (!show_ob_fixed_r.value) {
    datasets.value = datasets.value.concat({
      label: "Striking Velocity",
      data: range_pen_vals.map(rp => ({
        x: rp.range,
        y: rp.vs,
      })),
      borderColor: "#a78bfa",
      yAxisID: 'vs',
    },)
  }
  if ('range-vs-ob' === tab){
    datasets.value = [
      {
        label: "Striking Velocity",
        data: range_pen_vals.map(rp => ({
          x: rp.range,
          y: rp.vs,
        })),
        borderColor: "#a78bfa",
        yAxisID: 'vs',
      },
      {
        label: "Impact Angle (includes angle of fall)",
        data: range_pen_vals.map(rp => ({
          x: rp.range,
          y: rp.ob,
        })),
        borderColor: "#4ade80",
        yAxisID: 'pen',
      },
    ];
  }
  await nextTick();
  // noinspection JSUnresolvedReference
  await lineChart.value?.redrawChart();
}

function switchModeTab(tab) {
  activeMode.value = tab;
}

function switchProjTab(tab) {
  projTab.value = tab;
}

function switchCalcTab(tab) {
  calcTab.value = tab;
}

async function switchResultTab(tab) {
  activeResultTab.value = tab;
  await calculate_preset(tab);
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
              <button @click="() => calculate_original(activeResultTab)"
                      class="w-full sm:w-auto px-8 py-3 m-4 bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-medium text-sm rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-900">
                Calculate
              </button>
            </div>

            <div class="bg-slate-900 space-y-5">
              <json-viewer :data="facehasm"></json-viewer>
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
          <div class="flex justify-end pt-2 m-4 mt-0" v-if="calcTab === 'range'" >
            <button @click="() => calculate_preset(activeResultTab)"
                    class="w-full sm:w-auto px-8 py-3 bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-medium text-sm rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-900">
              Calculate
            </button>
          </div>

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
                v-model="selectedProjectileKey"
                :label="'Ship Name'"
                :options="projectiles.map(p => ({label: p.ship, key: p.ship}))"
            />

            <BaseSelect
                id="projectileprop"
                v-if="projTab !== 'ship'"
                v-model="selectedProjectilePropKey"
                :label="'Projectile Type'"
                :options="projectileProps.map(p => ({key: p.description, label: p.nation + ' - ' + p.description}))"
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
                  :options="dragTypes.map(dt => ({key: dt.name, label: dt.name}))"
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
            <LineChart
              ref="lineChart"
              :datasets="datasets"
              :pen_range="pen_range"
              :show_ob="show_ob"
              :ta="params.ta"
              :show_ob_fixed_r="show_ob_fixed_r"
            >

            </LineChart>
          </div>
        </div>
      </section>
    </div>
  </main>
</template>
