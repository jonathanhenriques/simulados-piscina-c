import { zipSync, strToU8 } from "fflate";
import { grade, validFilename } from "./grader.js";
import { translate } from "./i18n.js";
import { applyGrade, choosePath, chooseReplacement, createSession, remaining, restoreSession } from "./state.js";
import { describe } from "./trace.js";

const app = document.querySelector("#app");
const modal = document.querySelector("#dialog");
const root = document.documentElement;
const dark = matchMedia("(prefers-color-scheme: dark)");
const SESSION = "piscina-c-session-v1";
const PREFERENCES = "piscina-c-preferences-v1";
const REPO = "https://github.com/jonathanhenriques/simulados-piscina-c#linux";

const escape = (value) => String(value ?? "").replace(/[&<>"']/g,
  (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[character]);
const get = (key) => {
  try { return JSON.parse(localStorage.getItem(key)); }
  catch { return null; }
};
let catalog;
let prefs = { language: "pt" };
let session;
let completed;
let screen = { kind: "home" };
let selectedFile;
let workspace = "subjects";
let status = "";
let feedback;
let pendingLogin;
let signedIn = false;
let busy = false;
let grading;
let storageFailed = false;
let offerAfterGrade = false;
let installer;
const t = (name, fields) => translate(prefs.language, name, fields);

function persist(key, data) {
  try {
    if (data == null) localStorage.removeItem(key);
    else localStorage.setItem(key, JSON.stringify(data));
    return true;
  } catch {
    if (key === SESSION && !storageFailed) {
      storageFailed = true;
      const indicator = document.querySelector("#storage");
      if (indicator) { indicator.hidden = false; indicator.textContent = t("storageError"); }
    }
    return false;
  }
}

function appearance() {
  root.lang = prefs.language === "en" ? "en" : "pt-BR";
  root.dataset.theme = prefs.theme === "system" ? (dark.matches ? "dark" : "light") : prefs.theme;
  root.dataset.size = prefs.textSize;
}

function button(action, label, value = "", type = "", disabled = false) {
  return `<button type="button" data-action="${action}" data-value="${escape(value)}" class="${type}"${disabled ? " disabled" : ""}>${escape(label)}</button>`;
}
const back = () => button("back", t("back"), "", "btn-line");

function chrome(content) {
  return `<div class="shell">
    <header class="header"><div class="wrap">
      <a class="brand" href="./" data-action="home"><span class="brand-mark" aria-hidden="true">C</span>Piscina C</a>
      <nav aria-label="${t("home")}">
        ${button("install", t("install"), "", "btn-quiet")}
        ${button("settings", t("settings"), "", "btn-line")}
      </nav>
    </div></header>
    <main class="wrap"><p class="notice" id="storage" role="status"${storageFailed ? "" : " hidden"}>${t("storageError")}</p>${content}</main>
    <footer class="footer"><div class="wrap"><span>${t("created")}</span><span><a href="${REPO}">${t("linux")}</a> · <a href="./licenses/index.html">${t("licenses")}</a></span></div></footer>
  </div>`;
}

function menu() {
  const cards = [
    ["{}", "modules", "modulesInfo", "chooseModules", "modules"],
    ["7d", "weekly", "weeklyInfo", "chooseWeekly", "weeks"],
    ["C", "final", "finalInfo", "chooseFinal", "profile", "final"],
  ];
  return `${session ? `<div class="resume"><strong>${t("active")} · ${escape(titleOf(session))}</strong>${button("resume", t("resume"))}</div>` : ""}
    <section class="hero">
      <div><h1>${t("title")}</h1><p>${t("intro")}</p></div>
      <aside class="quick"><strong>${t("quick")}</strong><p>${t("quickInfo")}</p>${button("guide", t("quickStart"))}</aside>
    </section>
    <div class="section-head"><h2>${t("selectMode")}</h2></div>
    <section class="cards" aria-label="${t("selectMode")}">
    ${cards.map(([icon, title, description, label, action, value]) => `<article class="card">
      <span class="ikon" aria-hidden="true">${icon}</span><h3>${t(title)}</h3>
      <p>${t(description)}</p>${button(action, t(label), value)}
    </article>`).join("")}
    </section>`;
}

function panel(title, actions, hint = "") {
  return `<section class="panel menu-panel"><h1>${escape(title)}</h1>
    ${hint ? `<p>${escape(hint)}</p>` : ""}<div class="list">${actions}</div>${back()}</section>`;
}

function show(kind, props = {}) {
  screen = { kind, parent: screen, ...props };
  render();
}

function profileName(profile) {
  return profile.id === "final" ? t("final") : profile.name;
}

function titleOf(value) {
  if (value.guide) return t("guided");
  if (value.title?.module) return `${value.title.module} · ${catalog.modules.find((module) => module.id === value.title.module).name[prefs.language]}`;
  const profile = catalog.profiles.find((item) => item.id === value.title?.id);
  return profile ? profileName(profile) + (value.title.level ? ` · ${t("level")} ${value.title.level}` : "") : t("practice");
}

function formatClock(deadline) {
  const seconds = remaining(deadline);
  if (seconds === null) return t("noTimer");
  return [Math.floor(seconds / 3600), Math.floor(seconds / 60) % 60, seconds % 60]
    .map((value) => String(value).padStart(2, "0")).join(":");
}

function activeExercise() {
  return catalog.exercises[session.queue[session.index]];
}

function filesFor(exercise) {
  const stored = session.sources[exercise.name] ?? {};
  return [...new Set([...exercise.files, ...(exercise.attachment ? [exercise.attachment[0]] : []), ...Object.keys(stored)])];
}

function sessionPage() {
  const exercise = activeExercise();
  const files = filesFor(exercise);
  if (!files.includes(selectedFile)) selectedFile = files[0];
  const attachment = exercise.attachment?.[0] === selectedFile ? exercise.attachment[1] : null;
  const script = attachment ?? session.sources[exercise.name]?.[selectedFile] ?? "";
  const number = session.index + 1;
  const scored = session.points > 0;
  const score = Math.min(session.index * session.points, 100);
  const latest = feedback || null;
  const deadline = session.deadline && new Intl.DateTimeFormat(root.lang, {
    dateStyle: "short", timeStyle: "medium",
  }).format(session.deadline);
  const history = session.traces.filter((trace) => trace.name &&
    !["missing", "internal"].includes(trace.kind));
  return `<div class="exam-workspace">
      <section class="terminal" aria-labelledby="terminal-title">
        <header><h1 id="terminal-title">${t("examTerminal")}</h1><span>${escape(titleOf(session))}</span></header>
        <dl class="terminal-status">
          <dt>${t("mode")}</dt><dd>${t(session.deadline ? "timedMode" : "practiceMode")}</dd>
          <dt>${t("level")}</dt><dd>${number}/${session.queue.length}</dd>
          ${scored ? `<dt>${t("score")}</dt><dd>${score}/100</dd>
            <dt>${t("availablePoints")}</dt><dd>${Math.min(session.points, 100 - score)}</dd>` : ""}
          <dt>${t("currentExercise")}</dt><dd class="current">${escape(exercise.name)}</dd>
          <dt>${t("subject")}</dt><dd>~/subjects/${escape(exercise.name)}/subject.${session.subjectLanguage}.txt</dd>
          <dt>${t("editor")}</dt><dd>~/rendu/${escape(exercise.name)}/</dd>
          <dt>${t("trace")}</dt><dd>~/traces/</dd>
          ${deadline ? `<dt>${t("endsAt")}</dt><dd>${escape(deadline)}</dd>` : ""}
          <dt>${t("timeLeft")}</dt><dd id="clock" class="current">${formatClock(session.deadline)}</dd>
        </dl>
        <details class="terminal-history" id="attempts" ${history.length <= 4 ? "open" : ""}>
          <summary>${t("attempts")} (${history.length})</summary>
          <ul>${history.map((trace) => `<li>${t("level")} ${trace.level} · ${escape(trace.name)} ·
            <strong class="${trace.pass ? "good" : "bad"}">${t(trace.pass ? "success" : "failure")}</strong></li>`).join("")}
            <li class="current">${t("level")} ${number} · ${escape(exercise.name)} · ${t("current")}</li></ul>
        </details>
        ${session.guide ? `<p class="terminal-tip">${t("guideTip")}</p>` : ""}
        <div id="feedback" class="result" role="status" aria-live="polite"${latest ? "" : " hidden"}>
          ${latest ? `<strong class="${latest.pass ? "good" : "bad"}">${escape(latest.title)}</strong><pre>${escape(latest.message)}</pre>` : ""}
        </div>
        <form id="command" class="command">
          <label for="exam-command">exam &gt;</label>
          <input id="exam-command" name="command" aria-label="${t("command")}" placeholder="help" autocomplete="off" spellcheck="false">
          <button type="submit">${t("run")}</button>
        </form>
        <div class="actions terminal-actions">
          ${button("status", "status", "", "btn-quiet")}
          ${button("grade", busy ? t(status || "gradeWaiting") : "grademe", "", "btn-quiet", busy)}
          ${button("finish", "finish", "", "btn-quiet", busy)}
        </div>
      </section>
      <section class="panel workspace">
        <nav aria-label="${t("folders")}" class="folder-nav">${["subjects", "rendu", "traces"].map((folder) =>
          `<button type="button" data-action="folder" data-value="${folder}" aria-pressed="${folder === workspace}">${folder}/</button>`).join("")}</nav>
        ${workspace === "subjects" ? `<div class="panel-head"><h2>${t("subject")}</h2>
          <div>${button("subject", "PT", "pt", "btn-quiet")}${button("subject", "EN", "en", "btn-quiet")}</div>
          </div><pre class="subject">${escape(exercise.subject[session.subjectLanguage])}</pre>` : ""}
        ${workspace === "rendu" ? `<div class="panel-head"><h2>${t("editor")}</h2><div>
          ${button("upload", t("upload"), "", "btn-line", busy)}
          ${exercise.multiple ? button("new", t("newFile"), "", "btn-line", busy) : ""}
        </div></div>
        <input id="picker" type="file" accept=".c,.h" ${exercise.multiple ? "multiple" : ""} hidden>
        <div class="files" aria-label="rendu">${files.map((file) =>
          `<button data-action="file" data-value="${escape(file)}" type="button" aria-pressed="${file === selectedFile}">${escape(file)}</button>`
        ).join("")}</div>
        <textarea id="code" class="editor" aria-label="${escape(selectedFile)}" spellcheck="false" placeholder="${t("codeHint")}" ${attachment !== null || busy ? "readonly" : ""}>${escape(script)}</textarea>
        <p class="workspace-note">${t("externalEditor")}</p>` : ""}
        ${workspace === "traces" ? `<div class="panel-head"><h2>${t("trace")}</h2></div>
          ${session.traces.length ? [...session.traces].reverse().map((trace, index) =>
            `<details class="trace-file" ${index === 0 ? "open" : ""}><summary>${escape(trace.title)} · ${escape(trace.name || trace.file)}</summary>
              <pre class="subject">${escape(trace.message)}</pre></details>`).join("") : `<p class="workspace-note">${t("noTrace")}</p>`}` : ""}
        <div class="actions">${button("download", t("download"), "", "btn-quiet")}</div>
      </section>
    </div>`;
}

function resultsPage() {
  const final = completed;
  const score = final.points > 0 ? ` · ${t("score")} ${Math.min(final.points * final.index, 100)}/100` : "";
  return panel(final.reason === "time" ? t("timeUp") : t("finished"),
    button("download", t("download")) + button("home", t("home")),
    `${t("done")} ${final.index}/${final.queue.length}${score}. ${t("downloadBefore")}`);
}

function render() {
  appearance();
  let content;
  if (screen.kind === "session" && session) content = sessionPage();
  else if (screen.kind === "completed" && completed) content = resultsPage();
  else if (screen.kind === "modules") {
    content = panel(t("chooseModules"), catalog.modules.map((module) =>
      button("module", `${module.id} · ${module.name[prefs.language]}`, module.id)).join(""));
  } else if (screen.kind === "weeks") {
    content = panel(t("chooseWeekly"), catalog.profiles.filter((profile) => profile.id !== "final")
      .map((profile) => button("profile", profileName(profile), profile.id)).join(""));
  } else if (screen.kind === "profile") {
    const profile = screen.profile;
    content = panel(profileName(profile),
      button("levels", t("practice")) + button("timed", t("timed")),
      `${profile.minutes / 60}${t("hours")} · ${profile.groups.length} ${t("exerciseCount")}`);
  } else if (screen.kind === "levels") {
    content = panel(t("chooseLevel"), screen.profile.groups.map((_, i) =>
      button("level", `${t("level")} ${i + 1}`, i)).join(""));
  } else if (screen.kind === "exercise") {
    content = panel(t("chooseExercise"), screen.group.map((name) => button("exercise", name, name)).join(""));
  } else content = menu();
  app.innerHTML = chrome(content);
  app.removeAttribute("aria-busy");
}

const setModal = (html) => {
  if (modal.open) modal.close();
  modal.innerHTML = html;
  modal.setAttribute("aria-labelledby", "modal-title");
  modal.showModal();
};
const controls = (...items) => `<div class="dialog-buttons">${items.join("")}</div>`;
const cancel = () => button("closeModal", t("cancel"), "", "btn-line");

function settings() {
  const options = (name, title, values) => `<label class="field">${t(title)}<select name="${name}">${values.map(([value, label]) =>
    `<option value="${value}"${String(value) === String(prefs[name]) ? " selected" : ""}>${escape(label)}</option>`).join("")}</select></label>`;
  setModal(`<form id="preferences"><h2 id="modal-title">${t("settings")}</h2>
    ${options("language", "language", [["pt", "Português"], ["en", "English"]])}
    ${options("theme", "theme", [["system", t("system")], ["light", t("light")], ["dark", t("dark")]])}
    ${options("textSize", "textSize", [["normal", t("normal")], ["large", t("largeText")]])}
    ${options("cooldown", "cooldown", catalog.cooldowns.map((seconds) => [seconds, seconds ? `${seconds}s` : t("noWait")]))}
    <label class="check"><input type="checkbox" name="progressiveCooldown"${prefs.progressiveCooldown ? " checked" : ""}>${t("progressiveCooldown")}</label>
    <label class="check"><input type="checkbox" name="offerSwitch"${prefs.offerSwitch ? " checked" : ""}>${t("swapSetting")}</label>
    ${controls(cancel(), `<button type="submit">${t("save")}</button>`)}
  </form>`);
}

function openSelection(selection) {
  if (session) {
    if (!signedIn) return login(() => openSelection(selection));
    setModal(`<div class="dialog-content"><h2 id="modal-title">${t("anotherSession")}</h2>
      ${controls(cancel(), button("resume", t("resume")))}</div>`);
    return;
  }
  if (!signedIn) return login(() => openSelection(selection));
  session = createSession(selection, prefs);
  workspace = "subjects";
  selectedFile = undefined;
  feedback = undefined;
  completed = undefined;
  persist(SESSION, session);
  show("session");
}

function login(next) {
  pendingLogin = next;
  setModal(`<form id="login"><h2 id="modal-title">${t("login")}</h2>
    <p class="subtle">${t("loginHint")} <kbd>${catalog.account.user}</kbd> / <kbd>${catalog.account.password}</kbd></p>
    <label class="field">${t("user")}<input name="user" autocomplete="off" required autofocus></label>
    <label class="field">${t("password")}<input name="password" type="password" autocomplete="off" required></label>
    <div class="bad" id="login-error" role="alert"></div>
    ${controls(cancel(), `<button type="submit">${t("enter")}</button>`)}
  </form>`);
}

function finish(reason) {
  if (!session) return;
  grading?.abort();
  modal.close();
  completed = { ...session, reason };
  session = null;
  persist(SESSION, null);
  feedback = undefined;
  screen = { kind: "completed", parent: { kind: "home" } };
  render();
}

function leave() {
  modal.close();
  completed = undefined;
  screen = { kind: "home" };
  render();
}

function showFeedback(entry) {
  feedback = entry;
  const output = document.querySelector("#feedback");
  if (!output) return;
  output.hidden = false;
  output.innerHTML = `<strong class="${entry.pass ? "good" : "bad"}">${escape(entry.title)}</strong><pre>${escape(entry.message)}</pre>`;
}

function statusLine(text) {
  showFeedback({ pass: true, title: "", message: text });
}

function offerReplacement() {
  if (!session || modal.open || screen.kind !== "session") return;
  setModal(`<div class="dialog-content"><h2 id="modal-title">${t("swapTitle")}</h2><p>${t("swapInfo")}</p>
    ${controls(button("keep", t("keep"), "", "btn-line"), button("switch", t("switch")))}</div>`);
}

async function correct() {
  if (busy || !session) return;
  if (remaining(session.deadline) === 0) return finish("time");
  if (session.nextAttempt > Date.now()) {
    return statusLine(t("waitSecs", { seconds: remaining(session.nextAttempt) }));
  }
  busy = true;
  grading = new AbortController();
  status = "gradeWaiting";
  feedback = { pass: true, title: t("gradeWaiting"), message: "" };
  const exercise = activeExercise();
  const current = session;
  const name = selectedFile;
  const start = Date.now();
  render();
  try {
    const result = await grade(exercise, current.sources[exercise.name] ?? {}, catalog.limits, (progress) => {
      status = progress;
      const action = app.querySelector('[data-action="grade"]');
      if (action) action.textContent = t(progress);
      showFeedback({ pass: true, title: t(progress), message: "" });
    }, grading.signal);
    if (session !== current) return;
    if (remaining(current.deadline) === 0) return finish("time");
    const text = describe(result, exercise, t, prefs.language);
    const trace = { ...text, name: exercise.name, level: current.index + 1, kind: result.kind,
      file: `traces/${start}-${exercise.name}.txt` };
    current.traces.push(trace);
    feedback = { ...trace, message: text.pass ? text.message : `~/${trace.file}` };
    const outcome = applyGrade(current, result.kind, prefs, Date.now(), catalog.maximumCooldown);
    if (outcome === "complete") finish("complete");
    else {
      if (outcome === "advance") { selectedFile = undefined; workspace = "subjects"; }
      else selectedFile = name;
      persist(SESSION, current);
      offerAfterGrade = outcome === "offer";
    }
  } catch {
    showFeedback({ pass: false, title: t("internal"), message: "" });
  } finally {
    grading = undefined;
    busy = false;
    status = "";
    render();
    if (offerAfterGrade) { offerAfterGrade = false; offerReplacement(); }
    tick();
  }
}

function tick() {
  if (!session || !session.deadline) return;
  if (remaining(session.deadline) === 0) {
    finish("time");
  }
  const clock = document.querySelector("#clock");
  if (session && clock) clock.textContent = formatClock(session.deadline);
}

function download() {
  const current = screen.kind === "completed" ? completed : session;
  if (!current) return;
  const files = {};
  for (const name of current.visited) {
    const exercise = catalog.exercises[name];
    if (!exercise) continue;
    for (const [file, source] of Object.entries(current.sources[name] ?? {})) {
      files[`rendu/${name}/${file}`] = strToU8(source);
    }
    const attached = exercise.attachment;
    if (attached) files[`rendu/${name}/${attached[0]}`] = strToU8(attached[1]);
    for (const lang of ["pt", "en"]) {
      files[`subjects/${name}/subject.${lang}.txt`] = strToU8(exercise.subject[lang]);
    }
  }
  for (const trace of current.traces) files[trace.file] = strToU8(`${trace.title}\n\n${trace.message}\n`);
  if (!Object.keys(files).length) {
    if (screen.kind === "completed") {
      setModal(`<div class="dialog-content"><h2 id="modal-title">${t("noFiles")}</h2>${controls(cancel())}</div>`);
    } else statusLine(t("noFiles"));
    return;
  }
  const url = URL.createObjectURL(new Blob([zipSync(files)], { type: "application/zip" }));
  const link = Object.assign(document.createElement("a"), { href: url, download: "piscina-c.zip" });
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 60000);
}

async function install() {
  if (installer) {
    await installer.prompt();
    installer = undefined;
  } else setModal(`<div class="dialog-content"><h2 id="modal-title">${t("install")}</h2><p>${t("installHelp")}</p>${controls(cancel())}</div>`);
}

function resume() {
  if (!session) return;
  if (!signedIn) return login(resume);
  modal.close();
  feedback = undefined;
  show("session", { parent: { kind: "home" } });
  if (!session.deadline && prefs.offerSwitch && session.errors >= 3 && session.alternatives.length) offerReplacement();
}

function finishPrompt() {
  if (busy || !session) return;
  setModal(`<div class="dialog-content"><h2 id="modal-title">${t("confirmFinish")}</h2><p>${t("finishInfo")}</p>
    ${controls(cancel(), button("download", t("download"), "", "btn-line"), button("confirmFinish", t("finish")))}</div>`);
}

function selectSubject(value) {
  if (!["pt", "en"].includes(value)) return;
  session.subjectLanguage = value;
  workspace = "subjects";
  persist(SESSION, session);
  render();
}

const actions = {
  home: leave,
  back: () => { screen = screen.parent || { kind: "home" }; render(); },
  settings,
  install,
  closeModal: () => modal.close(),
  modules: () => show("modules"),
  weeks: () => show("weeks"),
  profile: (id) => show("profile", { profile: catalog.profiles.find((p) => p.id === id) }),
  levels: () => show("levels", { profile: screen.profile }),
  level: (index) => show("exercise", {
    group: screen.profile.groups[Number(index)], title: { id: screen.profile.id, level: Number(index) + 1 },
  }),
  module: (id) => show("exercise", {
    group: catalog.modules.find((m) => m.id === id).group, title: { module: id },
  }),
  exercise: (name) => openSelection({ title: screen.title, queue: [name], alternatives: screen.group.filter((n) => n !== name) }),
  timed: () => openSelection({
    title: { id: screen.profile.id }, queue: choosePath(screen.profile.groups),
    points: screen.profile.points, minutes: screen.profile.minutes,
  }),
  guide: () => openSelection({ title: {}, queue: [...catalog.guide.exercises], minutes: catalog.guide.minutes, guide: true }),
  resume,
  grade: correct,
  folder: (folder) => { workspace = folder; render(); },
  status: () => {
    const history = document.querySelector("#attempts");
    if (history) history.open = true;
    statusLine(`${titleOf(session)} · ${t("level")} ${session.index + 1} · ${formatClock(session.deadline)}`);
  },
  subject: selectSubject,
  trace: () => { workspace = "traces"; render(); },
  finish: finishPrompt,
  confirmFinish: () => finish("manual"),
  download,
  file: (name) => { selectedFile = name; render(); document.querySelector("#code")?.focus(); },
  upload: () => document.querySelector("#picker")?.click(),
  new: () => setModal(`<form id="new-file"><h2 id="modal-title">${t("newFile")}</h2>
    <label class="field">${t("fileName")}<input name="file" placeholder="main.c" required></label>
    <div class="bad" id="file-error" role="alert"></div>${controls(cancel(), `<button type="submit">${t("save")}</button>`)}</form>`),
  switch: () => {
    chooseReplacement(session);
    selectedFile = undefined;
    feedback = undefined;
    persist(SESSION, session);
    modal.close();
    render();
  },
  keep: () => {
    session.errors = 0;
    persist(SESSION, session);
    modal.close();
  },
};

function setSource(name, code) {
  if (!session || !name) return;
  const exercise = activeExercise();
  session.sources[exercise.name] ??= {};
  session.sources[exercise.name][name] = code;
  persist(SESSION, session);
}

document.addEventListener("click", (event) => {
  const action = event.target.closest("[data-action]");
  if (!action) return;
  event.preventDefault();
  const name = action.dataset.action;
  if (busy && ["finish", "confirmFinish", "switch", "new", "upload"].includes(name)) return;
  actions[name]?.(action.dataset.value);
});
document.addEventListener("input", (event) => {
  if (event.target.id === "code" && !event.target.readOnly) setSource(selectedFile, event.target.value);
});
document.addEventListener("change", async (event) => {
  if (event.target.id !== "picker" || busy || !session) return;
  const exercise = activeExercise();
  const files = [...event.target.files];
  const allowed = files.filter((file) => validFilename(file.name) && (exercise.multiple || exercise.files.includes(file.name)));
  if (!allowed.length || allowed.some((file) => file.size > catalog.limits.bytes)) {
    return statusLine(allowed.length ? t("fileHuge") : t("invalidName"));
  }
  const active = session;
  const entries = await Promise.all(allowed.map(async (file) => [file.name, await file.text()]));
  if (session !== active || activeExercise() !== exercise || busy) return;
  for (const [name, text] of entries) setSource(name, text);
  selectedFile = allowed[0].name;
  render();
});
document.addEventListener("keydown", (event) => {
  if (event.target.id === "code" && (event.ctrlKey || event.metaKey) && event.key === "Enter") {
    event.preventDefault();
    correct();
  }
});
document.addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.target;
  const values = new FormData(form);
  if (form.id === "login") {
    if (values.get("user") !== catalog.account.user
        || ![catalog.account.password, catalog.account.previousPassword].includes(values.get("password"))) {
      document.querySelector("#login-error").textContent = t("authentication");
      return;
    }
    signedIn = true;
    modal.close();
    pendingLogin?.();
    pendingLogin = undefined;
  } else if (form.id === "preferences") {
    const language = values.get("language");
    if (session && prefs.language !== language) {
      session.subjectLanguage = language;
      persist(SESSION, session);
    }
    prefs = {
      language, theme: values.get("theme"), textSize: values.get("textSize"),
      offerSwitch: values.has("offerSwitch"), cooldown: Number(values.get("cooldown")),
      progressiveCooldown: values.has("progressiveCooldown"),
    };
    persist(PREFERENCES, prefs);
    modal.close();
    render();
  } else if (form.id === "new-file") {
    const name = values.get("file").trim();
    if (!validFilename(name)) {
      document.querySelector("#file-error").textContent = t("invalidName");
      return;
    }
    const files = session.sources[activeExercise().name] ?? {};
    if (!Object.hasOwn(files, name)) setSource(name, "");
    selectedFile = name;
    modal.close();
    render();
    document.querySelector("#code")?.focus();
  } else if (form.id === "command" && session) {
    const [name, arg] = values.get("command").trim().toLowerCase().split(/\s+/);
    form.reset();
    if (name === "grademe") correct();
    else if (name === "subject") selectSubject(arg || session.subjectLanguage);
    else if (name === "trace") actions.trace();
    else if (name === "finish") finishPrompt();
    else if (name === "exit") leave();
    else if (name === "help") statusLine(t("cliHelp"));
    else if (name === "status") actions.status();
    else if (name) statusLine(t("unknown"));
  }
});
modal.addEventListener("cancel", () => { pendingLogin = undefined; });
dark.addEventListener("change", appearance);
window.addEventListener("beforeinstallprompt", (event) => {
  event.preventDefault();
  installer = event;
});
window.addEventListener("storage", (event) => {
  if (event.key !== SESSION || busy) return;
  session = restoreSession(get(SESSION), catalog);
  if (!session && screen.kind === "session") screen = { kind: "home" };
  render();
});

try {
  const response = await fetch("./catalog.json");
  if (!response.ok) throw Error(response.status);
  catalog = await response.json();
  const previous = get(PREFERENCES) ?? {};
  const settingsOptions = {
    language: ["pt", "en"], theme: ["system", "light", "dark"],
    textSize: ["normal", "large"], offerSwitch: [true, false], cooldown: catalog.cooldowns,
    progressiveCooldown: [true, false],
  };
  prefs = Object.fromEntries(Object.entries(settingsOptions).map(([key, values]) => [
    key, values.includes(previous[key]) ? previous[key] : catalog.preferences[key],
  ]));
  session = restoreSession(get(SESSION), catalog);
  if (session && remaining(session.deadline) === 0) finish("time");
  render();
  setInterval(tick, 250);
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("./sw.js").catch(() => {});
} catch {
  app.innerHTML = chrome(`<section class="panel menu-panel"><h1>Piscina C</h1><p>${t("unavailable")}</p><a href="./">${t("restart")}</a></section>`);
  app.removeAttribute("aria-busy");
}
