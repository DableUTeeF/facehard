<script setup>
import {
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
import RangeTable from "./RangeTable.vue";

const props = defineProps({
  projectiles: Array,
  projectileProps: Array,
  armors: Array,
  dragTypes: Array,
});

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
  chwt: 188,
  ob_apr: 37,
  wwt: 24,
  vs: 2690,
  ob: 0,
  pentp: 6,
});

const projTab = ref('ship');
const calcTab = ref('range');
const activeResultTab = ref('range-pen-vs');
const show_ob = ref(false);
const show_ob_fixed_r = ref(false);
const projDmgShow = ref(false);
const pen_range = ref(0);

const lineChart = ref(null);
const facehasm = ref({});

const datasets = ref([]);

const selectedProjectilePropKey = ref('38CM PSGR');
const selectedProjectileKey = ref('Bismarck');
const selectedArmor = ref('BRWWIKC');

onMounted(async () => {
  await calculate_preset('range-pen-vs')
});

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
    let proj = await props.projectiles.filter(pp => pp.ship === selectedProjectileKey.value)[0];
    // if (!proj){
    //   return;
    // }
    chosen_projectile = proj.props.description
    params.d = proj.d;
    params.wt = proj.wt;
    params.vi = proj.muzzle_velocity;
    params.ff = proj.form_factor;
    params.drag_type = proj.drag_profile;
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
    let proj = await props.projectiles.filter(pp => pp.ship === selectedProjectileKey.value)[0];
    chosen_projectile = proj.props.description
    params.d = proj.d;
    params.wt = proj.wt;
    params.vi = proj.muzzle_velocity;
    params.ff = proj.form_factor;
    params.drag_type = proj.drag_profile;
  }
  await nextTick();
  facehasm.value = await run_preset(selectedArmor.value, chosen_projectile, params);
}

async function calculate_preset(tab){
  const range_pen_vals = await calculate(tab);
  console.log(range_pen_vals);
  const points = range_pen_vals.map(rp => ([rp.range, rp.penetration]));
  const indices = points
      .map((p, i) => i)
      .sort((a, b) => Math.abs(points[a][1] - params.ta) - Math.abs(points[b][1] - params.ta));
  let lo = points[indices[0]];
  let hi = points[indices[0]+1];
  if (lo > params.ta){
    hi = points[indices[0]];
    lo = points[indices[0]-1];
  }
  pen_range.value = interpolate([lo, hi], params.ta)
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
  <main class="space-y-8">
    <div class="min-[2000px]:grid min-[2000px]:grid-cols-2 gap-6">
      <!-- Left: Configuration -->
      <div class="space-y-6">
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
          <RangeTable
            v-if="calcTab === 'range'"
            :params="params"
            :armors="armors"
            :selected-armor="selectedArmor"
          ></RangeTable>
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
              <BaseInput
                  v-if="projTab === 'preset'"
                  label="Initial velocity"
                  v-model.number="params.vi"
                  type="number"
                  unit="ft/s"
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
