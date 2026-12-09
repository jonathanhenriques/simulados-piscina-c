import { sourceLocation } from "./compile-c.js";
import { checkCompilation, grade, prepareCompiler } from "./grader.js";
import { translate } from "./i18n.js";
import {
  approveExamExercise, canOpenExamExercise, createExam, examFinished, migrateDrafts,
  nextExercise, pendingExercise, remaining, restoreExam, sessionToSave,
} from "./state.js";
import { describe, formatTrace } from "./trace.js";

const flags = ["-Wall", "-Wextra", "-Werror", "-c"];
const defaultSplit = 28;
const clampSplit = (value) => Math.max(0, Math.min(100, Math.round(value)));

function indentCode(editor) {
  const { value, selectionStart, selectionEnd, selectionDirection } = editor;
  const selected = selectionStart !== selectionEnd;
  const start = selected ? value.slice(0, selectionStart).lastIndexOf("\n") + 1 : selectionStart;
  const indented = "\t" + value.slice(start, selectionEnd).replace(/\n(?=.)/gs, "\n\t");
  editor.setSelectionRange(start, selectionEnd);
  // Native insertion preserves the textarea's undo history.
  if (!editor.ownerDocument.execCommand?.("insertText", false, indented)) {
    editor.setRangeText(indented, start, selectionEnd, "end");
    editor.dispatchEvent(new Event("input", { bubbles: true }));
  }
  if (selected) editor.setSelectionRange(selectionStart + 1, start + indented.length, selectionDirection);
}

export function starterCode(exercise, file, comment) {
  const attachment = exercise.attachment?.[0];
  if (attachment === file) return exercise.attachment[1];
  if (file.endsWith(".h")) {
    const guard = file.toUpperCase().replace(/[^A-Z0-9]+/g, "_");
    return `#ifndef ${guard}\n# define ${guard}\n/* ${comment} */\n#endif\n`;
  }
  if (file !== exercise.files[0] || !file.endsWith(".c")) return "";
  const takesArgs = exercise.multiple || exercise.cases.some(({ args }) => args.length);
  const signature = exercise.prototype || (takesArgs ? "int main(int argc, char **argv)" : "int main(void)");
  const header = attachment ?? (exercise.prototype ? exercise.files.find((name) => name.endsWith(".h")) : null);
  const include = header ? `#include "${header}"\n\n` : "";
  return `${include}${signature}\n{\n    /* ${comment} */\n}\n`;
}

function formatClock(seconds) {
  return [Math.floor(seconds / 3600), Math.floor(seconds / 60) % 60, seconds % 60]
    .map((value) => String(value).padStart(2, "0")).join(":");
}

function pickRandom(list, exclude) {
  const pool = exclude && list.length > 1 ? list.filter((item) => item !== exclude) : list;
  return pool[Math.floor(Math.random() * pool.length)];
}

const searchKey = (text) => text.toLowerCase().normalize("NFD").replace(/[^a-z0-9]/g, "");

export function searchExercises(catalog, query) {
  const raw = query.trim().toLowerCase().replace(/\.c$/, "");
  const key = searchKey(catalog.examAliases?.[raw] ?? raw);
  if (!key) return [];
  const matches = Object.values(catalog.exercises).flatMap((item) => {
    const title = searchKey(item.title.en.replace(/ \(Exam\)$/, ""));
    const id = searchKey(item.name);
    const previous = searchKey(item.previousTitle ?? "");
    const rank = id === key || title === key ? 0
      : id.startsWith(key) || title.startsWith(key) ? 1
        : id.includes(key) || title.includes(key) || previous.includes(key) ? 2 : -1;
    return rank < 0 ? [] : [{ name: item.name, rank }];
  });
  const ranks = new Map(matches.map(({ name, rank }) => [name, rank]));
  for (const variant of Object.values(catalog.variations ?? {})) {
    const names = [variant.name, variant.title.pt, variant.title.en].map(searchKey);
    const own = names.some((name) => name === key) ? 0 : names.some((name) => name.includes(key)) ? 2 : Infinity;
    const rank = Math.min(own, ranks.get(variant.base) ?? Infinity);
    if (rank < Infinity) matches.push({ name: variant.name, rank: rank + 0.5 });
  }
  return matches.sort((a, b) => a.rank - b.rank || a.name.localeCompare(b.name))
    .map(({ name }) => name);
}

export function createQuickPractice(catalog, { saved, save, savedReview, saveReview, escape, showDialog }) {
  const difficultyLabels = { easy: "diffEasy", medium: "diffMedium", hard: "diffHard" };
  const difficulties = Object.keys(difficultyLabels);
  const exerciseLevel = (name) => catalog.exercises[name].difficulty;
  const variations = catalog.variations ?? {};
  const byBase = new Map(Object.values(variations).map((item) => [item.base, item]));
  const catalogItem = (name) => catalog.exercises[name] ?? variations[name];
  const solutionFor = (name) => catalogItem(name)?.solution;
  const all = [...new Set([...catalog.introductory, ...Object.keys(catalog.exercises)])]
    .filter((name) => solutionFor(name))
    .sort((a, b) => difficulties.indexOf(exerciseLevel(a)) - difficulties.indexOf(exerciseLevel(b)));
  const contexts = catalog.contexts;
  const lists = catalog.officialLists;
  const examLevels = [
    { id: "exam-all", name: {
      pt: translate("pt", "quickExamPractice"), en: translate("en", "quickExamPractice"),
    },
      group: catalog.examLevels.flatMap(({ group }) => group) },
    ...catalog.examLevels,
  ];
  const themes = new Map([["", all], ...[...examLevels, ...lists, ...contexts, ...catalog.modules].map(({ id, group }) => [id, group])]);
  const topics = new Map(catalog.topics.map(({ id, group }) => [id, new Set(group)]));
  const firstExercise = (names, exclude) => {
    const easiest = difficulties.find((level) => names.some((name) => exerciseLevel(name) === level));
    return pickRandom(names.filter((name) => exerciseLevel(name) === easiest), exclude);
  };
  const filteredGroup = (themeId, topicId, diff) => themes.get(themeId).filter((name) =>
    (!topicId || topics.get(topicId)?.has(name)) && (!diff || exerciseLevel(name) === diff));
  const theme = themes.has(saved?.theme) ? saved.theme : "";
  const topic = filteredGroup(theme, saved?.topic).length ? saved?.topic ?? "" : "";
  const savedLevel = saved?.difficulty === "very_easy" ? "easy" : saved?.difficulty;
  const difficulty = difficulties.includes(savedLevel) && filteredGroup(theme, topic, savedLevel).length
    ? savedLevel : "";
  const pool = filteredGroup(theme, topic, difficulty);
  const renamed = catalog.renamedExercises;
  const lastExercise = renamed[saved?.exercise] ?? saved?.exercise;
  const initial = pool.includes(lastExercise) ? lastExercise : /^(?:context|official|exam)-/.test(theme) ? pool[0] : firstExercise(pool);
  const exam = restoreExam(saved?.exam, all, renamed);
  if (exam && !canOpenExamExercise(exam, exam.current)) exam.current = pendingExercise(exam);
  let archivedExam = restoreExam(savedReview, all, renamed);
  if (archivedExam && !examFinished(archivedExam)) archivedExam = null;
  let archiveSaved = Boolean(archivedExam);
  const state = {
    theme, topic, difficulty, exercise: initial,
    drafts: migrateDrafts(saved?.drafts, renamed),
    practiceResults: { ...saved?.practiceResults },
    variation: initial === lastExercise && Object.hasOwn(variations, saved?.variation) ? saved.variation : null,
    variationReturn: saved?.variationReturn === "next" ? "next" : "search",
    mode: saved?.mode === "exam" && exam && !examFinished(exam) ? "exam" : "practice",
    exam,
    split: Number.isFinite(saved?.split) ? clampSplit(saved.split) : defaultSplit,
    startedAt: initial === lastExercise && Number.isFinite(saved?.startedAt) ? saved.startedAt : Date.now(),
  };
  let container;
  let language;
  let selectedFile;
  let tab = "subject";
  let report;
  let busy = false;
  let timedValidation;
  let commandText = "";
  let showingReview = false;
  let hintCount = 1;
  const mobileLayout = window.matchMedia(
    "(max-width: 740px) and (pointer: coarse), (max-width: 960px) and (max-height: 540px) and (pointer: coarse)",
  );
  const editorResize = new ResizeObserver(([{ target }]) => syncGutterWidth(target));
  const t = (key, vars) => translate(language, key, vars);
  const inExam = () => state.mode !== "practice";
  const viewedExam = () => state.mode === "review" ? archivedExam : state.exam;
  const canReview = () => !inExam() || Boolean(examFinished(viewedExam()));
  const endLabel = (end) => t({ complete: "examComplete", expired: "examExpired", ended: "examEnded" }[end]);
  const currentName = () => inExam() ? viewedExam().current : state.variation ?? state.exercise;
  const exercise = () => catalogItem(currentName());
  const exerciseTitle = (name) => catalogItem(name).title?.[language] ?? name;
  const practiceResult = () => state.practiceResults[currentName()];
  const availableVariation = () => {
    if (inExam() || state.variation || !practiceResult()?.passed) return undefined;
    const variant = byBase.get(currentName());
    return variant && !state.practiceResults[variant.name]?.passed ? variant : undefined;
  };
  const drafts = () => inExam() ? viewedExam().drafts : state.drafts;
  const exerciseNames = () => inExam() ? viewedExam().queue : filteredGroup(state.theme, state.topic, state.difficulty);
  const currentList = () => lists.find(({ id }) => id === state.theme);
  const listNumber = (name) => `ex${String(currentList().group.indexOf(name)).padStart(2, "0")} · `;
  const diffLabel = (level) => t(difficultyLabels[level] ?? "diffMedium");
  const fileList = () => [...exercise().files, ...(exercise().attachment ? [exercise().attachment[0]] : [])];
  const codeFor = (file) => drafts()[currentName()]?.[file] ?? starterCode(exercise(), file, t("quickBody"));
  const compileFile = () => exercise().files.includes(selectedFile) && /\.[ch]$/.test(selectedFile)
    ? selectedFile : (exercise().files.find((file) => file.endsWith(".c")) ?? exercise().files[0]);
  const compileCommand = (file) => `cc ${flags.join(" ")} ${file}`;

  function persist() {
    const snapshot = sessionToSave(state);
    if (snapshot !== state && state.exam !== archivedExam) {
      archivedExam = state.exam;
      archiveSaved = saveReview(archivedExam);
    }
    save(snapshot !== state && !archiveSaved ? state : snapshot);
  }

  const scopeName = (id) => t("examUpTo", { model: id === "all" ? "C13" : id });

  function advanceTarget(action) {
    if (inExam()) {
      const exam = viewedExam();
      if (action === "next" && !examFinished(exam) && exam.approved.includes(exam.current)) return pendingExercise(exam);
      return undefined;
    }
    return nextExercise(exerciseNames(), currentName());
  }

  function paintAdvance() {
    const button = container.querySelector("[data-quick-advance]");
    const variantButton = container.querySelector('[data-quick-action="variation"]');
    if (variantButton) {
      const visible = Boolean(availableVariation());
      variantButton.hidden = !visible;
      container.querySelector("#quick-variation-summary").hidden = !visible;
    }
    const approved = inExam() ? viewedExam().approved.includes(currentName()) : practiceResult()?.passed;
    if (!inExam() && state.variation) {
      button.dataset.quickAction = "continue-practice";
      button.textContent = t(approved ? "quickContinuePractice" : "quickSkipVariation");
      button.hidden = false;
      return;
    }
    const action = approved ? "next" : "skip";
    button.dataset.quickAction = action;
    button.textContent = t(approved ? "quickNext" : "quickSkip");
    button.hidden = !advanceTarget(action);
  }

  function updateClock() {
    const clock = container?.querySelector("#quick-clock");
    if (!clock) return;
    const now = Date.now();
    if (state.exam && state.exam !== archivedExam && examFinished(state.exam, now) && !timedValidation) {
      persist();
      if (state.mode !== "exam") {
        showingReview = false;
        return render();
      }
    }
    const exam = viewedExam();
    const end = exam && examFinished(exam, now);
    if (!inExam()) {
      clock.textContent = formatClock(Math.max(0, Math.floor((now - state.startedAt) / 1000)));
      return;
    }
    clock.textContent = formatClock(remaining(exam.deadline, exam.completedAt ?? exam.endedAt ?? now));
    const progress = container.querySelector("#exam-progress");
    const count = t("examProgress", { approved: exam.approved.length, total: exam.queue.length });
    const score = t("examScore", { points: exam.approved.length * catalog.exam.points });
    const text = end ? `${endLabel(end)} · ${count} · ${score}` : count;
    if (progress.textContent !== text) progress.textContent = text;
    container.querySelector('[data-quick-action="grade"]').disabled = busy || Boolean(end) || exam.approved.includes(exam.current);
    container.querySelector('[data-quick-action="compile"]').disabled = busy || Boolean(end);
    const endButton = container.querySelector('[data-quick-action="end-exam"]');
    if (endButton) endButton.hidden = Boolean(end);
    for (const button of container.querySelectorAll('[data-quick-action="hint"], [data-quick-action="solution"]')) {
      button.hidden = !end;
    }
    if (end && !showingReview) {
      showingReview = true;
      container.querySelector("#quick-tab-subject").textContent = t("practiceSubject");
      container.querySelector("#quick-subject").textContent = exercise().practiceSubject[language];
      container.querySelector("#quick-code").readOnly = true;
      for (const option of container.querySelector("#quick-exercise-choice").options) option.disabled = false;
      report = exam.reports[exam.current];
      paintAdvance();
      paintReport();
      updateGutter();
    }
    if (end === "expired") timedValidation?.abort();
  }

  function syncGutterWidth(editor) {
    if (editor.wrap !== "soft") return;
    const gutter = editor.previousElementSibling;
    const style = getComputedStyle(editor);
    const scrollbar = editor.offsetWidth - editor.clientWidth;
    const padding = parseFloat(style.paddingLeft) + parseFloat(style.paddingRight);
    const width = editor.getBoundingClientRect().width - scrollbar - padding;
    gutter.style.setProperty("--quick-text-width", `${Math.max(0, width)}px`);
    gutter.scrollTop = editor.scrollTop;
  }

  function updateGutter() {
    const editor = container.querySelector("#quick-code");
    const gutter = container.querySelector("#quick-gutter");
    const lines = editor.value.split("\n");
    const errorLine = report?.location?.file === selectedFile ? report.location.line : null;
    const number = (index) => index + 1 === errorLine ? `<mark>${index + 1}</mark>` : index + 1;
    if (editor.wrap === "soft") {
      gutter.style.setProperty("--quick-gutter-digits", Math.max(2, String(lines.length).length));
      // The hidden code has the textarea's text width and typography, so each number
      // follows its source line even when the browser wraps that line across several rows.
      gutter.innerHTML = lines.map((line, index) => `<span class="quick-gutter-line"><span class="quick-line-number">${number(index)}</span>${escape(line)}</span>`).join("");
      syncGutterWidth(editor);
    } else {
      gutter.innerHTML = lines.map((_, index) => number(index)).join("\n");
      gutter.scrollTop = editor.scrollTop;
    }
  }

  function configureLayout() {
    editorResize.disconnect();
    const editor = container.querySelector("#quick-code");
    const command = container.querySelector("#quick-command-input");
    const hint = container.querySelector("#quick-compile-hint");
    const mobile = mobileLayout.matches;
    editor.wrap = mobile ? "soft" : "off";
    for (const field of [editor, command]) {
      if (mobile) field.setAttribute("autocapitalize", "off");
      else field.removeAttribute("autocapitalize");
    }
    if (mobile) {
      hint.innerHTML = t("quickCompileHint", {
        file: escape(compileFile()), flags: flags.map((flag) => `<span>${escape(flag)}</span>`).join(" "),
      });
    } else {
      hint.textContent = t("quickCompileHint", { file: compileFile(), flags: flags.join(" ") });
    }
    updateGutter();
    if (mobile) editorResize.observe(editor);
  }

  function reportMarkup(entry, detail = false) {
    if (!entry) return "";
    const { tone, title, location, download } = entry;
    const message = detail ? entry.trace ?? entry.message : entry.terminalMessage ?? entry.message;
    const mb = (bytes) => (bytes / 1_000_000).toLocaleString(language === "en" ? "en" : "pt-BR", {
      minimumFractionDigits: 1, maximumFractionDigits: 1,
    });
    return `<div class="quick-report" data-tone="${escape(tone)}">
      <strong>${escape(title)}</strong>
      ${download ? `<div class="quick-download">
        <progress aria-label="${escape(title)}" value="${download.loaded}" max="${download.total}"></progress>
        <span>${t("compilerProgress", { loaded: mb(download.loaded), total: mb(download.total) })}</span>
      </div>` : ""}
      ${location && fileList().includes(location.file) ? `<button type="button" class="quick-location" data-quick-action="error">
        ${escape(`${location.file}:${location.line}:${location.column}`)}
      </button>` : ""}
      ${message ? `<pre tabindex="0" data-select-all${detail ? ' class="quick-diagnostic"' : ""}>${escape(message)}</pre>` : ""}
      ${entry.retryCompiler ? `<button type="button" class="btn-line" data-quick-action="retry-compiler">${t("compilerRetry")}</button>` : ""}
      ${!inExam() && entry.hints?.length && practiceResult()?.hints?.length
        ? `<button type="button" class="btn-line" data-quick-action="error-hint">${t("quickOpenErrorHint")}</button>` : ""}
    </div>`;
  }

  function paintReport() {
    container.querySelector("#quick-output").innerHTML = reportMarkup(report)
      || `<p class="quick-idle">${t("quickIdle")}</p>`;
    container.querySelector("#quick-trace").innerHTML = reportMarkup(report, true)
      || `<p class="subtle">${t("noTrace")}</p>`;
  }

  function render() {
    const files = fileList();
    if (!files.includes(selectedFile)) [selectedFile] = files;
    const readOnly = selectedFile === exercise().attachment?.[0];
    const disabled = busy ? " disabled" : "";
    const exam = inExam() ? viewedExam() : null;
    const examEnd = exam && examFinished(exam);
    const activeExam = state.exam && !examFinished(state.exam);
    const variant = availableVariation();
    const selectedExercise = exam ? exam.current : state.exercise;
    const examAction = activeExam && state.mode !== "exam" ? "examResume" : "examStart";
    const availableLevels = new Set(filteredGroup(state.theme, state.topic).map(exerciseLevel));
    const options = (items, selected) => items.map(({ id, name }) =>
      `<option value="${escape(id)}"${id === selected ? " selected" : ""}>${escape(name[language])}</option>`).join("");
    const selectField = (label, id, choices, attributes = "") => `<label class="quick-theme">${t(label)}
      <span class="quick-select">
        <select id="${id}"${attributes}${disabled}>${choices}</select>
        <span class="quick-select-value" aria-hidden="true"></span>
      </span>
    </label>`;
    container.innerHTML = `<section class="quick-workspace" aria-label="Mergulho C">
        <div class="quick-controls">
          <div class="quick-modes" role="group" aria-label="${t("mode")}">
            <button type="button" data-quick-action="mode" data-value="practice" aria-pressed="${!exam}"${disabled}>${t("practice")}</button>
            <button type="button" data-quick-action="mode" data-value="exam" aria-pressed="${Boolean(exam && !examEnd)}"${disabled}>${t(examAction)}</button>
            ${archivedExam && (!exam || examEnd) ? `<button type="button" data-quick-action="mode" data-value="review"
              aria-pressed="${Boolean(examEnd)}"${disabled}>${t("examReview")}</button>` : ""}
          </div>
          ${exam ? "" : `<form class="quick-search" role="search" id="quick-search">
            <label for="quick-search-input">${t("quickSearch")}</label>
            <input id="quick-search-input" type="search" placeholder="count_words" autocomplete="off" spellcheck="false"${disabled}>
            <div class="quick-search-results" id="quick-search-results" hidden></div>
          </form>
          ${selectField("quickPath", "quick-theme", `
              <option value="">${t("quickAll")}</option>
              <optgroup label="${t("quickExamLevels")}">${options(examLevels, state.theme)}</optgroup>
              <optgroup label="${t("quickOfficialLists")}">${options(lists, state.theme)}</optgroup>
              <optgroup label="${t("quickContexts")}">${options(contexts, state.theme)}</optgroup>
              <optgroup label="${t("quickThemes")}">${options(catalog.modules, state.theme)}</optgroup>
            `)}
            ${selectField("quickTopic", "quick-topic", `
              <option value="">${t("quickAllTopics")}</option>
              ${options(catalog.topics.filter(({ id }) => filteredGroup(state.theme, id).length), state.topic)}
            `)}
            ${selectField("quickDifficulty", "quick-difficulty", `
              <option value="">${t("quickAllDifficulties")}</option>
              ${difficulties.map((level) =>
                `<option value="${level}"${level === state.difficulty ? " selected" : ""}${availableLevels.has(level) ? "" : " disabled"}>${escape(diffLabel(level))}</option>`).join("")}
            `)}`}
          ${selectField("quickExercise", "quick-exercise-choice", `
              ${exerciseNames().map((name, i) => `<option value="${escape(name)}"${name === selectedExercise ? " selected" : ""}${exam && !canOpenExamExercise(exam, name) ? " disabled" : ""}>
                ${exam ? `${i + 1}/${exam.queue.length} · ` : currentList() ? listNumber(name) : ""}${escape(exerciseTitle(name))} · ${escape(diffLabel(catalog.exercises[name]?.difficulty))}${exam?.approved.includes(name) ? " ✓" : ""}</option>`).join("")}
            `, ` title="${escape(exerciseTitle(currentName()))}"`)}
          <div class="quick-timer"><span>${t(exam ? "examTime" : "quickElapsed")}</span><strong id="quick-clock" role="timer"></strong></div>
          ${exam ? `<span class="quick-theme">${escape(scopeName(exam.scope))}</span>
            <span id="exam-progress" role="status"></span>
            ${!examEnd ? `<button type="button" class="btn-line" data-quick-action="end-exam"${disabled}>${t("examEnd")}</button>` : ""}` : ""}
          <button type="button" class="btn-line quick-reset" data-quick-action="reset"${disabled}>${t("quickReset")}</button>
        </div>
      <div class="quick-grid" style="--quick-split: ${state.split / 100}">
        <div class="quick-left"><div class="quick-left-panels">
        <section class="quick-reference" aria-label="${t("quickReference")}">
          <div class="quick-tabs" role="tablist" aria-label="${t("quickReference")}">
            ${[["subject", t(canReview() ? "practiceSubject" : "subject")], ["trace", t("trace")]].map(([name, label]) =>
              `<button type="button" id="quick-tab-${name}" role="tab" aria-selected="${tab === name}" tabindex="${tab === name ? 0 : -1}"
                aria-controls="quick-${name}" data-quick-action="tab" data-value="${name}">${label}</button>`).join("")}
          </div>
          <pre class="subject" id="quick-subject" role="tabpanel" aria-labelledby="quick-tab-subject" tabindex="0" data-select-all${tab === "subject" ? "" : " hidden"}>${escape(exercise()[canReview() ? "practiceSubject" : "subject"][language])}</pre>
          <div id="quick-trace" role="tabpanel" aria-labelledby="quick-tab-trace"${tab === "trace" ? "" : " hidden"}></div>
        </section>
        <section class="terminal quick-terminal" aria-labelledby="quick-terminal-title">
          <header><h2 id="quick-terminal-title">${t("quickTerminal")}</h2>
            <button type="button" class="btn-quiet" data-quick-action="compile"${disabled}>${t("quickCompile")}</button>
          </header>
          <p class="quick-compile-hint" id="quick-compile-hint"></p>
          <div class="quick-output" id="quick-output" role="status" aria-live="polite"></div>
          <form class="command" id="quick-command">
            <label aria-hidden="true" for="quick-command-input">$</label>
            <input id="quick-command-input" name="command" aria-label="${t("command")}" aria-describedby="quick-compile-hint" placeholder="cc · grademe · help" autocomplete="off" spellcheck="false"${disabled}>
            <button type="submit"${disabled}>${t("run")}</button>
          </form>
        </section>
        </div></div>
        <div class="quick-divider" role="separator" tabindex="0" aria-orientation="vertical"
          aria-controls="quick-editor" aria-label="${t("quickResize")}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${state.split}"></div>
        <section class="quick-editor" id="quick-editor" aria-labelledby="quick-editor-title">
          <div class="quick-editor-head">
            <h2 id="quick-editor-title">${t("quickEditor")}</h2>
            <div class="quick-actions">
              <button type="button" class="btn-line" data-quick-action="hint"${canReview() ? "" : " hidden"}${disabled}>${t("quickHint")}</button>
              <button type="button" class="btn-line" data-quick-action="solution"${canReview() ? "" : " hidden"}${disabled}>${t("quickSolution")}</button>
              <button type="button" class="btn-line" data-quick-advance${disabled}></button>
              ${variant ? `<button type="button" class="btn-line" data-quick-action="variation" aria-describedby="quick-variation-summary"${disabled}>${t("quickPracticeVariation")}</button>` : ""}
              <button type="button" data-quick-action="grade"${disabled}>${t("quickValidate")}</button>
            </div>
          </div>
          ${variant ? `<p class="quick-instructions" id="quick-variation-summary">${escape(variant.summary[language])}</p>` : ""}
          ${!exam && state.variation ? `<p class="quick-instructions">${escape(exerciseTitle(state.variation))}</p>` : ""}
          <p class="quick-instructions" id="quick-code-help">${t("quickPaste")} ${t("quickIndent")}</p>
          <div class="quick-files" aria-label="${t("editor")}">
            ${files.length === 1 ? `<code>${escape(selectedFile)}</code>` : files.map((file) =>
              `<button type="button" aria-pressed="${file === selectedFile}" data-quick-action="file" data-value="${escape(file)}"${disabled}>${escape(file)}</button>`).join("")}
            <span class="quick-diff" data-difficulty="${escape(exercise().difficulty || "medium")}">${escape(diffLabel(exercise().difficulty))}</span>
            <span class="quick-kind">${t(exercise().prototype ? "quickKindFunction" : exercise().files.every((file) => file.endsWith(".h")) ? "quickKindHeader" : "quickKindProgram")}</span>
          </div>
          <div class="quick-code-frame">
            <pre id="quick-gutter" aria-hidden="true"></pre>
            <textarea id="quick-code" aria-label="${escape(selectedFile)}" aria-describedby="quick-code-help" wrap="off" spellcheck="false"
              ${readOnly || busy ? "readonly" : ""}>${"\n" + escape(codeFor(selectedFile))}</textarea>
          </div>
        </section>
      </div>
    </section>`;
    for (const field of container.querySelectorAll(".quick-select")) {
      field.lastElementChild.textContent = field.firstElementChild.selectedOptions[0]?.textContent.trim() ?? "";
    }
    container.querySelector("#quick-command-input").value = commandText;
    updateClock();
    configureLayout();
    paintReport();
    paintAdvance();
    bindDivider();
  }

  function bindDivider() {
    const handle = container.querySelector(".quick-divider");
    const grid = handle.parentElement;
    let drag;
    const adjust = (value) => {
      state.split = clampSplit(value);
      grid.style.setProperty("--quick-split", state.split / 100);
      handle.setAttribute("aria-valuenow", state.split);
    };
    handle.addEventListener("pointerdown", (event) => {
      if (!event.isPrimary || event.button !== 0) return;
      const style = getComputedStyle(grid);
      const length = (property) => Number.parseFloat(style.getPropertyValue(property));
      const panels = length("--reference-min") + length("--editor-min");
      const gutters = length("--divider-width") + length("--panel-gap") * 2;
      const room = grid.clientWidth - panels - gutters;
      if (room <= 0) return;
      drag = { x: event.clientX, position: state.split, room };
      handle.setPointerCapture(event.pointerId);
      grid.classList.add("quick-resizing");
    });
    handle.addEventListener("pointermove", (event) => {
      if (drag && handle.hasPointerCapture(event.pointerId)) {
        adjust(drag.position + (event.clientX - drag.x) * 100 / drag.room);
      }
    });
    handle.addEventListener("lostpointercapture", () => {
      drag = undefined;
      grid.classList.remove("quick-resizing");
      persist();
    });
    handle.addEventListener("keydown", (event) => {
      const targets = { ArrowLeft: state.split - 5, ArrowRight: state.split + 5, Home: 0, End: 100 };
      if (!Object.hasOwn(targets, event.key)) return;
      event.preventDefault();
      adjust(targets[event.key]);
      persist();
    });
    handle.addEventListener("dblclick", () => { adjust(defaultSplit); persist(); });
  }

  function resetView() {
    selectedFile = undefined;
    tab = "subject";
    report = undefined;
    hintCount = 1;
    showingReview = false;
    commandText = "";
    persist();
    render();
  }

  function searchDetail(name) {
    if (Object.hasOwn(variations, name)) return variations[name].summary[language];
    const level = catalog.exercises[name].examLevel;
    const exam = catalog.examLevels.find(({ id }) => id === `exam-${level}`);
    const memberships = lists.flatMap(({ name: label, group }) => {
      const index = group.indexOf(name);
      return index < 0 ? [] : [`${label[language]}/ex${String(index).padStart(2, "0")}`];
    });
    if (exam) memberships.push(`${t("quickExamLevels")} · ${exam.name[language]}`);
    return memberships.join(" · ");
  }

  function paintSearch(input) {
    const results = container.querySelector("#quick-search-results");
    const matches = searchExercises(catalog, input.value);
    results.hidden = !input.value.trim();
    results.innerHTML = matches.length ? matches.slice(0, 12).map((name) => {
      const detail = searchDetail(name);
      return `<button type="button" data-quick-action="search" data-value="${escape(name)}">
        <strong>${escape(exerciseTitle(name))}</strong>${detail ? `<small>${escape(detail)}</small>` : ""}
      </button>`;
    }).join("") : `<p role="status">${t("quickSearchEmpty")}</p>`;
    if (matches.length > 12) results.insertAdjacentHTML("beforeend",
      `<p role="status">${t("quickSearchMore", { count: matches.length })}</p>`);
  }

  function chooseSearch(name) {
    if (!name || inExam() || busy) return;
    if (Object.hasOwn(variations, name)) {
      openVariation(name, "search");
      return;
    }
    if (!exerciseNames().includes(name)) {
      const level = catalog.exercises[name].examLevel;
      state.theme = level === null ? "" : `exam-${level}`;
      state.topic = "";
      state.difficulty = "";
    }
    choose(name);
    container.querySelector("#quick-exercise-choice").focus({ preventScroll: true });
  }

  function choose(name) {
    if (inExam()) {
      const exam = viewedExam();
      if (!canOpenExamExercise(exam, name)) {
        container.querySelector("#quick-exercise-choice").value = exam.current;
        return;
      }
      exam.current = name;
    } else {
      state.exercise = name;
      state.variation = null;
      state.startedAt = Date.now();
    }
    resetView();
  }

  function openVariation(name, source) {
    state.variation = name;
    state.variationReturn = source;
    state.startedAt = Date.now();
    resetView();
    container.querySelector("#quick-code").focus();
  }

  function continuePractice() {
    const afterPass = state.variationReturn === "next";
    const original = state.exercise;
    const following = afterPass ? nextExercise(exerciseNames(), original) : undefined;
    choose(following ?? original);
    container.querySelector(afterPass ? "#quick-code" : "#quick-search-input").focus();
  }

  function setMode(mode) {
    state.mode = mode;
    resetView();
    container.querySelector(`[data-quick-action="mode"][data-value="${mode}"]`).focus();
  }

  function changeMode(mode) {
    if (busy || (mode === "review" && !archivedExam)) return;
    if (mode === "exam" && (!state.exam || examFinished(state.exam))) {
      setupExam();
      return;
    }
    if (mode !== state.mode) setMode(mode);
  }

  function setupExam() {
    const scopes = catalog.exam.scopes;
    const controller = new AbortController();
    const dialog = confirmDialog(`<h2 id="modal-title">${t("examStart")}</h2>
      <p>${t("examScopeIntro")}</p>`, t("examBegin"), () => {
      if (!ready) return;
      state.exam = createExam(catalog.exercises, catalog.exam, dialog.querySelector("#exam-scope").value);
      setMode("exam");
    }, `<label class="quick-theme">${t("examScope")}
      <select id="exam-scope" required autofocus>
        <option value="" selected disabled>${t("examChooseScope")}</option>
        ${scopes.map(({ id }) => `<option value="${escape(id)}">${escape(scopeName(id))}</option>`).join("")}
      </select>
    </label>
    <div id="exam-compiler-status" role="status" aria-live="polite"></div>
    <button type="button" class="btn-line" id="exam-compiler-retry" hidden>${t("compilerRetry")}</button>`);
    const start = dialog.querySelector('button[value="confirm"]');
    const status = dialog.querySelector("#exam-compiler-status");
    const retry = dialog.querySelector("#exam-compiler-retry");
    let ready = false;
    const prepare = async () => {
      start.disabled = true;
      retry.hidden = true;
      const progress = (key, download) => {
        status.innerHTML = reportMarkup({ tone: "neutral", title: t(key, download), download });
      };
      const result = await prepareCompiler(progress, controller.signal);
      if (controller.signal.aborted) return;
      ready = result.kind === "prepared";
      start.disabled = !ready;
      if (ready) status.textContent = t("compilerReady");
      else {
        const { title, message } = describe(result, null, t, language);
        status.innerHTML = reportMarkup({ tone: "error", title, message });
        retry.hidden = false;
      }
    };
    retry.addEventListener("click", prepare);
    dialog.addEventListener("close", () => controller.abort(), { once: true });
    prepare();
  }

  function confirmDialog(content, label, action, fields = "") {
    const dialog = showDialog(`<div class="dialog-content">
      <div data-select-all>${content}</div>
      <form method="dialog">
        ${fields}
        <div class="dialog-buttons">
          <button type="submit" value="cancel" class="btn-line" formnovalidate>${t("quickCancel")}</button>
          <button type="submit" value="confirm">${label}</button>
        </div>
      </form>
    </div>`);
    dialog.addEventListener("close", () => {
      if (dialog.returnValue === "confirm") action(dialog);
    }, { once: true });
    return dialog;
  }

  function endExam() {
    if (!state.exam || examFinished(state.exam)) return;
    confirmDialog(`<h2 id="modal-title">${t("examEnd")}</h2><p>${t("examEndBody")}</p>`, t("examEnd"), () => {
      if (!examFinished(state.exam)) state.exam.endedAt = Date.now();
      persist();
      render();
      container.querySelector("#quick-exercise-choice").focus();
    });
  }

  function showTab(name, focus = false) {
    tab = name;
    for (const button of container.querySelectorAll('[role="tab"]')) {
      const active = button.dataset.value === name;
      button.setAttribute("aria-selected", String(active));
      button.tabIndex = active ? 0 : -1;
      container.querySelector(`#${button.getAttribute("aria-controls")}`).hidden = !active;
      if (active && focus) button.focus();
    }
  }

  function jumpToError() {
    const { file, line, column } = report?.location ?? {};
    if (!fileList().includes(file)) return;
    if (file !== selectedFile) {
      selectedFile = file;
      render();
    }
    const editor = container.querySelector("#quick-code");
    const lines = editor.value.split("\n");
    const start = lines.slice(0, line - 1).reduce((offset, text) => offset + text.length + 1, 0);
    const position = start + Math.min(column - 1, lines[line - 1]?.length ?? 0);
    editor.focus();
    editor.setSelectionRange(position, position);
    const lineHeight = Number.parseFloat(getComputedStyle(editor).lineHeight);
    let top = (line - 1) * lineHeight;
    if (editor.wrap === "soft") {
      const gutter = container.querySelector("#quick-gutter");
      const sourceLine = gutter.children[line - 1];
      if (sourceLine) {
        const text = sourceLine.lastChild;
        let rect = sourceLine.getBoundingClientRect();
        if (text.nodeType === Node.TEXT_NODE) {
          const caret = document.createRange();
          caret.setStart(text, position - start);
          rect = caret.getBoundingClientRect();
        }
        top = rect.top - gutter.getBoundingClientRect().top + gutter.scrollTop;
      }
    }
    editor.scrollTop = Math.max(0, top - editor.clientHeight / 2);
    updateGutter();
    if (editor.wrap === "soft") editor.scrollIntoView({ block: "center" });
  }

  function updateReport(tone, title, message = "", location = null, terminalMessage) {
    report = { tone, title, message, location, terminalMessage };
    paintReport();
    updateGutter();
  }

  function resultReport(result, current, command, guidance) {
    const text = result.kind === "checked"
      ? { pass: true, title: t("quickCompiled"), message: result.file }
      : describe(result, current, t, language, { guidance });
    return {
      tone: text.pass ? "success" : "error",
      title: text.title,
      message: `$ ${command}\n${text.message}`,
      trace: formatTrace(result, current, command, text, t),
      location: sourceLocation(result.raw),
      hints: text.hints,
      terminalMessage: result.kind === "compile" && result.raw ? result.raw.trim().slice(0, 3500) : undefined,
    };
  }

  async function run(file) {
    if (busy) return;
    const viewed = inExam() ? viewedExam() : null;
    if (viewed && (examFinished(viewed) || (!file && pendingExercise(viewed) !== viewed.current))) return;
    const exam = file ? null : viewed;
    const current = exercise();
    const sources = Object.fromEntries(current.files.map((name) => [name, codeFor(name)]));
    const command = file ? compileCommand(file) : "grademe";
    const progress = (key, download) => {
      report = { tone: "neutral", title: t(key, download), message: `$ ${command}`, download };
      paintReport();
    };
    if (exam) timedValidation = new AbortController();
    busy = true;
    render();
    try {
      const result = file
        ? await checkCompilation(current, sources, file, catalog.limits, progress)
        : await grade(current, sources, catalog.limits, progress, timedValidation?.signal);
      if (exam && examFinished(exam) === "expired") {
        showTab("trace");
        return;
      }
      if (exam) {
        exam.reports[current.name] = resultReport(result, current, command, true);
        if (result.kind === "pass") approveExamExercise(exam, current.name);
        persist();
      }
      report = resultReport(result, current, command, canReview());
      if (["prepareError", "prepareTimeout"].includes(result.kind)) {
        report.retryCompiler = { file };
      }
      if (!viewed && (!file || report.hints?.length || practiceResult()?.compileOnly)) {
        state.practiceResults[current.name] = {
          passed: file ? Boolean(practiceResult()?.passed) : result.kind === "pass",
          hints: report.hints,
          compileOnly: Boolean(file),
        };
        hintCount = 1;
        persist();
      }
      paintReport();
      updateGutter();
      showTab("trace");
    } catch {
      updateReport("error", t("internal"));
      showTab("trace");
    } finally {
      timedValidation = undefined;
      busy = false;
      render();
      if (mobileLayout.matches) {
        const output = container.querySelector("#quick-output");
        output.tabIndex = -1;
        output.focus({ preventScroll: true });
        output.scrollIntoView({ block: "nearest" });
      }
    }
  }

  function execute() {
    const [name, ...args] = commandText.trim().split(/\s+/);
    commandText = "";
    container.querySelector("#quick-command-input").value = "";
    if (!name || busy) return;
    if (name === "grademe" && args.length === 0) return run();
    if (name === "trace" && args.length === 0) return showTab("trace", true);
    if (name === "help" && args.length === 0) return updateReport("neutral", t("quickTerminal"), t("quickHelp"));
    if (name === "cc" || name === "clang") {
      const files = args.filter((arg) => !flags.includes(arg));
      if (files.length <= 1 && (!files.length || exercise().files.includes(files[0]))) {
        return run(files[0] || compileFile());
      }
      return updateReport("error", t("quickCommandError"), `cc ${compileFile()}`);
    }
    const message = name === "gdb" ? t("quickGdb") : t("quickHelp");
    updateReport("error", t("unknown"), message);
  }

  function solution() {
    if (!canReview()) return;
    const files = Object.entries(solutionFor(currentName()));
    showDialog(`<div class="dialog-content quick-solution">
      <h2 id="modal-title">${t("quickSolution")}</h2>
      ${files.map(([file, text], index) => `
        <h3 id="quick-solution-file-${index}">${escape(file)}</h3>
        <pre tabindex="0" aria-labelledby="quick-solution-file-${index}" data-select-all><code>${escape(text)}</code></pre>
      `).join("")}
      <form class="dialog-buttons" method="dialog"><button type="submit">${t("quickClose")}</button></form>
    </div>`);
  }

  function hint(fromError = false) {
    if (!canReview()) return;
    const current = exercise();
    const steps = current.hints[language].map((text, i) => ({
      title: t("quickHintStep", { number: i + 1, total: current.hints[language].length }),
      text, details: current.hintDetails[language][i], diagnostic: false,
    }));
    const error = !inExam() && practiceResult()?.hints;
    if (error?.length) steps.unshift({ title: t("quickErrorHint"), text: error.join("\n"), details: [], diagnostic: true });
    if (fromError) hintCount = 1;
    const dialog = showDialog(`<div class="dialog-content">
      <h2 id="modal-title" tabindex="-1"></h2>
      <div data-select-all>
        <p id="quick-hint-text"></p>
        <section id="quick-characteristics" aria-labelledby="quick-characteristics-title">
          <h3 id="quick-characteristics-title">${t("quickExerciseCharacteristics")}</h3>
          <ul></ul>
        </section>
      </div>
      <form class="dialog-buttons" method="dialog">
        <button type="button" class="btn-line" id="quick-previous-hint">${t("quickPreviousHint")}</button>
        <button type="button" class="btn-line" id="quick-next-hint">${t("quickNextHint")}</button>
        <button type="submit">${t("quickClose")}</button>
      </form>
    </div>`);
    const title = dialog.querySelector("#modal-title");
    const section = dialog.querySelector("#quick-characteristics");
    const previous = dialog.querySelector("#quick-previous-hint");
    const next = dialog.querySelector("#quick-next-hint");

    function showHintPage() {
      const page = steps[hintCount - 1];
      title.textContent = page.title;
      const message = dialog.querySelector("#quick-hint-text");
      message.textContent = page.text;
      message.classList.toggle("quick-error-hint", page.diagnostic);
      section.hidden = page.details.length === 0;
      section.querySelector("ul").replaceChildren(...page.details.map((detail) => {
        const item = document.createElement("li");
        item.textContent = detail;
        return item;
      }));
      previous.hidden = hintCount === 1;
      next.hidden = hintCount === steps.length;
      title.focus();
    }

    previous.addEventListener("click", () => {
      hintCount -= 1;
      showHintPage();
    });
    next.addEventListener("click", () => {
      hintCount += 1;
      showHintPage();
    });
    showHintPage();
  }

  function resetAll() {
    confirmDialog(`<h2 id="modal-title">${t("quickResetTitle")}</h2>
      <p>${t("quickResetBody")}</p>`, t("quickResetConfirm"), () => {
      state.theme = "";
      state.topic = "";
      state.difficulty = "";
      state.mode = "practice";
      state.exam = null;
      archivedExam = null;
      archiveSaved = false;
      saveReview(null);
      state.drafts = {};
      state.practiceResults = {};
      state.variation = null;
      state.split = defaultSplit;
      state.exercise = firstExercise(all, currentName());
      state.startedAt = Date.now();
      report = undefined;
      selectedFile = undefined;
      commandText = "";
      resetView();
    });
  }

  function onClick(event) {
    const results = container.querySelector("#quick-search-results");
    if (results && !event.target.closest("#quick-search")) results.hidden = true;
    const button = event.target.closest("[data-quick-action]");
    if (!button) return;
    const { quickAction: action, value } = button.dataset;
    if (action === "mode") changeMode(value);
    else if (action === "search") chooseSearch(value);
    else if (action === "end-exam") endExam();
    else if (action === "tab") showTab(value);
    else if (action === "error") jumpToError();
    else if (action === "reset") resetAll();
    else if (action === "variation") {
      const variant = availableVariation();
      if (!busy && variant) openVariation(variant.name, "next");
    } else if (action === "continue-practice") {
      if (!busy && !inExam() && state.variation) continuePractice();
    } else if (action === "skip" || action === "next") {
      const next = advanceTarget(action);
      if (busy || !next) return;
      choose(next);
      container.querySelector("#quick-code").focus();
    } else if (action === "file") {
      selectedFile = value;
      render();
      container.querySelector("#quick-code").focus();
    } else if (action === "grade") run();
    else if (action === "compile") run(compileFile());
    else if (action === "retry-compiler" && report?.retryCompiler) run(report.retryCompiler.file);
    else if (action === "solution") solution();
    else if (action === "hint") hint();
    else if (action === "error-hint") hint(true);
  }

  function onInput(event) {
    if (event.target.id === "quick-search-input") return paintSearch(event.target);
    if (event.target.id === "quick-command-input") commandText = event.target.value;
    if (event.target.id !== "quick-code" || event.target.readOnly) return;
    (drafts()[currentName()] ??= {})[selectedFile] = event.target.value;
    if (!inExam() && practiceResult()?.passed) {
      practiceResult().passed = false;
      paintAdvance();
    }
    persist();
    if (report) {
      report = undefined;
      paintReport();
    }
    updateGutter();
  }

  function onKeydown(event) {
    if (event.key === "Escape" && event.target.closest("#quick-search")) {
      container.querySelector("#quick-search-results").hidden = true;
      container.querySelector("#quick-search-input").focus();
    }
    if (event.key === "ArrowDown" && event.target.id === "quick-search-input") {
      paintSearch(event.target);
      const first = container.querySelector("#quick-search-results button");
      if (first) {
        event.preventDefault();
        first.focus();
      }
    }
    if (event.target.id === "quick-code") {
      if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
        event.preventDefault();
        run();
      } else if (event.key === "Tab" && !event.target.readOnly && !event.isComposing &&
          !event.shiftKey && !event.ctrlKey && !event.metaKey && !event.altKey) {
        event.preventDefault();
        indentCode(event.target);
      }
    }
    if (event.target.getAttribute("role") === "tab" && ["ArrowLeft", "ArrowRight", "Home", "End"].includes(event.key)) {
      event.preventDefault();
      const target = event.key === "Home" ? "subject" : event.key === "End" ? "trace" : tab === "subject" ? "trace" : "subject";
      showTab(target, true);
    }
  }

  return {
    updateClock,
    mount(element, locale) {
      container = element;
      language = locale;
      persist();
      render();
      mobileLayout.addEventListener("change", configureLayout);
      container.addEventListener("click", onClick);
      container.addEventListener("input", onInput);
      container.addEventListener("keydown", onKeydown);
      container.addEventListener("scroll", (event) => {
        if (event.target.id === "quick-code") {
          container.querySelector("#quick-gutter").scrollTop = event.target.scrollTop;
        }
      }, true);
      container.addEventListener("change", (event) => {
        const { id, value } = event.target;
        if (id === "quick-exercise-choice") choose(value);
        else {
          const filter = { "quick-theme": "theme", "quick-topic": "topic", "quick-difficulty": "difficulty" }[id];
          if (!filter) return;
          state[filter] = value;
          if (!filteredGroup(state.theme, state.topic).length) state.topic = "";
          if (!filteredGroup(state.theme, state.topic, state.difficulty).length) state.difficulty = "";
          const matches = exerciseNames();
          const current = currentName();
          const next = filter === "theme"
            ? (currentList() || state.theme.startsWith("exam-")) ? matches[0] : matches.find((name) => name !== current) ?? current
            : pickRandom(matches, current);
          if (next !== current) choose(next);
          else {
            persist();
            render();
          }
        }
        container.querySelector(`#${id}`).focus({ preventScroll: true });
      });
      container.addEventListener("submit", (event) => {
        event.preventDefault();
        event.stopPropagation();
        if (event.target.id === "quick-search") {
          chooseSearch(searchExercises(catalog, container.querySelector("#quick-search-input").value)[0]);
        } else if (event.target.id === "quick-command") execute();
      });
    },
  };
}
