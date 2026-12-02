import { compileC } from "./compile-c.js";

const get = globalThis.fetch.bind(globalThis);
let compiler;
async function loadCompiler() {
  if (!compiler) {
    // Assets are compressed explicitly so they remain small on a static host.
    globalThis.fetch = async (value, options) => {
      const url = new URL(value instanceof Request ? value.url : value, self.location.href);
      if (!/\/(?:llvm\.core\d*\.wasm|llvm-resources\.tar)$/.test(url.pathname)) {
        return get(value, options);
      }
      const kind = url.pathname.endsWith(".wasm") ? "application/wasm" : "application/octet-stream";
      url.pathname += ".gz";
      const response = await get(url, options);
      if (!response.ok) throw new Error(`Compiler asset unavailable (HTTP ${response.status})`);
      const stream = response.body.pipeThrough(new DecompressionStream("gzip"));
      return new Response(stream, { headers: { "content-type": kind } });
    };
    compiler = import("./toolchain/bundle.js").then(async (toolchain) => {
      await toolchain.runLLVM(null, {}, { fetchProgress() {} });
      return toolchain;
    });
  }
  return compiler;
}

self.onmessage = async ({ data: { exercise, sources, onlyFile } }) => {
  let toolchain;
  try {
    toolchain = await loadCompiler();
  } catch (error) {
    self.postMessage({ kind: "prepareError", raw: error.message });
    return;
  }
  try {
    self.postMessage({ kind: "ready" });
    const result = await compileC(toolchain, exercise, sources, onlyFile);
    if (result.wasm) self.postMessage(result, [result.wasm.buffer]);
    else self.postMessage(result);
  } catch (error) {
    self.postMessage({ kind: "internal", raw: error.message });
  }
};
