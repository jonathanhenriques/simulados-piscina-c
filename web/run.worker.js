import { matches } from "./compile-c.js";
import { runC } from "./run-c.js";

self.onmessage = async ({ data: { wasm, exercise, limit } }) => {
  try {
    const module = await WebAssembly.compile(wasm);
    const encoder = new TextEncoder();
    for (const [index, test] of exercise.cases.entries()) {
      self.postMessage({ kind: "started", index });
      const result = runC(module, [exercise.name, ...test.args], test.stdin, limit);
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
