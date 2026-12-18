import init, { get_drag_tables, get_projectiles, get_projectile_props, get_armor, run_preset, calc_pen_ranges, calc_ob_pen } from "./pkg/facehasm.js";
let wasmReady = init();
let chartInstance = null;
let projDmgShow = false;

document.getElementById("calculate-rangepen").addEventListener("click", calculate);
let projnode = document.getElementById("projectile");
projnode.addEventListener("change", testChange)
document.getElementById("projdmj").addEventListener("click", toggleProjDmgShow);
let projTab = "ship";
document.getElementById("proj-ship").addEventListener("click", () => switchProjTab('ship'));
document.getElementById("proj-preset").addEventListener("click", () => switchProjTab('preset'));

async function testChange(){
    if (projTab === 'ship'){
        let proj = await get_projectiles().filter(pp => pp.ship === projnode.value)[0];
        document.getElementById("d").value = proj.d;
        document.getElementById("wt").value = proj.wt;
        document.getElementById("ff").value = proj.form_factor;
        document.getElementById("drag_type").value = proj.drag_profile;
        console.log(proj)
    }
}

async function switchProjTab(tab) {
    projTab = tab;
    let proj;
    let val = "38CM PSGR";
    if (tab === 'ship'){
        proj = await get_projectiles();
        val = "Bismarck";
        document.getElementById("wt-ctnr").classList.toggle("hidden", true);
        document.getElementById("d-ctnr").classList.toggle("hidden", true);
        document.getElementById("drag_type-ctnr").classList.toggle("hidden", true);
        document.getElementById("ff-ctnr").classList.toggle("hidden", true);
        document.getElementById("projectile-label").innerText = "Ship Name";
    } else {
        proj = await get_projectile_props();
        document.getElementById("wt-ctnr").classList.toggle("hidden", false);
        document.getElementById("d-ctnr").classList.toggle("hidden", false);
        document.getElementById("drag_type-ctnr").classList.toggle("hidden", false);
        document.getElementById("ff-ctnr").classList.toggle("hidden", false);
        document.getElementById("projectile-label").innerText = "Projectile Type";
    }
    const projselect = document.getElementById("projectile");
    projselect.replaceChildren();
    proj.forEach((prj, i) => {
        const option = document.createElement("option");
        option.value = tab === 'ship' ? prj.ship : prj.description;
        option.textContent = tab === 'ship' ? prj.ship : prj.nation + " - " + prj.description;
        projselect.appendChild(option);
    });
    projselect.value = val;
    const tabs = {
        preset: {
            button: document.getElementById("proj-preset"),
        },
        ship: {
            button: document.getElementById("proj-ship"),
        }
    };
    for (const [name, elements] of Object.entries(tabs)) {
        const active = name === tab;
        elements.button.classList.toggle("border-blue-500", active);
        elements.button.classList.toggle("text-blue-400", active);
        elements.button.classList.toggle("border-transparent", !active);
        elements.button.classList.toggle("text-slate-400", !active);
    }
}


function toggleProjDmgShow(){
    document.getElementById("dmg_1").classList.toggle("hidden", projDmgShow);
    document.getElementById("dmg_2").classList.toggle("hidden", projDmgShow);
    document.getElementById("dmg_3").classList.toggle("hidden", projDmgShow);
    projDmgShow = !projDmgShow;
}

function interpolate(points, y) {
    let lo = 0, hi = points.length - 1;

    while (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        if (points[mid][1] < y) lo = mid;
        else hi = mid;
    }

    const [x1, y1] = points[lo];
    const [x2, y2] = points[hi];

    return x1 + (y - y1) * (x2 - x1) / (y2 - y1);
}

async function calculate() {
    const show_ob = document.getElementById("res-tab-range-pen-ob").classList.contains("border-blue-500");
    const show_ob_fixed_r = document.getElementById("res-tab-ob-pen").classList.contains("border-blue-500");
    const ta = Number(document.getElementById("ta").value);
    const wt = Number(document.getElementById("wt").value);
    const d = Number(document.getElementById("d").value);
    const vi = Number(document.getElementById("vi").value);
    const ff = Number(document.getElementById("ff").value);
    const ob_k = Number(document.getElementById("ob_k").value);
    const air_density = Number(document.getElementById("air_density").value);
    const drag_type = document.getElementById("drag_type").value;
    const armrselect = document.getElementById("armor");
    const projselect = document.getElementById("projectile");
    const caphdflg = document.getElementsByName("caphdflg");
    const chwt = Number(document.getElementById("chwt").value);
    const wwt = Number(document.getElementById("wwt").value);
    let caphdflgval = caphdflg.values().toArray().map(a => ({checked: a.checked, value: Number(a.value)})).reduce((a, b, c) => {
        return b.checked ? b.value : a
    }, -1);
    let params = {
        ta: ta,
        d: d,
        wt: wt,
        vi: vi,
        ff: ff,
        ob_k: ob_k,
        air_density: air_density ?? 1.2225,
        drag_type: drag_type,
        caprmv: caphdflg ? caphdflgval: 0,
        wchwt: chwt + wwt,
        wwt: wwt,
    };
    let chosen_projectile = projselect.value;
    if (projTab === 'ship'){
        let proj = await get_projectiles().filter(pp => pp.ship === projnode.value)[0];
        chosen_projectile = proj.props.description
        params.d = proj.d;
        params.wt = proj.wt;
    }
    let range_pen_vals = [];
    if (show_ob_fixed_r){
        range_pen_vals = await calc_ob_pen(armrselect.value, chosen_projectile, params)
    } else {
        range_pen_vals = await calc_pen_ranges(armrselect.value, chosen_projectile, params)
    }
    console.log(range_pen_vals)
    if (chartInstance) {
        chartInstance.destroy();
    }
    const points = range_pen_vals.map(rp => ([rp.range, rp.penetration]));
    const indices = points
        .map((p, i) => i)
        .sort((a, b) => Math.abs(points[a][1] - ta) - Math.abs(points[b][1] - ta));
    const pen_range = interpolate([points[indices[0]], points[indices[1]]], ta)

    let datasets = [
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
    if (show_ob_fixed_r){
        datasets = [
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
        console.log(datasets)
    }
    /*
Primary data line	#38bdf8	sky-400
Secondary data line	#a78bfa	violet-400
Third data line	#4ade80	green-400
Fourth data line	#fb923c	orange-400
Highlight / warning	#facc15	yellow-400
     */
    if (show_ob){
        datasets = datasets.concat({
            label: "Striking Angle",
            data: range_pen_vals.map(rp => ({
                x: rp.range,
                y: rp.ob,
            })),
            borderColor: "#4ade80",
            yAxisID: 'vs',
        },)

    } else if (!show_ob_fixed_r) {
        datasets = datasets.concat({
            label: "Striking Velocity",
            data: range_pen_vals.map(rp => ({
                x: rp.range,
                y: rp.vs,
            })),
            borderColor: "#a78bfa",
            yAxisID: 'vs',
        },)
    }

    const horizontalLine = {
        id: 'horizontalLine',
        afterDraw(chart) {
            if (show_ob_fixed_r){
                return
            }
            const { ctx, chartArea, scales } = chart;
            const y = scales.pen.getPixelForValue(ta);
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(chartArea.left, y);
            ctx.lineTo(chartArea.right, y);
            ctx.strokeStyle = '#7f90a9';
            ctx.lineWidth = 1;
            ctx.stroke();
            ctx.restore();
            const x = scales.x.getPixelForValue(pen_range);
            ctx.save();
            ctx.beginPath();
            ctx.moveTo(x, chartArea.top);
            ctx.lineTo(x, chartArea.bottom);
            ctx.strokeStyle = '#7f90a9';
            ctx.lineWidth = 1;
            ctx.stroke();
            ctx.restore();
        }
    };

    chartInstance = new Chart(document.getElementById("chart"), {
        type: "line",
        data: { datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            animation: false,
            scales: {
                x: {
                    type: "linear",
                    ticks: { precision: 0, stepSize:  500 },
                    title: { display: true, text: "Range (yards)" },
                    grid: { color: "#334155" }
                },
                pen: {
                    ticks: { precision: 0},
                    title: { display: true, text: "Penetration (inches)" },
                    grid: { color: "#334155" }
                },
                vs: {
                    type: 'linear',
                    ticks: { precision: 0, stepSize: show_ob ? 5 : 100 },
                    title: { display: true, text: show_ob ? "Impact Angle" : "Striking Velocity (ft/s)" },
                    position: 'right',
                    grid: {
                        drawOnChartArea: false,
                    },
                },
            }
        },
        plugins: [horizontalLine]

    });
}
async function g(){
    await wasmReady
    let proj = await get_projectiles();
    let ar = await get_armor();
    let drag_type = await get_drag_tables();
    let armr = ar.keys().map(f => ({key: f, val: ar.get(f)})).toArray()
    console.log(proj)

    const armrselect = document.getElementById("armor");
    armr.forEach(fruit => {
        const option = document.createElement("option");
        option.value = fruit.key;
        option.textContent = fruit.val;
        armrselect.appendChild(option);
    });
    armrselect.value = "BRWWIKC";

    const projselect = document.getElementById("projectile");
    proj.forEach((prj, i) => {
        const option = document.createElement("option");
        option.value = prj.ship;
        option.textContent = prj.ship;
        projselect.appendChild(option);
    });
    projselect.value = proj[14].ship;

    const projtypeselect = document.getElementById("drag_type");
    drag_type.forEach(prj => {
        const option = document.createElement("option");
        option.value = prj.name;
        option.textContent = prj.name;
        projtypeselect.appendChild(option);
    });
    projtypeselect.value = 'KD8';
    let facehasm = await run_preset(armrselect.value, projselect.value);
    console.log(armrselect.value, projselect.value, facehasm);

    // let dragTable = get_drag_tables();
    // console.log(dragTable)
}
await g()
