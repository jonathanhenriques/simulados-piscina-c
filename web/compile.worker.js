import { compileC } from "./compile-c.js";
import { compilerFetch } from "./compiler-assets.js";

const get = globalThis.fetch.bind(globalThis);
let compiler;
async function loadCompiler() {
  if (!compiler) {
    compiler = prepare();
  }
  return compiler;
}

async function prepare() {
  if (!globalThis.WebAssembly || !globalThis.DecompressionStream || !globalThis.crypto?.subtle) {
    throw Object.assign(new Error("Unsupported compiler environment"), { code: "unsupported" });
  }
  globalThis.fetch = compilerFetch(get, self.location.href, __COMPILER_FILES__, (event) => self.postMessage(event));
  const bundle = new URL("./toolchain/bundle.js", self.location.href);
  bundle.searchParams.set("v", __COMPILER_BUNDLE_VERSION__);
  let toolchain;
  try {
    toolchain = await import(bundle.href);
  } catch {
    self.postMessage({ kind: "bundleRetry" });
    bundle.searchParams.set("retry", Date.now());
    try {
      toolchain = await import(bundle.href);
    } catch (error) {
      throw Object.assign(error, { code: "network", file: "bundle.js" });
    }
  }
  await toolchain.runLLVM(null, {}, { fetchProgress() {} });
  return toolchain;
}

self.onmessage = async ({ data: { exercise, sources, onlyFile, prepareOnly } }) => {
  let toolchain;
  try {
    toolchain = await loadCompiler();
  } catch (error) {
    self.postMessage({ kind: "prepareError", code: error.code, file: error.file, status: error.status, raw: error.message });
    return;
  }
  if (prepareOnly) {
    self.postMessage({ kind: "prepared" });
    return;
  }
  try {
    self.postMessage({ kind: "ready" });
    const commands = [];
    const result = await compileC(toolchain, exercise, sources, onlyFile, (args) => commands.push(args));
    result.commands = commands;
    if (result.wasm) self.postMessage(result, [result.wasm.buffer]);
    else self.postMessage(result);
  } catch (error) {
    self.postMessage({ kind: "internal", raw: error.message });
  }
};
