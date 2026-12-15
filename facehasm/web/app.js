import init, { get_drag_tables } from "./pkg/facehasm.js";
let wasmReady = init();
async function g(){
    await wasmReady
    console.log(get_drag_tables())
}
await g()
