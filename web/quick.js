import { sourceLocation } from "./compile-c.js";
import { checkCompilation, grade } from "./grader.js";
import { translate } from "./i18n.js";
import { approveExamExercise, createExam, examFinished, migrateDrafts, nextExercise, remaining, restoreExam, sessionToSave } from "./state.js";
import { describe } from "./trace.js";

const flags = ["-Wall", "-Wextra", "-Werror", "-c"];
const defaultSplit = 28;
const clampSplit = (value) => Math.max(0, Math.min(100, Math.round(value)));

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
  const include = attachment ? `#include "${attachment}"\n\n` : "";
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

export function createQuickPractice(catalog, { saved, save, escape, showDialog }) {
  const solutionFor = (name) => catalog.exercises[name]?.solution;
  const all = [...new Set([...catalog.introductory, ...catalog.modules.flatMap((module) => module.group)])]
    .filter((name) => solutionFor(name));
  const contexts = catalog.contexts;
  const themes = new Map([["", all], ...[...contexts, ...catalog.modules].map(({ id, group }) => [id, group])]);
  const topics = new Map(catalog.topics.map(({ id, group }) => [id, new Set(group)]));
  const difficulties = ["easy", "medium", "hard"];
  const filteredGroup = (themeId, topicId, diff) => themes.get(themeId).filter((name) =>
    (!topicId || topics.get(topicId)?.has(name)) && (!diff || catalog.exercises[name].difficulty === diff));
  const theme = themes.has(saved?.theme) ? saved.theme : "";
  const topic = filteredGroup(theme, saved?.topic).length ? saved?.topic ?? "" : "";
  const difficulty = difficulties.includes(saved?.difficulty) && filteredGroup(theme, topic, saved.difficulty).length
    ? saved.difficulty : "";
  const pool = filteredGroup(theme, topic, difficulty);
  const renamed = catalog.renamedExercises;
  const lastExercise = renamed[saved?.exercise] ?? saved?.exercise;
  const initial = pool.includes(lastExercise) ? lastExercise : theme.startsWith("context-") ? pool[0] : pickRandom(pool);
  const restored = restoreExam(saved?.exam, all, renamed);
  const exam = restored && !examFinished(restored) ? restored : null;
  const state = {
    theme, topic, difficulty, exercise: initial,
    drafts: migrateDrafts(saved?.drafts, renamed),
    mode: saved?.mode === "exam" && exam ? "exam" : "practice",
    exam,
    split: Number.isFinite(saved?.split) ? clampSplit(saved.split) : defaultSplit,
    startedAt: initial === lastExercise && Number.isFinite(saved?.startedAt) ? saved.startedAt : Date.now(),
  };
  let container;
  let language;
  let selectedFile;
  let tab = "subject";
  let report;
  let practicePassed = false;
  let busy = false;
  let timedValidation;
  let commandText = "";
  let examStorageCleared = false;
  let showingReview = false;
  let hintCount = 1;
  const examResults = new Map();
  const t = (key, vars) => translate(language, key, vars);
  const inExam = () => state.mode === "exam";
  const canReview = () => !inExam() || Boolean(examFinished(state.exam));
  const endLabel = (end) => t({ complete: "examComplete", expired: "examExpired", ended: "examEnded" }[end]);
  const currentName = () => inExam() ? state.exam.current : state.exercise;
  const exercise = () => catalog.exercises[currentName()];
  const exerciseTitle = (name) => catalog.exercises[name].title?.[language] ?? name;
  const drafts = () => inExam() ? state.exam.drafts : state.drafts;
  const exerciseNames = () => inExam() ? state.exam.queue : filteredGroup(state.theme, state.topic, state.difficulty);
  const diffLabel = (level) => t(level === "easy" ? "diffEasy" : level === "hard" ? "diffHard" : "diffMedium");
  const fileList = () => [...exercise().files, ...(exercise().attachment ? [exercise().attachment[0]] : [])];
  const codeFor = (file) => drafts()[currentName()]?.[file] ?? starterCode(exercise(), file, t("quickBody"));
  const compileFile = () => exercise().files.includes(selectedFile) && /\.[ch]$/.test(selectedFile)
    ? selectedFile : (exercise().files.find((file) => file.endsWith(".c")) ?? exercise().files[0]);
  const compileCommand = (file = compileFile()) => `cc ${flags.join(" ")} ${file}`;

  function persist() {
    const snapshot = sessionToSave(state);
    examStorageCleared = snapshot !== state;
    save(snapshot);
  }

  const scopeName = (id) => {
    const topic = catalog.modules.find((module) => module.id === id);
    return topic ? t("examUpTo", { topic: topic.name[language] }) : t("examAll");
  };

  function advanceTarget(action) {
    const excluded = action === "next" && inExam() ? state.exam.approved : [];
    return nextExercise(exerciseNames(), currentName(), excluded);
  }

  function paintAdvance() {
    const button = container.querySelector("[data-quick-advance]");
    const approved = inExam() ? state.exam.approved.includes(currentName()) : practicePassed;
    const action = approved ? "next" : "skip";
    button.dataset.quickAction = action;
    button.textContent = t(approved ? "quickNext" : "quickSkip");
    button.hidden = !advanceTarget(action);
  }

  function updateClock() {
    const clock = container?.querySelector("#quick-clock");
    if (!clock) return;
    const now = Date.now();
    const exam = state.exam;
    const end = exam && examFinished(exam, now);
    if (end && !examStorageCleared) persist();
    if (!inExam()) {
      clock.textContent = formatClock(Math.max(0, Math.floor((now - state.startedAt) / 1000)));
      if (end) container.querySelector('[data-quick-action="mode"][data-value="exam"]').textContent = t("examReview");
      return;
    }
    clock.textContent = formatClock(remaining(exam.deadline, exam.completedAt ?? exam.endedAt ?? now));
    const progress = container.querySelector("#exam-progress");
    const count = t("examProgress", { approved: exam.approved.length, total: exam.queue.length });
    const text = end ? `${endLabel(end)} · ${count} · ${t("examReview")}` : count;
    if (progress.textContent !== text) progress.textContent = text;
    container.querySelector('[data-quick-action="grade"]').disabled = busy || Boolean(end);
    const endButton = container.querySelector('[data-quick-action="end-exam"]');
    if (endButton) endButton.hidden = Boolean(end);
    for (const button of container.querySelectorAll('[data-quick-action="hint"], [data-quick-action="solution"]')) {
      button.hidden = !end;
    }
    if (end && !showingReview) {
      showingReview = true;
      container.querySelector("#quick-tab-subject").textContent = t("practiceSubject");
      container.querySelector("#quick-subject").textContent = exercise().practiceSubject[language];
      if (examResults.has(currentName())) {
        report = resultReport(examResults.get(currentName()), exercise(), "grademe", true);
        paintReport();
        updateGutter();
      }
    }
    if (end === "expired") timedValidation?.abort();
  }

  function updateGutter() {
    const editor = container.querySelector("#quick-code");
    const gutter = container.querySelector("#quick-gutter");
    const count = editor.value.split("\n").length;
    const errorLine = report?.location?.file === selectedFile ? report.location.line : null;
    gutter.innerHTML = Array.from({ length: count }, (_, index) => index + 1)
      .map((line) => line === errorLine ? `<mark>${line}</mark>` : line).join("\n");
    gutter.scrollTop = editor.scrollTop;
  }

  function reportMarkup(entry, detail = false) {
    if (!entry) return "";
    const { tone, title, location, download } = entry;
    const message = detail ? entry.message : entry.terminalMessage ?? entry.message;
    const mb = (bytes) => (bytes / 1_000_000).toLocaleString(language === "en" ? "en" : "pt-BR", {
      minimumFractionDigits: 1, maximumFractionDigits: 1,
    });
    return `<div class="quick-report" data-tone="${tone}">
      <strong>${escape(title)}</strong>
      ${download ? `<div class="quick-download">
        <progress aria-label="${escape(title)}" value="${download.loaded}" max="${download.total}"></progress>
        <span>${t("compilerProgress", { loaded: mb(download.loaded), total: mb(download.total) })}</span>
      </div>` : ""}
      ${location && fileList().includes(location.file) ? `<button type="button" class="quick-location" data-quick-action="error">
        ${escape(`${location.file}:${location.line}:${location.column}`)}
      </button>` : ""}
      ${message ? `<pre${detail ? ' class="quick-diagnostic"' : ""}>${escape(message)}</pre>` : ""}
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
    const exam = inExam() ? state.exam : null;
    const examEnd = state.exam && examFinished(state.exam);
    const activeExam = state.exam && !examEnd;
    const examAction = state.exam && !exam ? (examEnd ? "examReview" : "examResume") : "examStart";
    const inContext = state.theme.startsWith("context-");
    const options = (items, selected) => items.map(({ id, name }) =>
      `<option value="${escape(id)}"${id === selected ? " selected" : ""}>${escape(name[language])}</option>`).join("");
    container.innerHTML = `<section class="quick-workspace" aria-label="Mergulho C">
        <div class="quick-controls">
          <div class="quick-modes" role="group" aria-label="${t("mode")}">
            <button type="button" data-quick-action="mode" data-value="practice" aria-pressed="${!exam}"${disabled}>${t("practice")}</button>
            <button type="button" data-quick-action="mode" data-value="exam" aria-pressed="${Boolean(exam && activeExam)}"${disabled}>${t(examAction)}</button>
          </div>
          ${exam ? "" : `<label class="quick-theme">${t("quickPath")}
            <select id="quick-theme"${disabled}>
              <option value="">${t("quickAll")}</option>
              <optgroup label="${t("quickContexts")}">${options(contexts, state.theme)}</optgroup>
              <optgroup label="${t("quickThemes")}">${options(catalog.modules, state.theme)}</optgroup>
            </select>
          </label>
          <label class="quick-theme">${t("quickTopic")}
            <select id="quick-topic"${disabled}>
              <option value="">${t("quickAllTopics")}</option>
              ${options(catalog.topics.filter(({ id }) => filteredGroup(state.theme, id).length), state.topic)}
            </select>
          </label>
          <label class="quick-theme">${t("quickDifficulty")}
            <select id="quick-difficulty"${disabled}>
              <option value="">${t("quickAllDifficulties")}</option>
              ${difficulties.filter((level) => filteredGroup(state.theme, state.topic, level).length).map((level) =>
                `<option value="${level}"${level === state.difficulty ? " selected" : ""}>${escape(diffLabel(level))}</option>`).join("")}
            </select>
          </label>`}
          <label class="quick-theme">${t("quickExercise")}
            <select id="quick-exercise-choice" title="${escape(exerciseTitle(currentName()))}"${disabled}>
              ${exerciseNames().map((name, i) => `<option value="${escape(name)}"${name === currentName() ? " selected" : ""}>
                ${exam ? `${i + 1}/${exam.queue.length} · ` : inContext ? `${i + 1}. ` : ""}${escape(exerciseTitle(name))} · ${escape(diffLabel(catalog.exercises[name]?.difficulty))}${exam?.approved.includes(name) ? " ✓" : ""}</option>`).join("")}
            </select>
          </label>
          <div class="quick-timer"><span>${t(exam ? "examTime" : "quickElapsed")}</span><strong id="quick-clock" role="timer"></strong></div>
          ${exam ? `<span class="quick-theme">${escape(scopeName(exam.scope))}</span>
            <span id="exam-progress" role="status"></span>
            ${activeExam ? `<button type="button" class="btn-line" data-quick-action="end-exam"${disabled}>${t("examEnd")}</button>` : ""}` : ""}
          <label class="quick-width" for="quick-width">${t("quickResize")}
            <input id="quick-width" type="range" min="0" max="100" value="${state.split}" aria-controls="quick-editor">
          </label>
          <button type="button" class="btn-line quick-reset" data-quick-action="reset"${disabled}>${t("quickReset")}</button>
        </div>
      <div class="quick-grid" style="--quick-split: ${state.split / 100}">
        <section class="quick-reference" aria-label="${t("quickReference")}">
          <div class="quick-tabs" role="tablist" aria-label="${t("quickReference")}">
            ${[["subject", t(canReview() ? "practiceSubject" : "subject")], ["trace", t("trace")]].map(([name, label]) =>
              `<button type="button" id="quick-tab-${name}" role="tab" aria-selected="${tab === name}" tabindex="${tab === name ? 0 : -1}"
                aria-controls="quick-${name}" data-quick-action="tab" data-value="${name}">${label}</button>`).join("")}
          </div>
          <pre class="subject" id="quick-subject" role="tabpanel" aria-labelledby="quick-tab-subject"${tab === "subject" ? "" : " hidden"}>${escape(exercise()[canReview() ? "practiceSubject" : "subject"][language])}</pre>
          <div id="quick-trace" role="tabpanel" aria-labelledby="quick-tab-trace"${tab === "trace" ? "" : " hidden"}></div>
        </section>
        <section class="terminal quick-terminal" aria-labelledby="quick-terminal-title">
          <header><h2 id="quick-terminal-title">${t("quickTerminal")}</h2>
            <button type="button" class="btn-quiet" data-quick-action="compile"${disabled}>${t("quickCompile")}</button>
          </header>
          <code class="quick-invocation">${escape(compileCommand())}</code>
          <div class="quick-output" id="quick-output" role="status" aria-live="polite"></div>
          <form class="command" id="quick-command">
            <label aria-hidden="true" for="quick-command-input">$</label>
            <input id="quick-command-input" name="command" aria-label="${t("command")}" placeholder="cc · grademe · help" autocomplete="off" spellcheck="false"${disabled}>
            <button type="submit"${disabled}>${t("run")}</button>
          </form>
        </section>
        <div class="quick-divider" role="separator" tabindex="0" aria-orientation="vertical"
          aria-controls="quick-editor" aria-label="${t("quickResize")}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${state.split}"></div>
        <section class="quick-editor" id="quick-editor" aria-labelledby="quick-editor-title">
          <div class="quick-editor-head">
            <h2 id="quick-editor-title">${t("quickEditor")}</h2>
            <div class="quick-actions">
              <button type="button" class="btn-line" data-quick-action="hint"${canReview() ? "" : " hidden"}${disabled}>${t("quickHint")}</button>
              <button type="button" class="btn-line" data-quick-action="solution"${canReview() ? "" : " hidden"}${disabled}>${t("quickSolution")}</button>
              <button type="button" class="btn-line" data-quick-advance${disabled}></button>
              <button type="button" data-quick-action="grade"${disabled}>${t("quickValidate")}</button>
            </div>
          </div>
          <p class="quick-instructions">${t("quickPaste")}</p>
          <div class="quick-files" aria-label="${t("editor")}">
            ${files.length === 1 ? `<code>${escape(selectedFile)}</code>` : files.map((file) =>
              `<button type="button" aria-pressed="${file === selectedFile}" data-quick-action="file" data-value="${escape(file)}"${disabled}>${escape(file)}</button>`).join("")}
            <span class="quick-diff" data-difficulty="${escape(exercise().difficulty || "medium")}">${escape(diffLabel(exercise().difficulty))}</span>
            <span class="quick-kind">${t(exercise().prototype ? "quickKindFunction" : exercise().files.every((file) => file.endsWith(".h")) ? "quickKindHeader" : "quickKindProgram")}</span>
          </div>
          <div class="quick-code-frame">
            <pre id="quick-gutter" aria-hidden="true"></pre>
            <textarea id="quick-code" aria-label="${escape(selectedFile)}" wrap="off" spellcheck="false"
              ${readOnly || busy ? "readonly" : ""}>${"\n" + escape(codeFor(selectedFile))}</textarea>
          </div>
        </section>
      </div>
    </section>`;
    container.querySelector("#quick-command-input").value = commandText;
    updateClock();
    updateGutter();
    paintReport();
    paintAdvance();
    bindDivider();
  }

  function bindDivider() {
    const handle = container.querySelector(".quick-divider");
    const slider = container.querySelector("#quick-width");
    const grid = handle.parentElement;
    let drag;
    const adjust = (value) => {
      state.split = clampSplit(value);
      grid.style.setProperty("--quick-split", state.split / 100);
      handle.setAttribute("aria-valuenow", state.split);
      slider.value = state.split;
    };
    slider.addEventListener("input", () => adjust(slider.value));
    slider.addEventListener("change", persist);
    handle.addEventListener("pointerdown", (event) => {
      if (!event.isPrimary || event.button !== 0) return;
      const style = getComputedStyle(grid);
      const length = (property) => Number.parseFloat(style.getPropertyValue(property));
      const panels = length("--reference-min") + length("--terminal-min") + length("--editor-min");
      const gutters = length("--divider-width") + length("--panel-gap") * length("--panel-gaps");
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
    practicePassed = false;
    commandText = "";
    persist();
    render();
  }

  function choose(name) {
    if (inExam()) state.exam.current = name;
    else {
      state.exercise = name;
      state.startedAt = Date.now();
    }
    resetView();
  }

  function setMode(mode) {
    state.mode = mode;
    resetView();
    container.querySelector(`[data-quick-action="mode"][data-value="${mode}"]`).focus();
  }

  function changeMode(mode) {
    if (busy) return;
    const finished = state.exam && examFinished(state.exam);
    if (mode === "exam" && (!state.exam || (inExam() && finished))) {
      const scopes = catalog.exam.scopes;
      confirmDialog(`<h2 id="modal-title">${t("examStart")}</h2>
        <p>${t("examScopeIntro")}</p>`, t("examBegin"), (dialog) => {
        examResults.clear();
        state.exam = createExam(catalog.exercises, catalog.exam, dialog.querySelector("#exam-scope").value);
        setMode("exam");
      }, `<label class="quick-theme">${t("examScope")}
        <select id="exam-scope" required autofocus>
          <option value="" selected disabled>${t("examChooseScope")}</option>
          ${scopes.map(({ id }) => `<option value="${escape(id)}">${escape(scopeName(id))}</option>`).join("")}
        </select>
      </label>`);
      return;
    }
    if (mode === state.mode) return;
    if (mode === "practice" && finished) {
      state.exam = null;
      examResults.clear();
    }
    setMode(mode);
  }

  function confirmDialog(content, label, action, fields = "") {
    const dialog = showDialog(`<div class="dialog-content">
      ${content}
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
    editor.scrollTop = Math.max(0, (line - 1) * lineHeight - editor.clientHeight / 2);
    updateGutter();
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
      location: sourceLocation(result.raw),
      terminalMessage: result.kind === "compile" && result.raw ? result.raw.trim().slice(0, 3500) : undefined,
    };
  }

  async function run(file) {
    if (busy) return;
    const exam = !file && inExam() ? state.exam : null;
    const end = exam && examFinished(exam);
    if (end) return;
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
        if (!examResults.has(currentName())) updateReport("neutral", t("examExpired"));
        showTab("trace");
        return;
      }
      if (exam && result.kind === "pass" && approveExamExercise(exam, current.name)) persist();
      if (exam) examResults.set(current.name, result);
      if (!file && !exam) practicePassed = result.kind === "pass";
      report = resultReport(result, current, command, canReview());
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
      return updateReport("error", t("quickCommandError"), compileCommand());
    }
    const message = name === "gdb" ? t("quickGdb") : t("quickHelp");
    updateReport("error", t("unknown"), message);
  }

  function solution() {
    if (!canReview()) return;
    const files = Object.entries(solutionFor(currentName()));
    showDialog(`<div class="dialog-content quick-solution">
      <h2 id="modal-title">${t("quickSolution")}</h2>
      ${files.map(([file, text]) => `<h3>${escape(file)}</h3><pre>${escape(text)}</pre>`).join("")}
      <form class="dialog-buttons" method="dialog"><button type="submit">${t("quickClose")}</button></form>
    </div>`);
  }

  function hint() {
    if (!canReview()) return;
    const hints = exercise().hints[language];
    const dialog = showDialog(`<div class="dialog-content">
      <h2 id="modal-title">${t("quickHintStep", { number: hintCount, total: hints.length })}</h2>
      <ol id="quick-hints" aria-live="polite">${hints.slice(0, hintCount).map((item) => `<li>${escape(item)}</li>`).join("")}</ol>
      <form class="dialog-buttons" method="dialog">
        <button type="button" class="btn-line" id="quick-next-hint"${hintCount < hints.length ? "" : " hidden"}>${t("quickNextHint")}</button>
        <button type="submit" id="quick-close-hint">${t("quickClose")}</button>
      </form>
    </div>`);
    dialog.querySelector("#quick-next-hint").addEventListener("click", (event) => {
      const item = document.createElement("li");
      item.textContent = hints[hintCount++];
      dialog.querySelector("#quick-hints").append(item);
      dialog.querySelector("#modal-title").textContent = t("quickHintStep", { number: hintCount, total: hints.length });
      if (hintCount >= hints.length) {
        event.currentTarget.hidden = true;
        dialog.querySelector("#quick-close-hint").focus();
      }
    });
  }

  function resetAll() {
    confirmDialog(`<h2 id="modal-title">${t("quickResetTitle")}</h2>
      <p>${t("quickResetBody")}</p>`, t("quickResetConfirm"), () => {
      state.theme = "";
      state.topic = "";
      state.difficulty = "";
      state.mode = "practice";
      state.exam = null;
      examResults.clear();
      state.drafts = {};
      state.split = defaultSplit;
      state.exercise = pickRandom(all, currentName());
      state.startedAt = Date.now();
      report = undefined;
      practicePassed = false;
      selectedFile = undefined;
      commandText = "";
      resetView();
    });
  }

  function onClick(event) {
    const button = event.target.closest("[data-quick-action]");
    if (!button) return;
    const { quickAction: action, value } = button.dataset;
    if (action === "mode") changeMode(value);
    else if (action === "end-exam") endExam();
    else if (action === "tab") showTab(value);
    else if (action === "error") jumpToError();
    else if (action === "reset") resetAll();
    else if (action === "skip" || action === "next") {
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
    else if (action === "solution") solution();
    else if (action === "hint") hint();
  }

  function onInput(event) {
    if (event.target.id === "quick-command-input") commandText = event.target.value;
    if (event.target.id !== "quick-code" || event.target.readOnly) return;
    (drafts()[currentName()] ??= {})[selectedFile] = event.target.value;
    persist();
    if (!inExam() && practicePassed) {
      practicePassed = false;
      paintAdvance();
    }
    if (report) {
      report = undefined;
      paintReport();
    }
    updateGutter();
  }

  function onKeydown(event) {
    if (event.target.id === "quick-code" && (event.ctrlKey || event.metaKey) && event.key === "Enter") {
      event.preventDefault();
      run();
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
          if (filter === "theme" || !matches.includes(currentName())) choose(matches[0]);
          else {
            persist();
            render();
          }
        }
        container.querySelector(`#${id}`).focus();
      });
      container.addEventListener("submit", (event) => {
        event.preventDefault();
        event.stopPropagation();
        execute();
      });
    },
  };
}
