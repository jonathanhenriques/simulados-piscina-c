import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import test from "node:test";
import * as toolchain from "@yowasp/clang";
import { compileC, matches, sourceLocation } from "../web/compile-c.js";
import { submission } from "../web/grader.js";
import { translate } from "../web/i18n.js";
import { runC } from "../web/run-c.js";
import { applyGrade, choosePath, chooseReplacement, createSession, remaining, restoreSession } from "../web/state.js";
import { describe } from "../web/trace.js";

const python = spawn("python3", ["-B", "-m", "piscina.exportar_web"]);
const catalog = JSON.parse(await new Response(python.stdout).text());
const { exercises, guide, limits, preferences, profiles } = catalog;
const encoder = new TextEncoder();
const exercise = exercises.linha_de_onda;

async function checkCases(exercise, sources) {
  const result = await compileC(toolchain, exercise, sources);
  assert.equal(result.kind, "built", result.raw);
  const module = await WebAssembly.compile(result.wasm);
  for (const item of exercise.cases) {
    const output = runC(module, [exercise.name, ...item.args], item.stdin, limits.bytes);
    assert.equal(output.exit, 0);
    assert.equal(output.error, "");
    assert.equal(output.stderr.length, 0);
    assert.ok(matches(output.stdout, encoder.encode(item.out)));
  }
}

test("the exported catalog shares modes, credentials and guide rules", () => {
  assert.deepEqual(catalog.account, { user: "exam", password: "exam", previousPassword: "exemm" });
  assert.equal(guide.minutes, 10);
  assert.equal(guide.exercises.length, 3);
  assert.equal(catalog.modules.length, 14);
  assert.equal(profiles.length, 4);
  for (const profile of profiles) {
    const path = choosePath(profile.groups, () => 0.5);
    assert.equal(new Set(path).size, profile.groups.length);
    assert.ok(path.every((name, i) => profile.groups[i].includes(name)));
  }
  for (const item of Object.values(exercises)) {
    assert.ok(item.subject.pt.includes(item.name));
    assert.ok(item.subject.en.includes(item.name));
    assert.ok(item.cases.length);
  }
});

test("three failed practice submissions offer a replacement and retain source", () => {
  const session = createSession({
    queue: ["linha_de_onda"], alternatives: ["duas_bordas"], title: "Practice",
  }, preferences, 1000);
  session.sources.linha_de_onda = { "linha_de_onda.c": "draft" };
  assert.equal(applyGrade(session, "missing", preferences, 1000), "retry");
  assert.equal(applyGrade(session, "compile", preferences, 1000), "retry");
  assert.equal(applyGrade(session, "timeout", preferences, 1000), "retry");
  assert.equal(applyGrade(session, "run", preferences, 1000), "offer");
  assert.equal(chooseReplacement(session), true);
  assert.deepEqual(session.queue, ["duas_bordas"]);
  assert.equal(session.sources.linha_de_onda["linha_de_onda.c"], "draft");
  assert.deepEqual(restoreSession(session, catalog).visited, ["linha_de_onda", "duas_bordas"]);
});

test("a timed exam enforces its deadline and only advances on a pass", () => {
  const session = createSession({ queue: guide.exercises, minutes: guide.minutes }, preferences, 1000);
  const options = { ...preferences, cooldown: 15 };
  for (let i = 0; i < 3; i++) assert.equal(applyGrade(session, "run", options, 1000), "retry");
  assert.equal(session.index, 0);
  assert.equal(session.nextAttempt, 16000);
  assert.equal(applyGrade(session, "run", { ...options, progressiveCooldown: true }, 16000), "retry");
  assert.equal(session.nextAttempt, 61000);
  assert.equal(remaining(session.deadline, 1000), 600);
  assert.equal(applyGrade(session, "pass", options, 2000), "advance");
  assert.equal(session.index, 1);
  assert.equal(session.nextAttempt, 0);
  assert.equal(remaining(session.deadline, 602000), 0);
});

test("WASM compiles a program, a supplied header, standard input and multiple files", async () => {
  await checkCases(exercise, {
    "linha_de_onda.c": String.raw`#include <unistd.h>
int main(void) { write(1, "~.~.~\n", 6); }`,
  });
  await checkCases(exercises.mover_ponto, {
    "mover_ponto.c": "void mover_ponto(struct s_ponto *p, int x, int y) { p->x += x; p->y += y; }",
  });
  await checkCases(exercises.normalizar_tabs_stdin, {
    "normalizar_tabs_stdin.c": String.raw`#include <unistd.h>
int main(void) {
    char c;
    while (read(0, &c, 1) == 1) {
        if (c == '\t') write(1, "  ", 2);
        else write(1, &c, 1);
    }
}`,
  });
  await checkCases(exercises.relatorio_de_pares, {
    "main.c": String.raw`#include "par.h"
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int pairs = 0;
    for (int i = 1; i < argc; ++i) pairs += eh_par(atoi(argv[i]));
    printf("%d\n", pairs);
}`,
    "par.h": "int eh_par(int n);",
    "par.c": "int eh_par(int n) { return n % 2 == 0; }",
  });
});

test("grading identifies missing files, source coordinates and forbidden functions", async () => {
  assert.equal(submission(exercise, {}, limits.bytes).kind, "missing");
  const compile = await compileC(toolchain, exercise, {
    "linha_de_onda.c": "int main(void) {\n    return undefined_name;\n}",
  });
  const location = sourceLocation(compile.raw);
  assert.equal(compile.kind, "compile");
  assert.equal(location.file, "linha_de_onda.c");
  assert.equal(location.line, 2);
  assert.ok(location.column > 1);
  const forbidden = await compileC(toolchain, exercise, {
    "linha_de_onda.c": '#include <stdio.h>\nint main(void) { puts("~.~.~"); }',
  });
  assert.deepEqual(forbidden, { kind: "forbidden", forbidden: ["puts"] });
});

test("the trace identifies a missing newline in either language", () => {
  const result = { kind: "run", index: 0, exit: 0, stdout: encoder.encode("~.~.~"), stderr: new Uint8Array() };
  for (const [lang, expected] of [["pt", /quebra de linha esperada/], ["en", /expected newline/]]) {
    const report = describe(result, exercise, (key, args) => translate(lang, key, args), lang);
    assert.match(report.message, expected);
  }
});
