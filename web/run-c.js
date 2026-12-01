import { ConsoleStdout, File, OpenFile, WASI } from "@bjorn3/browser_wasi_shim";

export function runC(module, args, input, limit) {
  const encoder = new TextEncoder();
  const stdout = [];
  const stderr = [];
  let size = 0;
  let outputLimit = false;
  const collect = (chunks) => new ConsoleStdout((bytes) => {
    size += bytes.length;
    if (size > limit) {
      outputLimit = true;
      throw new Error("Output limit");
    }
    for (const byte of bytes) chunks.push(byte);
  });
  const wasi = new WASI(args, [], [
    new OpenFile(new File(encoder.encode(input ?? ""))),
    collect(stdout),
    collect(stderr),
  ]);
  let exit = 0;
  let error = "";
  try {
    const inst = new WebAssembly.Instance(module, { wasi_snapshot_preview1: wasi.wasiImport });
    exit = wasi.start(inst);
  } catch (failure) {
    error = failure.message;
  }
  return { stdout: Uint8Array.from(stdout), stderr: Uint8Array.from(stderr), exit, error, outputLimit };
}
