import { matches } from "./compile-c.js";
import { normalizeOutput, runC } from "./run-c.js";

self.onmessage = async ({ data: { wasm, exercise, limit } }) => {
  try {
    const module = await WebAssembly.compile(wasm);
    const encoder = new TextEncoder();
    for (const [index, test] of exercise.cases.entries()) {
      self.postMessage({ kind: "started", index });
      const result = runC(module, [test.argv0 ?? exercise.argv0 ?? exercise.name, ...test.args], test.stdin, limit, exercise.fixtureFiles ? test.files : undefined);
      result.stdout = normalizeOutput(result.stdout, exercise.normalization);
      if (result.error || result.exit !== 0 || result.stderr.length
          || !matches(result.stdout, encoder.encode(test.out))) {
        self.postMessage({ kind: "run", index, ...result }, [result.stdout.buffer, result.stderr.buffer]);
        return;
      }
    }
    self.postMessage({ kind: "pass" });
  } catch (failure) {
    self.postMessage({ kind: "internal", raw: failure.message });
  }
};
