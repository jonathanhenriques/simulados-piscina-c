import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import test from "node:test";
import * as toolchain from "@yowasp/clang";
import { compileC, matches, sourceLocation } from "../web/compile-c.js";
import { submission } from "../web/grader.js";
import { searchExercises, starterCode } from "../web/quick.js";
import { translate } from "../web/i18n.js";
import { normalizeOutput, runC } from "../web/run-c.js";
import {
  approveExamExercise, canOpenExamExercise, createExam, examFinished, migrateDrafts,
  nextExercise, remaining, restoreExam, sessionToSave,
} from "../web/state.js";
import { describe, formatTrace } from "../web/trace.js";

const python = spawn("python3", ["-B", "-m", "piscina.exportar_web"]);
const catalog = JSON.parse(await new Response(python.stdout).text());
const { exercises, introductory, limits } = catalog;
const encoder = new TextEncoder();
const exercise = exercises.wave_line;
const official = new Set(catalog.officialLists.flatMap(({ group }) => group));
const examBank = new Set(catalog.examLevels.flatMap(({ group }) => group));

test("trace shows only tests reached, the actual compiler command and the failed diff", () => {
  const t = (key, args) => translate("pt", key, args);
  const current = exercises.print_pair;
  const result = {
    kind: "run", index: 1, exit: 0, stdout: encoder.encode("!?"), stderr: new Uint8Array(),
    commands: [["clang", "-c", "entrega/print_pair.c"]],
  };
  const trace = formatTrace(result, current, "grademe", describe(result, current, t, "pt"), t);
  assert.match(trace, /\$> clang -c entrega\/print_pair\.c/);
  assert.match(trace, /= Teste 1 de 4 =+[^]*Diff OK[^]*= Teste 2 de 4 =+/);
  assert.match(trace, /--- Esperado\n\+\+\+ Recebido\n- "\?!"\n\+ "!\?"\nDiff KO/);
  assert.match(trace, /Testes aprovados: 1\/4/);
  assert.doesNotMatch(trace, /Teste 3 de 4/);
});

async function checkCases(exercise, sources) {
  const result = await compileC(toolchain, exercise, sources);
  assert.equal(result.kind, "built", `${exercise.name}: ${result.raw ?? result.forbidden?.join(", ") ?? result.kind}`);
  const module = await WebAssembly.compile(result.wasm);
  for (const item of exercise.cases) {
    const output = runC(module, [item.argv0 ?? exercise.argv0 ?? exercise.name, ...item.args], item.stdin, limits.bytes, exercise.fixtureFiles ? item.files : undefined);
    const label = `${exercise.name} ${JSON.stringify(item.args)}`;
    assert.equal(output.error, "", label);
    assert.equal(output.exit, 0, `${label} exit ${output.exit}`);
    assert.equal(output.stderr.length, 0, label);
    const normalized = normalizeOutput(output.stdout, exercise.normalization);
    assert.ok(matches(normalized, encoder.encode(item.out)), `${label} received ${new TextDecoder().decode(normalized)}`);
  }
}

test("the workspace catalog exports eligible exercises without legacy exam modes", () => {
  assert.equal(introductory.length, 3);
  assert.equal(catalog.modules.length, 15);
  assert.deepEqual(catalog.modules[0].name, { pt: "Fora dos temas", en: "Beyond the topics" });
  assert.equal(Object.keys(exercises).length, 464);
  assert.equal("referenceCoverage" in catalog, false);
  assert.equal(new Set(Object.values(exercises).map(({ title }) => title.pt)).size, 464);
  for (const item of Object.values(exercises)) {
    assert.equal(item.subject.pt.split("\n")[0].replace(/^\*\* Exercício: \d+ · (?:Variação · )?/, "** Exercício: "), `** Exercício: ${item.title.pt} **`);
    assert.match(item.subject.pt, /^\|\|\| Arquivos da entrega:/m);
    assert.match(item.subject.pt, /^-{4,}$/m);
    assert.ok(item.subject.en.includes(item.title.en));
    assert.equal(item.title.pt, item.title.en);
    for (const file of item.files) assert.ok(item.subject.pt.includes(file), `${item.name}: ${file}`);
    assert.match(item.subject.pt, /Exemplos:/);
    assert.match(item.practiceSubject.en, /Examples:/);
    assert.ok(item.cases.length);
    assert.equal(item.hints.pt.length, 2);
    assert.equal(item.hints.en.length, 2);
  }
  assert.match(exercises.draw_meter.subject.pt, /Valores de teste: "3"/);
  assert.match(exercises.common_prefix.practiceSubject.pt, /Funções externas permitidas: nenhuma/);
  assert.match(exercises.wave_line.hints.pt[0], /write.*terminal/);
  assert.match(exercises.set_to_ten.hints.pt[0], /value.*inteiro/);
  assert.match(exercises.show_alphabet.hints.pt[0], /char.*'A'/);
  assert.match(exercises.count_stdin_lines.subject.pt, /Entrada padrão \(stdin\)/);
  assert.equal(exercises.spot_marker.title.pt, "spot_marker");
  assert.deepEqual(exercises.spot_marker.files, ["spot_marker.c"]);
  assert.deepEqual(exercises.spot_marker.cases.slice(0, 2).map(({ out }) => out), ["sinal\n", "limpo\n"]);
});

test("practice contexts and topics reference the same original challenges", () => {
  assert.deepEqual(catalog.contexts.map(({ id }) => id), Array.from(
    { length: 14 }, (_, i) => `context-C${String(i).padStart(2, "0")}`,
  ));
  const pointers = catalog.topics.find(({ id }) => id === "ponteiros");
  const recursion = catalog.topics.find(({ id }) => id === "recursao");
  assert.equal(catalog.contexts[1].name.pt, "Modelo lista C01");
  assert.deepEqual(catalog.contexts[1].group.slice(0, 3), ["set_to_ten", "set_through_two", "exchange_ints"]);
  assert.ok(catalog.contexts[1].group.slice(0, 3).every((name) => pointers.group.includes(name)));
  assert.ok(recursion.group.includes("drop_sum_by_three") && recursion.group.includes("sum_tree"));
  for (const { group } of [...catalog.contexts, ...catalog.topics]) {
    assert.equal(new Set(group).size, group.length);
    assert.ok(group.every((name) => exercises[name]?.solution));
  }
  assert.equal(new Set([...catalog.topics.flatMap(({ group }) => group), ...official, ...examBank]).size, Object.keys(exercises).length);
});

test("42 lists preserve their original exercise numbers, names and turn-in files", () => {
  assert.equal(official.size, 65);
  assert.equal(catalog.officialLists.reduce((total, { group }) => total + group.length, 0), 68);
  assert.deepEqual(catalog.officialLists.map(({ id }) => id), Array.from({ length: 9 }, (_, i) => `official-C0${i}`));
  assert.match(exercises.ft_split.subject.en, /C07\/ex05/);
  assert.equal(exercises.ft_list_push_front, undefined);
  assert.equal(exercises.ft_ten_queens_puzzle.title.en, "The Ten Queens");
  assert.deepEqual(exercises.ft_convert_base.files, ["ft_convert_base.c", "ft_convert_base2.c"]);
});

test("exam levels and search preserve variants and list membership", () => {
  assert.deepEqual(catalog.examLevels.map(({ group }) => group.length), [11, 12, 15, 15, 14, 6, 6]);
  assert.ok(catalog.examLevels[1].group.includes("ft_strlen"));
  assert.ok(catalog.officialLists[1].group.includes("ft_strlen"));
  assert.ok(catalog.examLevels[2].group.includes("ft_atoi_exam"));
  assert.ok(catalog.officialLists[4].group.includes("ft_atoi"));
  assert.deepEqual(exercises.ft_atoi_exam.files, ["ft_atoi.c"]);
  assert.equal(exercises.ft_split_exam.prototype, "char **ft_split(char *str)");
  assert.equal(searchExercises(catalog, "count words")[0], "count_words");
  assert.equal(searchExercises(catalog, "buscar marcadór")[0], "spot_marker");
  assert.deepEqual(searchExercises(catalog, "FT_ATOI.c").slice(0, 2), ["ft_atoi", "ft_atoi_exam"]);
  assert.deepEqual(searchExercises(catalog, "no-such-name"), []);
});

test("search lists each supplemental variation under its original exercise", () => {
  assert.equal(Object.keys(catalog.variations).length, Object.keys(exercises).length);
  assert.deepEqual(searchExercises(catalog, "ft_strlen").slice(0, 2), ["ft_strlen", "var_ft_strlen"]);
  assert.equal(searchExercises(catalog, "strlen_until_tab")[0], "var_ft_strlen");
  const variant = catalog.variations.var_ft_strlen;
  assert.match(variant.title.pt, /^Variação de ft_strlen/);
  assert.match(variant.summary.en, /horizontal tab/);
  assert.deepEqual(variant.files, ["strlen_until_tab.c"]);
  assert.equal(exercises[variant.name], undefined);
  assert.ok(catalog.exam.scopes.every(({ lists }) => !lists.includes(variant.name)));
});

test("exercise tips diagnose the final newline only when guidance is enabled", () => {
  for (const [language, expected] of [["pt", "O texto está certo"], ["en", "The text matches"]]) {
    const t = (key, args) => translate(language, key, args);
    const result = { kind: "run", index: 0, exit: 0, stdout: encoder.encode("~.~.~"), stderr: new Uint8Array() };
    const practice = describe(result, exercise, t, language);
    assert.ok(practice.hints.some((tip) => tip.includes(expected) && tip.includes("\\n")));
    assert.deepEqual(describe(result, exercise, t, language, { guidance: false }).hints, []);
  }
});

test("supplemental solutions grade with their own files and expected behavior", async () => {
  for (const name of ["ft_strlen", "ft_print_params", "show_program_filename", "digit_to_char", "char_to_digit",
    "moment", "check_mate", "md5_text", "ft_split"]) {
    const variation = catalog.variations[`var_${name}`];
    await checkCases(variation, variation.solution);
  }
});

test("the C00–C04 practice solutions use loops before C05 introduces recursion", () => {
  const early = [...catalog.contexts.slice(0, 5), ...catalog.officialLists.slice(0, 5)];
  for (const exercise of new Set(early.flatMap(({ group }) => group))) {
    for (const source of Object.values(exercises[exercise].solution)) {
      for (const [, , name, body] of source.matchAll(/^( *)[A-Za-z_][\w* ]*?\b(\w+)\([^\n]*\)\n\1\{\n([\s\S]*?)^\1\}/gm)) {
        assert.doesNotMatch(body, new RegExp(`\\b${name}\\s*\\(`), `${exercise}: ${name}`);
      }
    }
  }
  const combo = exercises.ft_print_comb;
  assert.equal(combo.solution["ft_print_comb.c"].match(/\bwhile\s*\(/g)?.length, 3);
  assert.match(combo.practiceSubject.pt, /termina com 689, 789/);
  assert.match(exercises.ft_recursive_factorial.solution["ft_recursive_factorial.c"], /return nb \* ft_recursive_factorial\(/);
});

test("each practice list scope draws three easy, five medium and two hard exercises", () => {
  const levels = ["easy", "easy", "easy", ...Array(5).fill("medium"), "hard", "hard"];
  const lists = catalog.contexts;
  assert.deepEqual(catalog.exam.scopes.map(({ id }) => id), lists.map(({ id }) => id.replace("context-", "")));
  for (const [index, scope] of catalog.exam.scopes.entries()) {
    const base = [...new Set(lists.slice(0, index + 1).flatMap(({ group }, i) => [
      ...group, ...(catalog.officialLists[i]?.group ?? []),
    ]))];
    assert.deepEqual(scope.lists, base);
    for (let run = 0; run < 8; run++) {
      const { queue } = createExam(exercises, catalog.exam, scope.id);
      assert.equal(new Set(queue).size, 10);
      assert.ok(queue.every((name) => base.includes(name)));
      assert.deepEqual(queue.map((name) => exercises[name].difficulty), levels);
    }
  }
  assert.ok(catalog.exam.scopes[0].lists.includes("show_letter_groups"));
});

test("an active exam keeps its deadline during reload and finished exams are excluded from session storage", () => {
  const names = Object.keys(exercises);
  const options = { now: 1000, random: () => 0.5 };
  const exam = createExam(exercises, catalog.exam, "C03", options);
  const session = { mode: "exam", exam, drafts: { practice: { file: "draft" } } };
  assert.equal(remaining(exam.deadline, 1000), 18000);
  const first = exam.current;
  const second = exam.queue[1];
  assert.equal(canOpenExamExercise(exam, second, 2000), false);
  assert.equal(approveExamExercise(exam, second, 2000), false);
  assert.equal(approveExamExercise(exam, first, 2000), true);
  assert.equal(canOpenExamExercise(exam, second, 2000), true);
  assert.equal(approveExamExercise(exam, first, 2000), false);
  exam.drafts[first] = { file: "draft" };
  exam.reports[first] = { trace: "Diff OK" };
  assert.deepEqual(sessionToSave(session, 2000), session);
  const restored = restoreExam(JSON.parse(JSON.stringify(exam)), names);
  assert.deepEqual(restored, exam);
  assert.equal(canOpenExamExercise(restored, restored.queue.at(-1), restored.deadline), true);
  assert.equal(examFinished(restored, restored.deadline), "expired");
  assert.deepEqual(sessionToSave(session, exam.deadline), { ...session, mode: "practice", exam: null });
  assert.equal(approveExamExercise(restored, restored.queue[1], restored.deadline), false);
  const ended = { ...restored, endedAt: 2500 };
  assert.equal(examFinished(ended, 2600), "ended");
  assert.equal(approveExamExercise(ended, ended.queue[1], 2600), false);
  assert.equal(sessionToSave({ ...session, exam: ended }, 2600).exam, null);
  for (const name of restored.queue.slice(1)) assert.ok(approveExamExercise(restored, name, 3500));
  assert.equal(restored.completedAt, 3500);
  assert.equal(examFinished(restored, restored.deadline), "complete");
  assert.equal(sessionToSave({ ...session, exam: restored }, 3500).exam, null);
});

test("next exercise follows the list and wraps to pending exam exercises", () => {
  const queue = ["first", "second", "third"];
  assert.equal(nextExercise(queue, "first"), "second");
  assert.equal(nextExercise(queue, "first", ["first", "second"]), "third");
  assert.equal(nextExercise(queue, "third", ["second", "third"]), "first");
  assert.equal(nextExercise(queue, "first", queue), undefined);
});

test("renamed exercises preserve drafts under their current file and function names", () => {
  const before = {
    linha_de_onda: { "linha_de_onda.c": "int main(void) { return 0; }" },
    troca_de_nibbles_iguais: { "troca_de_nibbles_iguais.c": "int troca_de_nibbles_iguais(int n);" },
  };
  assert.deepEqual(migrateDrafts(before, catalog.renamedExercises), {
    wave_line: { "wave_line.c": "int main(void) { return 0; }" },
    swap_equal_nibbles: { "swap_equal_nibbles.c": "int swap_equal_nibbles(int n);" },
  });
});

test("renamed exercises preserve an exam's queue, progress, and drafts", () => {
  const names = ["wave_line", ...Object.keys(exercises).filter((name) => name !== "wave_line").slice(0, 9)];
  const deadline = 18001000;
  const state = restoreExam({
    queue: ["linha_de_onda", ...names.slice(1)], current: "linha_de_onda", deadline,
    approved: ["linha_de_onda"], drafts: { linha_de_onda: { "linha_de_onda.c": "int main(void) {}" } },
  }, names, catalog.renamedExercises);
  assert.deepEqual(state.queue, names);
  assert.equal(state.current, "wave_line");
  assert.equal(state.deadline, deadline);
  assert.deepEqual(state.approved, ["wave_line"]);
  assert.deepEqual(state.drafts, { wave_line: { "wave_line.c": "int main(void) {}" } });
});

test("WASM compiles a program, a supplied header, standard input and multiple files", async () => {
  await checkCases(exercise, {
    "wave_line.c": String.raw`#include <unistd.h>
int main(void) { write(1, "~.~.~\n", 6); }`,
  });
  await checkCases(exercises.move_point, {
    "move_point.c": "void move_point(struct s_ponto *p, int x, int y) { p->x += x; p->y += y; }",
  });
  await checkCases(exercises.normalize_stdin_tabs, {
    "normalize_stdin_tabs.c": String.raw`#include <unistd.h>
int main(void) {
    char c;
    while (read(0, &c, 1) == 1) {
        if (c == '\t') write(1, "  ", 2);
        else write(1, &c, 1);
    }
}`,
  });
  await checkCases(exercises.even_report, {
    "main.c": String.raw`#include "par.h"
#include <unistd.h>
static void print_count(unsigned n) {
    char digit = '0' + n % 10;
    if (n >= 10) print_count(n / 10);
    write(1, &digit, 1);
}
int main(int argc, char **argv) {
    unsigned pairs = 0;
    for (int i = 1; i < argc; ++i) {
        char *last = argv[i];
        while (last[1]) ++last;
        pairs += eh_par(*last - '0');
    }
    print_count(pairs);
    write(1, "\n", 1);
}`,
    "par.h": "int eh_par(int n);",
    "par.c": "int eh_par(int n) { return n % 2 == 0; }",
  });
});

test("quick practice prefills its function and compiles the named file with real diagnostics", async () => {
  const exercise = exercises.move_point;
  const file = "move_point.c";
  const start = starterCode(exercise, file, "Escreva aqui");
  assert.equal(start, '#include "ponto.h"\n\nvoid move_point(struct s_ponto *p, int dx, int dy)\n{\n    /* Escreva aqui */\n}\n');
  const broken = { [file]: start.replace("/* Escreva aqui */", "p->x = inexistente;") };
  const failed = await compileC(toolchain, exercise, broken, file);
  assert.equal(failed.kind, "compile");
  assert.deepEqual(sourceLocation(failed.raw), {
    file, line: 5, column: 12, detail: "use of undeclared identifier 'inexistente'",
  });
  assert.deepEqual(await compileC(toolchain, exercise, exercise.solution, file), { kind: "checked", file });
});

test("header-only exercises accept a header for compilation and grading", async () => {
  const exercise = exercises["sensor_band.h"];
  const file = exercise.files[0];
  assert.equal(submission(exercise, {}, limits.bytes).kind, "missing");
  const { sources } = submission(exercise, exercise.solution, limits.bytes);
  assert.deepEqual(sources, exercise.solution);
  assert.deepEqual(await compileC(toolchain, exercise, sources, file), { kind: "checked", file });
  await checkCases(exercise, sources);
});

test("each workspace reference solution passes the browser grader cases", async () => {
  const names = new Set([...introductory, ...catalog.topics.flatMap(({ group }) => group), ...official, ...examBank]);
  assert.deepEqual(names, new Set(Object.keys(exercises)));
  for (const name of names) {
    const exercise = exercises[name];
    const reference = exercise.solution;
    assert.ok(reference, name);
    assert.deepEqual(Object.keys(reference), exercise.files);
    for (const [file, source] of Object.entries(reference)) {
      const code = source.replace(/\/\*[\s\S]*?\*\/|\/\/[^\n]*|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g, "");
      assert.doesNotMatch(code, /\b(?:for|do|switch|case|goto)\b|\?/, `${name}/${file}`);
    }
    await checkCases(exercise, reference);
  }
});

test("grading identifies missing files, source coordinates and forbidden functions", async () => {
  assert.equal(submission(exercise, {}, limits.bytes).kind, "missing");
  const compile = await compileC(toolchain, exercise, {
    "wave_line.c": "int main(void) {\n    return undefined_name;\n}",
  });
  const location = sourceLocation(compile.raw);
  assert.equal(compile.kind, "compile");
  assert.equal(location.file, "wave_line.c");
  assert.equal(location.line, 2);
  assert.ok(location.column > 1);
  const forbidden = await compileC(toolchain, exercise, {
    "wave_line.c": '#include <stdio.h>\nint main(void) { puts("~.~.~"); }',
  });
  assert.deepEqual(forbidden, { kind: "forbidden", forbidden: ["puts"] });
  const beacon = await compileC(toolchain, exercises.beacon_line, {
    "beacon_line.c": '#include <stdio.h>\nint main(void) { return printf("%d\\n", 1); }',
  });
  assert.deepEqual(beacon, { kind: "forbidden", forbidden: ["printf"] });
});

test("the trace identifies a missing final newline only with guidance", () => {
  const result = { kind: "run", index: 0, exit: 0, stdout: encoder.encode("~.~.~"), stderr: new Uint8Array() };
  for (const [lang, expected, diff] of [["pt", /quebra de linha final/, /Primeira diferença/], ["en", /final newline/, /First difference/]]) {
    const t = (key, args) => translate(lang, key, args);
    assert.match(describe(result, exercise, t, lang).message, expected);
    const exam = describe(result, exercise, t, lang, { guidance: false });
    assert.doesNotMatch(exam.message, expected);
    assert.match(exam.message, diff);
    const twoLines = { ...exercise, cases: [{ ...exercise.cases[0], out: "~.~.~\nnext\n" }] };
    assert.doesNotMatch(describe(result, twoLines, t, lang).message, expected);
  }
});
