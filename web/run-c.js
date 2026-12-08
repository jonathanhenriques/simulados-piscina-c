import { ConsoleStdout, File, OpenFile, PreopenDirectory, WASI } from "@bjorn3/browser_wasi_shim";

export function runC(module, args, input, limit, files) {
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
  const fds = [
    new OpenFile(new File(encoder.encode(input ?? ""))),
    collect(stdout),
    collect(stderr),
  ];
  if (files) {
    const contents = new Map(Object.entries(files).map(([name, data]) => [name, new File(encoder.encode(data))]));
    fds.push(new PreopenDirectory(".", contents));
  }
  const wasi = new WASI(args, [], fds);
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

export function normalizeOutput(bytes, normalization) {
  if (normalization !== "memory-address") return bytes;
  const [base, ...lines] = new TextDecoder().decode(bytes).split("\n");
  if (!/^[a-f0-9]{16}$/.test(base) || lines.at(-1) !== "") return bytes;
  const address = BigInt(`0x${base}`);
  const result = [];
  for (const line of lines.slice(0, -1)) {
    if (!/^[a-f0-9]{16}: /.test(line)) return bytes;
    const offset = BigInt(`0x${line.slice(0, 16)}`) - address;
    if (offset < 0n) return bytes;
    result.push(`${offset.toString(16).padStart(16, "0")}${line.slice(16)}\n`);
  }
  return new TextEncoder().encode(result.join(""));
}
