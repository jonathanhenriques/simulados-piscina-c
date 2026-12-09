const OPTIONS = [
  "-std=c11", "-Wall", "-Wextra", "-Werror", "-fno-builtin",
  "-fno-stack-protector", "-fno-color-diagnostics", "-ferror-limit=3",
];
const COMPILER_SYMBOLS = new Set([
  "__indirect_function_table", "__stack_pointer", "__memory_base", "__table_base",
]);
const decoder = new TextDecoder();

async function invoke(run, args, files) {
  let stdout = "";
  let stderr = "";
  const out = new TextDecoder();
  const err = new TextDecoder();
  const stream = (decoder, add) => (bytes) => add(bytes
    ? decoder.decode(bytes, { stream: true })
    : decoder.decode());
  try {
    const output = await run(args, files, {
      stdout: stream(out, (text) => { stdout += text; }),
      stderr: stream(err, (text) => { stderr += text; }),
      fetchProgress: () => {},
    });
    return { output, stdout, stderr };
  } catch (error) {
    return { error: error.message, stdout, stderr };
  }
}

export async function compileC(toolchain, exercise, sources, onlyFile, onCommand = () => {}) {
  const clang = (args, files) => {
    onCommand(args);
    return invoke(toolchain.runClang, args, files);
  };
  const tree = { entrega: { ...sources } };
  const options = exercise.files.includes("ft_list_remove_if.c")
    ? [...OPTIONS, "-Wno-deprecated-non-prototype"]
    : OPTIONS;
  const names = onlyFile ? [onlyFile] : Object.keys(sources).filter((name) => name.endsWith(".c")).sort();
  if (exercise.prototype) {
    const [name, content] = exercise.attachment || [];
    if (name) tree.entrega[name] = content;
    const headers = exercise.files.filter((file) => file.endsWith(".h"));
    if (name) headers.push(name);
    const include = headers.map((file) => `#include "entrega/${file}"\n`).join("");
    const standard = exercise.prototype.includes("size_t") ? "#include <stddef.h>\n" : "";
    tree["assinatura.h"] = `${standard}${include}${exercise.prototype};\n`;
  }
  const objects = {};
  const defines = new Set();
  const calls = new Set();
  for (const [index, name] of names.entries()) {
    const object = `entrega-${index}.o`;
    if (onlyFile && name.endsWith(".h")) {
      tree["_check_header.c"] = `#include "${name}"\nint _ok = 1;\n`;
      const checked = await clang([
        "clang", ...OPTIONS, "-I", "entrega", "-c", "_check_header.c", "-o", object,
      ], tree);
      if (!checked.output?.[object]) {
        return { kind: "compile", file: name, raw: checked.stderr || checked.error };
      }
      return { kind: "checked", file: name };
    }
    const signature = exercise.prototype ? ["-include", "assinatura.h"] : [];
    const compiled = await clang([
      "clang", ...options, ...signature, "-c", `entrega/${name}`, "-o", object,
    ], tree);
    if (!compiled.output?.[object]) {
      return { kind: "compile", file: name, raw: compiled.stderr || compiled.error };
    }
    if (onlyFile) return { kind: "checked", file: name };
    objects[object] = compiled.output[object];
    const symbols = await invoke(toolchain.runLLVM, ["nm", "-g", "-P", object], objects);
    if (!symbols.output) return { kind: "internal", raw: symbols.stderr || symbols.error };
    for (const line of symbols.stdout.trim().split("\n")) {
      const [symbol, kind] = line.trim().split(/\s+/);
      if (!symbol || !kind) continue;
      if (["U", "w", "v"].includes(kind)) calls.add(symbol);
      else defines.add(symbol);
    }
  }
  const forbidden = [...calls].filter((symbol) => !defines.has(symbol)
    && !exercise.allowed.includes(symbol) && !COMPILER_SYMBOLS.has(symbol)).sort();
  if (forbidden.length) return { kind: "forbidden", forbidden };
  const input = [...Object.keys(objects)];
  if (exercise.driver) {
    tree["teste.c"] = exercise.driver;
    input.push("teste.c");
  }
  const linked = await clang([
    "clang", ...options, "-I", "entrega", ...input, "-Wl,--max-memory=67108864", "-o", "programa.wasm",
  ], { ...tree, ...objects });
  if (!linked.output?.["programa.wasm"]) return { kind: "link", raw: linked.stderr || linked.error };
  return { kind: "built", wasm: linked.output["programa.wasm"] };
}

export function matches(value, expected) {
  return value.length === expected.length && value.every((byte, i) => byte === expected[i]);
}

export function sourceLocation(raw) {
  const match = raw?.match(/(?:^|\n)(?:[^\n]*\/)?([^/\n:]+\.[ch]):(\d+):(\d+):\s*(?:fatal )?(?:error|warning):\s*([^\n]+)/);
  return match ? { file: match[1], line: Number(match[2]), column: Number(match[3]), detail: match[4] } : null;
}
