const EXAM_COUNT = 10;

function draw(names, count, random) {
  const list = [...new Set(names)];
  for (let i = 0; i < Math.min(list.length, count); i++) {
    const j = i + Math.floor(random() * (list.length - i));
    [list[i], list[j]] = [list[j], list[i]];
  }
  return list.slice(0, count);
}

export function createExam(exercises, config, scopeId, { now = Date.now(), random = Math.random } = {}) {
  const scope = config.scopes.find(({ id }) => id === scopeId);
  if (!scope) throw new Error("Unknown exam scope");
  const extra = draw(scope.extras, config.extraCount, random);
  const easy = draw(scope.lists.filter((name) => exercises[name].difficulty === "easy"), 2, random);
  const remainingLists = scope.lists.filter((name) => !easy.includes(name));
  const fromLists = draw(remainingLists, config.count - config.extraCount - easy.length, random);
  const rank = { easy: 0, medium: 1, hard: 2 };
  const queue = draw([...easy, ...fromLists, ...extra], config.count, random)
    .sort((a, b) => rank[exercises[a].difficulty] - rank[exercises[b].difficulty]);
  if (queue.length !== config.count) throw new Error("Exam scope requires ten distinct exercises");
  return { scope: scopeId, queue, current: queue[0], deadline: now + config.minutes * 60_000, approved: [], drafts: {} };
}

export function sessionToSave(state, now = Date.now()) {
  return state.exam && examFinished(state.exam, now) ? { ...state, mode: "practice", exam: null } : state;
}

export function nextExercise(names, current, excluded = []) {
  const index = names.indexOf(current);
  const following = [...names.slice(index + 1), ...names.slice(0, index)];
  return following.find((name) => !excluded.includes(name));
}

export function restoreExam(saved, names, renamed = {}) {
  if (!Array.isArray(saved?.queue) || !Number.isFinite(saved.deadline)) return null;
  const resolve = (name) => renamed[name] ?? name;
  const queue = saved.queue.map(resolve);
  const current = resolve(saved.current);
  if (queue.length !== EXAM_COUNT || new Set(queue).size !== EXAM_COUNT
    || !queue.every((name) => names.includes(name)) || !queue.includes(current)) return null;
  const approved = Array.isArray(saved.approved) ? saved.approved.map(resolve).filter((name) => queue.includes(name)) : [];
  return { ...saved, queue, current, approved: [...new Set(approved)], drafts: migrateDrafts(saved.drafts, renamed) };
}

export function examFinished(exam, now = Date.now()) {
  if (exam.approved.length === exam.queue.length) return "complete";
  if (exam.endedAt !== undefined) return "ended";
  return now >= exam.deadline ? "expired" : null;
}

export function approveExamExercise(exam, name, now = Date.now()) {
  if (examFinished(exam, now) || !exam.queue.includes(name) || exam.approved.includes(name)) return false;
  exam.approved.push(name);
  if (exam.approved.length === exam.queue.length) exam.completedAt = now;
  return true;
}

export function remaining(deadline, now = Date.now()) {
  return Math.max(0, Math.ceil((deadline - now) / 1000));
}

export function migrateDrafts(drafts, renamed) {
  const updated = { ...drafts };
  for (const [former, name] of Object.entries(renamed)) {
    if (!Object.hasOwn(updated, former)) continue;
    if (!Object.hasOwn(updated, name)) {
      const symbol = new RegExp(`\\b${former}\\b`, "g");
      updated[name] = Object.fromEntries(Object.entries(updated[former]).map(([file, source]) => [
        file === `${former}.c` ? `${name}.c` : file, source.replace(symbol, name),
      ]));
    }
    delete updated[former];
  }
  return updated;
}
