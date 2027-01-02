<script setup>

import LineChart from "./base/LineChart.vue";
import BaseCheckbox from "./base/BaseCheckbox.vue";
import BaseInput from "./base/BaseInput.vue";
import BaseRadioGroup from "./base/BaseRadioGroup.vue";
import BaseSelect from "./base/BaseSelect.vue";
import {nextTick, reactive, ref, toRaw} from "vue";
import {chartColors, interpolate} from "./utils.js";
import {calc_ob_pen, calc_pen_ranges} from "../pkg/facehasm.js";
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
  ob_apr: 37,
  chwt: 188,
  wwt: 24,
  vs: 2690,
  ob: 0,
  pentp: 6,
});

const projModeTab = ref('ship');
const projTab = ref(0);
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
const selectedShipKey = ref('Bismarck');
const selectedArmor = ref('BRWWIKC');

const selectedProjectiles = ref([
  {prop: selectedProjectilePropKey.value, ship: selectedShipKey.value, armor: selectedArmor.value, projModeTab: projModeTab.value, params: structuredClone(toRaw(params))},
]);

const projModeTabs = [
  { id: 'ship', label: 'By Ship' },
  { id: 'preset', label: 'From Projectile Preset' }
];

const projparamkeys = [
  "d",
  "wt",
  "vi",
  "ff",
  "air_density",
  "drag_type",
  "caprmv",
  "wchwt",
  "chwt",
  "wwt",
  "pentp",
];

async function calculate(){
  selectedProjectiles.value[projTab.value] = {
    prop: selectedProjectilePropKey.value,
    ship: selectedShipKey.value,
    armor: selectedArmor.value,
    projModeTab: projModeTab.value,
    params: getProjParams(),
  }
  // await switchprojTab(projTab.value);
  datasets.value = [];
  for (let [jj, projectile] of selectedProjectiles.value.entries()) {
    const paramsClone = structuredClone(toRaw(params));
    let chosen_projectile = projectile.prop;
    let label = chosen_projectile;
    if (projectile.projModeTab === 'ship'){
      let proj = await props.projectiles.filter(pp => pp.ship === projectile.ship)[0];  // why the fuck did I put await here?????
      label = projectile.ship;
      chosen_projectile = proj.props.description;
      paramsClone.d = proj.d;
      paramsClone.wt = proj.wt;
      paramsClone.vi = proj.muzzle_velocity;
      paramsClone.ff = proj.form_factor;
      paramsClone.drag_type = proj.drag_profile;
    } else {
      paramsClone.d = projectile.params.d;
      paramsClone.wt = projectile.params.wt;
      paramsClone.vi = projectile.params.vi;
      paramsClone.ff = projectile.params.ff;
      paramsClone.drag_type = projectile.params.drag_type;
    }
    let range_pen_vals;
    await nextTick();
    range_pen_vals = await calc_pen_ranges(projectile.armor, chosen_projectile, paramsClone);
    console.log(range_pen_vals)
    range_pen_vals = range_pen_vals.filter(rp => rp.penetration >= 1);
    const points = range_pen_vals.map(rp => ([rp.range, rp.penetration]));
    const indices = points
        .map((p, i) => i)
        .sort((a, b) => Math.abs(points[a][1] - params.ta) - Math.abs(points[b][1] - params.ta));
    pen_range.value = interpolate([points[indices[0]], points[indices[1]]], params.ta)

    datasets.value = datasets.value.concat({
      label: label,
      data: range_pen_vals.map(rp => ({
        x: rp.range,
        y: rp.penetration,
        ob: rp.ob,
        vs: rp.vs,
        elevation: rp.elevation,
      })),
      borderColor: chartColors[jj % 10],
      yAxisID: 'pen',
    });
  }
  await nextTick();
  // noinspection JSUnresolvedReference
  await lineChart.value?.setTaAndRedrawChart(1);

}

async function setProjProps(){
  let proj = await props.projectiles.filter(pp => pp.ship === selectedShipKey.value)[0];
  params.d = proj.d;
  params.wt = proj.wt;
  params.vi = proj.muzzle_velocity;
  params.ff = proj.form_factor;
  params.drag_type = proj.drag_profile;
  selectedProjectilePropKey.value = proj.props.description;
}

function getProjParams(){
  const pp = structuredClone(toRaw(params));
  return {
    d: pp.d,
    wt: pp.wt,
    vi: pp.vi,
    ff: pp.ff,
    drag_type: pp.drag_type,
  }
}

async function switchProjModeTab(tab) {
  projModeTab.value = tab;
}

async function switchprojTab(tab) {
  selectedProjectiles.value[projTab.value] = {
    prop: selectedProjectilePropKey.value,
    ship: selectedShipKey.value,
    armor: selectedArmor.value,
    projModeTab: projModeTab.value,
    params: getProjParams(),
  }
  await nextTick();
  selectedProjectilePropKey.value = selectedProjectiles.value[tab].prop
  selectedShipKey.value = selectedProjectiles.value[tab].ship
  selectedArmor.value = selectedProjectiles.value[tab].armor
  projModeTab.value = selectedProjectiles.value[tab].projModeTab;
  projTab.value = tab;
  for (const p in selectedProjectiles.value[tab].params){
    params[p] = selectedProjectiles.value[tab].params[p];
  }
  await nextTick();
}

async function addProj() {
  selectedProjectiles.value[projTab.value] = {
    prop: selectedProjectilePropKey.value,
    ship: selectedShipKey.value,
    armor: selectedArmor.value,
    projModeTab: projModeTab.value,
    params: getProjParams(),
  }
  await nextTick();
  selectedProjectiles.value = selectedProjectiles.value.concat({prop: selectedProjectilePropKey.value, ship: selectedShipKey.value, armor: selectedArmor.value, projModeTab: projModeTab.value, params: getProjParams()})
  await nextTick();
  projTab.value = selectedProjectiles.value.length-1
}

</script>

<template>
  <main class="space-y-8">
    <div class="min-[2000px]:grid min-[2000px]:grid-cols-2 gap-6">
      <!-- Left: Configuration -->
      <div class="space-y-6">
        <!-- Impact Conditions & Armor Section -->
        <div class="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden">
          <!-- Range Table Panel -->
          <RangeTable
              :params="params"
              :armors="armors"
              :selected-armor="selectedArmor"
          ></RangeTable>
          <div class="flex justify-end pt-2 m-4 mt-0" >
            <button @click="() => calculate()"
                    class="w-full sm:w-auto px-8 py-3 bg-blue-600 hover:bg-blue-500 active:bg-blue-700 text-white font-medium text-sm rounded-lg transition-colors focus:outline-none focus:ring-2 focus:ring-blue-400 focus:ring-offset-2 focus:ring-offset-slate-900">
              Calculate
            </button>
          </div>

        </div>

        <!-- Projectile Section -->
        <section>
          <div class="bg-slate-900 border border-slate-800 rounded-xl p-6 space-y-5">
            <div>
              <h2 class="text-lg font-semibold">Projectiles</h2>
            </div>
            <div class="flex border-b border-slate-800">
              <button
                  v-if="selectedProjectiles.length === 0"
                  key="0"
                  class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
                  :class="'border-blue-500 text-blue-400'"
                  @click="switchprojTab('0')"
              >
                1
              </button>
              <button
                  v-for="(_, i) in selectedProjectiles"
                  :key="i"
                  class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
                  :class="projTab === i
                  ? 'border-blue-500 text-blue-400'
                  : 'border-transparent text-slate-400 hover:text-slate-200'"
                  @click="switchprojTab(i)"
              >
                {{ i+1 }}
              </button>
              <button
                  class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
                  :class="'border-transparent text-slate-400 hover:border-blue-500'"
                  @click="addProj()"
              >
                +
              </button>
            </div>

            <div class="flex border-b border-slate-800">
              <button
                  v-for="tab in projModeTabs"
                  :key="tab.id"
                  class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"
                  :class="projModeTab === tab.id
                  ? 'border-blue-500 text-blue-400'
                  : 'border-transparent text-slate-400 hover:text-slate-200'"
                  @click="switchProjModeTab(tab.id)"
              >
                {{ tab.label }}
              </button>
            </div>

            <BaseSelect
                id="projectile"
                v-if="projModeTab === 'ship'"
                v-model="selectedShipKey"
                :label="'Ship Name'"
                :options="projectiles.map(p => ({label: p.ship, key: p.ship}))"
                @update:modelValue="setProjProps"
            />

            <BaseSelect
                id="projectileprop"
                v-if="projModeTab !== 'ship'"
                v-model="selectedProjectilePropKey"
                :label="'Projectile Type'"
                :options="projectileProps.map(p => ({key: p.description, label: p.nation + ' - ' + p.description}))"
            />

            <div class="grid grid-cols-4 gap-4">
              <BaseInput
                  v-if="projModeTab === 'preset'"
                  label="Diameter"
                  v-model.number="params.d"
                  type="number"
                  unit="in"
              />
              <BaseInput
                  v-if="projModeTab === 'preset'"
                  label="Weight Total"
                  v-model.number="params.wt"
                  type="number"
                  unit="lb"
              />
              <BaseInput
                  v-if="projModeTab === 'preset'"
                  label="Initial velocity"
                  v-model.number="params.vi"
                  type="number"
                  unit="ft/s"
              />
              <BaseSelect
                  v-if="projModeTab === 'preset'"
                  label="Drag type"
                  v-model="params.drag_type"
                  :options="dragTypes.map(dt => ({key: dt.name, label: dt.name}))"
              />
              <BaseInput
                  v-if="projModeTab === 'preset'"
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

<!--        <div class="flex border-b border-slate-800">-->
<!--          <button-->
<!--              v-for="tab in resultTabs"-->
<!--              :key="tab.id"-->
<!--              class="px-6 py-4 text-sm font-medium border-b-2 transition-colors focus:outline-none"-->
<!--              :class="activeResultTab === tab.id-->
<!--              ? 'border-blue-500 text-blue-400'-->
<!--              : 'border-transparent text-slate-400 hover:text-slate-200'"-->
<!--              @click="switchResultTab(tab.id)"-->
<!--          >-->
<!--            {{ tab.label }}-->
<!--          </button>-->
<!--        </div>-->

        <div class="space-y-4">
          <div class="w-full h-96 min-[2000px]:h-[80vh]">
            <LineChart
                ref="lineChart"
                :datasets="datasets"
                :pen_range="pen_range"
                :show_ob="show_ob"
                :ta="params.ta"
                :show_ob_fixed_r="false"
                :skip_pen_range=true
            >

            </LineChart>
          </div>
        </div>
      </section>
    </div>
  </main>
</template>

<style scoped>

</style>
