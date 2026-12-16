import init, { get_drag_tables, get_projectiles, get_armor, run_preset } from "./pkg/facehasm.js";
let wasmReady = init();
document.getElementById("calculate").addEventListener("click", calculate);

async function calculate() {

    const diameter = Number(document.getElementById("d").value);
    const weight = Number(document.getElementById("wt").value);
    const armrselect = document.getElementById("armor");
    const projselect = document.getElementById("projectile");
    let facehasm = await run_preset(armrselect.value, projselect.value);
    console.log(armrselect.value, projselect.value, facehasm);


    const labels = [0, 1, 2, 3, 4, 5];
    const datasets = [
        { label: "Line 1", data: [1, 3, 2, 5, 4, 6], borderColor: "red" },
        { label: "Line 2", data: [2, 2, 4, 3, 5, 4], borderColor: "blue" },
        { label: "Line 3", data: [3, 4, 3, 4, 3, 5], borderColor: "green" },
        { label: "Line 4", data: [5, 3, 4, 2, 3, 1], borderColor: "orange" }
    ];
    new Chart(document.getElementById("chart"), {
        type: "line",
        data: { labels, datasets },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                x: { title: { display: true, text: "X" } },
                y: { title: { display: true, text: "Y" } }
            }
        }
    });

}
async function g(){
    await wasmReady
    let proj = await get_projectiles();
    let armr = await get_armor();
    // console.log(armr)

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

    // let dragTable = get_drag_tables();
    // console.log(dragTable)
}
await g()
