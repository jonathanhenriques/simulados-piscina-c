let compiler;

function workerUrl(path) {
  const url = new URL(path, import.meta.url);
  url.search = new URL(import.meta.url).search;
  return url;
}

export function validFilename(name) {
  return /^[a-z0-9_-][a-z0-9_.-]{0,70}\.[ch]$/i.test(name);
}

export function submission(exercise, files, limit) {
  const sources = Object.fromEntries(Object.entries(files).filter(([filename]) =>
    validFilename(filename) && (exercise.multiple || exercise.files.includes(filename))));
  const missing = exercise.files.filter((filename) => !Object.hasOwn(sources, filename));
  const hasSource = Object.keys(sources).some((name) => name.endsWith(".c"));
  const headerExercise = exercise.driver && exercise.files.length > 0 && exercise.files.every((name) => name.endsWith(".h"));
  if (missing.length || (!hasSource && !headerExercise)) {
    return { kind: "missing", missing };
  }
  const encoder = new TextEncoder();
  const large = Object.entries(sources).find(([, code]) => encoder.encode(code).length > limit);
  return large ? { kind: "large", file: large[0] } : { sources };
}

function compile(request, progress, signal) {
  return new Promise((resolve) => {
    try {
      compiler ??= new Worker(workerUrl("./compile.worker.js"), { type: "module" });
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
    const watch = (seconds, kind) => {
      clearTimeout(timer);
      timer = setTimeout(() => done({ kind }, true), seconds * 1000);
    };
    progress("gradeWaiting");
    watch(600, "prepareTimeout");
    let preparing = true;
    compiler.onmessage = ({ data }) => {
      if (data.kind === "ready") {
        preparing = false;
        progress("compiling");
        watch(45, "compileTimeout");
      } else if (data.kind === "download") {
        progress(data.retry ? "compilerDownloadRetry" : "compilerDownload", data);
      } else if (data.kind === "mirror") {
        progress("compilerMirror", data);
      } else if (data.kind === "initialize") {
        progress("compilerInitialize");
      } else {
        done(data, data.kind === "internal" || data.kind === "prepareError");
      }
    };
    compiler.onerror = (error) => done(preparing
      ? { kind: "prepareError", code: "network", file: "compile.worker.js", raw: error.message }
      : { kind: "internal", raw: error.message }, true);
    compiler.postMessage(request);
  });
}

export function prepareCompiler(progress, signal) {
  return compile({ prepareOnly: true }, progress, signal);
}

function execute(wasm, exercise, limits, signal) {
  return new Promise((resolve) => {
    const runner = new Worker(workerUrl("./run.worker.js"), { type: "module" });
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
  const compiled = await compile({ exercise, sources: ready.sources }, progress, signal);
  if (compiled.kind !== "built") return compiled;
  progress("running");
  return { ...await execute(compiled.wasm, exercise, limits, signal), commands: compiled.commands };
}

export async function checkCompilation(exercise, files, file, limits, progress = () => {}, signal) {
  const ready = submission(exercise, files, limits.bytes);
  if (!ready.sources) return ready;
  if (!Object.hasOwn(ready.sources, file)) return { kind: "missing", missing: [file] };
  return compile({ exercise, sources: ready.sources, onlyFile: file }, progress, signal);
}
