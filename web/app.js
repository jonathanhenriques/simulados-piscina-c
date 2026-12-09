import { createQuickPractice } from "./quick.js";
import { translate } from "./i18n.js";

const app = document.querySelector("#app");
const dialog = document.querySelector("#dialog");
const storageNotice = document.querySelector("#storage");
const WORKSPACE = "mergulho-c-quick-v1";
const LAST_REVIEW = "mergulho-c-last-review-v1";

const escape = (value) => String(value ?? "").replace(/[&<>"']/g,
  (character) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[character]);

function read(key, storage = "localStorage") {
  try { return JSON.parse(window[storage].getItem(key)); }
  catch { return null; }
}

function showDialog(content) {
  dialog.innerHTML = content;
  dialog.returnValue = "";
  dialog.showModal();
  return dialog;
}

document.addEventListener("keydown", (event) => {
  if (event.defaultPrevented || event.altKey || event.shiftKey ||
    !(event.ctrlKey || event.metaKey) || event.key.toLowerCase() !== "a") return;
  const { target } = event;
  if (target.isContentEditable || target.matches("input, textarea")) return;

  const focused = target.closest("[data-select-all]");
  const content = dialog.open
    ? (dialog.contains(focused) ? focused : dialog.querySelector("[data-select-all]"))
    : focused;
  if (!content) return;

  event.preventDefault();
  const range = document.createRange();
  range.selectNodeContents(content);
  const selection = window.getSelection();
  selection.removeAllRanges();
  selection.addRange(range);
});

function reportStorageError() {
  storageNotice.textContent = translate(language, "storageError");
  storageNotice.hidden = false;
}

const language = read("piscina-c-preferences-v1")?.language === "en" ? "en" : "pt";
document.documentElement.lang = language === "en" ? "en" : "pt-BR";

try {
  const url = new URL("./catalog.json", import.meta.url);
  url.search = new URL(import.meta.url).search;
  const response = await fetch(url);
  if (!response.ok) throw new Error(`Catalog HTTP ${response.status}`);
  const workspace = createQuickPractice(await response.json(), {
    saved: read(WORKSPACE, "sessionStorage") ?? read(WORKSPACE),
    savedReview: read(LAST_REVIEW), escape, showDialog,
    saveReview(review) {
      try {
        if (review) localStorage.setItem(LAST_REVIEW, JSON.stringify(review));
        else localStorage.removeItem(LAST_REVIEW);
        return true;
      } catch {
        reportStorageError();
        return false;
      }
    },
    save(state) {
      try { sessionStorage.setItem(WORKSPACE, JSON.stringify(state)); }
      catch {
        reportStorageError();
        return;
      }
      try { localStorage.removeItem(WORKSPACE); }
      catch {}
    },
  });
  workspace.mount(app, language);
  setInterval(workspace.updateClock, 250);
  if ("serviceWorker" in navigator) navigator.serviceWorker.register("./sw.js").catch(() => {});
} catch {
  app.innerHTML = `<p class="startup-error" role="alert">${translate(language, "unavailable")}
    <a href="./">${translate(language, "restart")}</a></p>`;
} finally {
  app.removeAttribute("aria-busy");
}
