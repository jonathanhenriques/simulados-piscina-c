let compiler;

export function validFilename(name) {
  return /^[a-z0-9_-][a-z0-9_.-]{0,70}\.[ch]$/i.test(name);
}

export function submission(exercise, files, limit) {
  const sources = Object.fromEntries(Object.entries(files).filter(([filename]) =>
    validFilename(filename) && (exercise.multiple || exercise.files.includes(filename))));
  const missing = exercise.files.filter((filename) => !Object.hasOwn(sources, filename));
  if (missing.length || !Object.keys(sources).some((name) => name.endsWith(".c"))) {
    return { kind: "missing", missing };
  }
  const encoder = new TextEncoder();
  const large = Object.entries(sources).find(([, code]) => encoder.encode(code).length > limit);
  return large ? { kind: "large", file: large[0] } : { sources };
}

function compile(exercise, sources, progress, signal) {
  return new Promise((resolve) => {
    try {
      compiler ??= new Worker(new URL("./compile.worker.js", import.meta.url), { type: "module" });
    } catch (error) {
      resolve({ kind: "internal", raw: error.message });
      return;
    }
    let timer;
    const done = (result, reset = false) => {
      clearTimeout(timer);
      signal?.removeEventListener("abort", abort);
      compiler.onmessage = null;
      compiler.onerror = null;
      if (reset) {
        compiler.terminate();
        compiler = null;
      }
      resolve(result);
    };
    const abort = () => done({ kind: "cancelled" }, true);
    if (signal?.aborted) return abort();
    signal?.addEventListener("abort", abort, { once: true });
    const watch = (seconds) => {
      clearTimeout(timer);
      timer = setTimeout(() => done({ kind: "compileTimeout" }, true), seconds * 1000);
    };
    watch(150);
    compiler.onmessage = ({ data }) => {
      if (data.kind === "ready") {
        progress("compiling");
        watch(45);
      } else {
        done(data, data.kind === "internal");
      }
    };
    compiler.onerror = (error) => done({ kind: "internal", raw: error.message }, true);
    compiler.postMessage({ exercise, sources });
  });
}

function execute(wasm, exercise, limits, signal) {
  return new Promise((resolve) => {
    const runner = new Worker(new URL("./run.worker.js", import.meta.url), { type: "module" });
    let timer;
    const done = (result) => {
      clearTimeout(timer);
      signal?.removeEventListener("abort", abort);
      runner.terminate();
      resolve(result);
    };
    const abort = () => done({ kind: "cancelled" });
    if (signal?.aborted) return abort();
    signal?.addEventListener("abort", abort, { once: true });
    timer = setTimeout(() => done({ kind: "internal" }), 12000);
    runner.onmessage = ({ data }) => {
      if (data.kind === "started") {
        clearTimeout(timer);
        timer = setTimeout(() => done({ kind: "timeout", index: data.index }), limits.seconds * 1000);
      } else {
        done(data);
      }
    };
    runner.onerror = (error) => done({ kind: "internal", raw: error.message });
    runner.postMessage({ wasm, exercise, limit: limits.bytes }, [wasm.buffer]);
  });
}

export async function grade(exercise, files, limits, progress = () => {}, signal) {
  const ready = submission(exercise, files, limits.bytes);
  if (!ready.sources) return ready;
  const compiled = await compile(exercise, ready.sources, progress, signal);
  if (compiled.kind !== "built") return compiled;
  progress("running");
  return execute(compiled.wasm, exercise, limits, signal);
}
