import init, { get_drag_tables, get_projectiles, get_armor, run_preset, calc_pen_ranges } from "./pkg/facehasm.js";
let wasmReady = init();
document.getElementById("calculate-rangepen").addEventListener("click", calculate);
let chartInstance = null;


async function calculate() {

    const ta = Number(document.getElementById("ta").value);
    const wt = Number(document.getElementById("wt").value);
    const d = Number(document.getElementById("d").value);
    const vi = Number(document.getElementById("vi").value);
    const ff = Number(document.getElementById("ff").value);
    const air_density = Number(document.getElementById("air_density").value);
    const drag_type = document.getElementById("drag_type").value;
    const armrselect = document.getElementById("armor");
    const projselect = document.getElementById("projectile");
    let params = {
        ta: ta | 12,
        d: d | 15,
        wt: wt | 1910,
        vi: vi | 2500,
        ff: ff | 1,
        air_density: air_density ?? 1.2225,
        drag_type: drag_type,
    };
    console.log(armrselect.value, projselect.value, params)
    let range_pen = await calc_pen_ranges(armrselect.value, projselect.value, params)
    console.log(range_pen)
    if (chartInstance) {
        chartInstance.destroy();
    }

    const datasets = [
        {
            label: "Line 1",
            data: range_pen.map(rp => ({
                x: rp.range,
                y: rp.penetration
            })),
            borderColor: "red"
        }
    ];

    chartInstance = new Chart(document.getElementById("chart"), {
        type: "line",
        data: { datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: {
                    type: "linear",
                    ticks: { precision: 0, stepSize: 1000 },
                    title: { display: true, text: "Range (yards)" },
                    grid: { color: "#334155" }
                },
                y: {
                    title: { display: true, text: "Penetration (inches)" },
                    grid: { color: "#334155" }
                }
            }
        }
    });
}
async function g(){
    await wasmReady
    let proj = await get_projectiles();
    let armr = await get_armor();
    let drag_type = await get_drag_tables();
    console.log(drag_type)

    const armrselect = document.getElementById("armor");
    armr.forEach(fruit => {
        const option = document.createElement("option");
        option.value = fruit.toLowerCase();
        option.textContent = fruit;
        armrselect.appendChild(option);
    });
    armrselect.value = armr.get("KCAA1911").toLowerCase();

    const projselect = document.getElementById("projectile");
    proj.forEach(prj => {
        const option = document.createElement("option");
        option.value = prj.description;
        option.textContent = prj.nation + " - " + prj.description;
        projselect.appendChild(option);
    });
    projselect.value = proj[16].description;

    const projtypeselect = document.getElementById("drag_type");
    drag_type.forEach(prj => {
        const option = document.createElement("option");
        option.value = prj.name;
        option.textContent = prj.name;
        projtypeselect.appendChild(option);
    });
    projtypeselect.value = drag_type[0].name;
    let facehasm = await run_preset(armrselect.value, projselect.value);
    console.log(armrselect.value, projselect.value, facehasm);

    // let dragTable = get_drag_tables();
    // console.log(dragTable)
}
await g()
