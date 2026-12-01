export function choosePath(groups, random = Math.random) {
  const options = groups.map((group) => {
    const shuffled = [...group];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = Math.floor(random() * (i + 1));
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  });
  function next(selected) {
    if (selected.length === options.length) return selected;
    for (const candidate of options[selected.length]) {
      if (selected.includes(candidate)) continue;
      const path = next([...selected, candidate]);
      if (path) return path;
    }
    return null;
  }
  return next([]);
}

export function createSession(selection, prefs, now = Date.now()) {
  return {
    active: true, title: selection.title,
    queue: selection.queue, index: 0, points: selection.points ?? 0,
    deadline: selection.minutes ? now + selection.minutes * 60000 : null,
    guide: Boolean(selection.guide), alternatives: selection.alternatives ?? [],
    errors: 0, traces: [], sources: {}, visited: [selection.queue[0]],
    nextAttempt: 0, subjectLanguage: prefs.language,
  };
}

export function restoreSession(data, catalog) {
  const valid = data?.active === true && Array.isArray(data.queue) && data.queue.length > 0
    && Number.isInteger(data.index) && data.index >= 0 && data.index < data.queue.length
    && data.queue.every((key) => Object.hasOwn(catalog.exercises, key))
    && (data.deadline === null || Number.isFinite(data.deadline))
    && data.sources && Array.isArray(data.traces) && Array.isArray(data.alternatives)
    && ["pt", "en"].includes(data.subjectLanguage);
  if (!valid) return null;
  const names = Array.isArray(data.visited)
    ? data.visited : [...Object.keys(data.sources), ...data.queue.slice(0, data.index + 1)];
  const visited = [...new Set(names.filter((name) => Object.hasOwn(catalog.exercises, name)))];
  return { ...data, visited };
}

export function applyGrade(session, kind, options, now, maximumCooldown = 300) {
  if (kind === "pass") {
    session.index++;
    session.errors = 0;
    session.nextAttempt = 0;
    if (session.index < session.queue.length) session.visited.push(session.queue[session.index]);
    return session.index === session.queue.length ? "complete" : "advance";
  }
  if (!["missing", "internal"].includes(kind)) {
    if (session.deadline) {
      session.errors++;
      const multiplier = options.progressiveCooldown ? Math.max(1, session.errors - 1) : 1;
      session.nextAttempt = now + Math.min(maximumCooldown, options.cooldown * multiplier) * 1000;
    }
    else if (options.offerSwitch && session.alternatives.length) {
      session.errors++;
      if (session.errors >= 3) return "offer";
    }
  }
  return "retry";
}

export function chooseReplacement(session, random = Math.random) {
  const index = Math.floor(random() * session.alternatives.length);
  session.errors = 0;
  if (!session.alternatives.length) return false;
  session.queue[session.index] = session.alternatives.splice(index, 1)[0];
  session.visited.push(session.queue[session.index]);
  return true;
}

export function remaining(deadline, now = Date.now()) {
  return deadline ? Math.max(0, Math.ceil((deadline - now) / 1000)) : null;
}
