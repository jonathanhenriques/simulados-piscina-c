import { build } from "esbuild";
import { createHash } from "node:crypto";
import { spawn } from "node:child_process";
import { mkdir, readFile, readdir, rm, stat, writeFile, copyFile } from "node:fs/promises";
import { gzip } from "node:zlib";
import { promisify } from "node:util";
import { join } from "node:path";

const dist = "dist";
const toolchain = "node_modules/@yowasp/clang/gen";
const pack = promisify(gzip);
await mkdir(join(dist, "toolchain"), { recursive: true });
await mkdir(join(dist, "licenses"), { recursive: true });
const exporter = spawn("python3", ["-B", "-m", "piscina.exportar_web"], { stdio: ["ignore", "pipe", "inherit"] });
const exported = new Promise((resolve, reject) => {
  exporter.on("error", reject);
  exporter.on("close", (code) => {
    if (code === 0) resolve();
    else reject(new Error(`Catalog export failed (exit ${code})`));
  });
});
const [catalog] = await Promise.all([new Response(exporter.stdout).text(), exported]);
await writeFile(join(dist, "catalog.json"), catalog);
const assets = ["index.html", "style.css", "icon-192.png"];
await Promise.all(assets.map((file) => copyFile(join("web", file), join(dist, file))));
const entryPoints = ["web/app.js", "web/run.worker.js", "web/compile.worker.js"];
await build({
  entryPoints, outdir: dist, bundle: true, format: "esm", platform: "browser",
  target: ["es2022"], external: ["./toolchain/bundle.js"], legalComments: "eof",
});
const allAssets = await readdir(toolchain);
const existingToolchain = new Set(await readdir(join(dist, "toolchain")));
const lockStat = await stat("package-lock.json");
const bundlePath = join(dist, "toolchain/bundle.js");
const bundleStat = existingToolchain.has("bundle.js") ? await stat(bundlePath) : null;
const reuseToolchain = bundleStat && bundleStat.mtimeMs >= lockStat.mtimeMs;
if (!reuseToolchain) {
  await copyFile(join(toolchain, "bundle.js"), bundlePath);
  for (const file of allAssets.filter((file) => /\.(?:wasm|tar)$/.test(file))) {
    const original = await readFile(join(toolchain, file));
    const compressed = await pack(original, { level: 6 });
    await writeFile(join(dist, "toolchain", file + ".gz"), compressed);
  }
}
const licenses = [
  ["LICENSE", "Projeto.txt"],
  ["NOTICE", "NOTICE.txt"],
  ["node_modules/@bjorn3/browser_wasi_shim/LICENSE-MIT", "WASI-Shim-MIT.txt"],
  ["node_modules/@bjorn3/browser_wasi_shim/LICENSE-APACHE", "WASI-Shim-Apache.txt"],
];
for (const file of await readdir("web/licenses")) licenses.push([join("web/licenses", file), file]);
await Promise.all(licenses.map(([source, target]) => copyFile(source, join(dist, "licenses", target))));
assets.push("app.js", "run.worker.js", "compile.worker.js", "catalog.json", ...licenses.map(([, name]) => `licenses/${name}`));
const hash = createHash("sha256");
for (const file of assets) hash.update(await readFile(join(dist, file)));
hash.update(await readFile("web/sw.js"));
hash.update(await readFile("package-lock.json"));
const version = hash.digest("hex").slice(0, 16);
const versioned = new Set(["app.js", "catalog.json", "style.css", "compile.worker.js", "run.worker.js"]);
const cached = assets.map((file) => versioned.has(file) ? `${file}?v=${version}` : file);
const index = await readFile(join(dist, "index.html"), "utf8");
await writeFile(join(dist, "index.html"), index.replaceAll("__VERSION__", version));
const worker = (await readFile("web/sw.js", "utf8"))
  .replace("__VERSION__", version)
  .replace("__ASSETS__", JSON.stringify(cached));
await writeFile(join(dist, "sw.js"), worker);
await writeFile(join(dist, ".nojekyll"), "");
const tools = await readdir(join(dist, "toolchain"));
const sizes = await Promise.all(tools.map(async (file) => (await stat(join(dist, "toolchain", file))).size));
console.log(`Build estático em ${dist}/ · compilador ${(sizes.reduce((a, b) => a + b, 0) / 1024 / 1024).toFixed(1)} MiB`);
