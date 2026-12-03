import { sourceLocation } from "./compile-c.js";

const decode = (bytes) => new TextDecoder().decode(bytes);
const quote = (text) => JSON.stringify(text.slice(0, 160)) + (text.length > 160 ? " …" : "");

export function describe(result, exercise, t, language, { guidance = true } = {}) {
  const lines = [];
  let title;
  const raw = () => { if (result.raw) lines.push("", t("compileDiag"), result.raw.slice(0, 3500)); };
  switch (result.kind) {
    case "pass":
      return { pass: true, title: t("passed"), message: t("testsCount", { count: exercise.cases.length }) };
    case "missing":
      title = t("missing");
      lines.push(t("missingDetail", { files: result.missing.join(", ") || t("cFile"), name: exercise.name }));
      break;
    case "large":
      title = t("fileHuge");
      lines.push(result.file);
      break;
    case "compile": {
      title = t("badCompile");
      const location = sourceLocation(result.raw);
      const diagnostic = location?.detail ?? result.raw ?? "";
      const tip = /undeclared|implicit declaration/i.test(diagnostic) ? "fixDeclaration"
        : /conflicting types/i.test(diagnostic) ? "fixPrototype"
        : /unused/i.test(diagnostic) ? "fixUnused" : "fixCompile";
      lines.push(location ? t("compilePoint", location) : result.file);
      if (guidance) lines.push(t(tip));
      raw();
      break;
    }
    case "prepareError":
      title = t("prepareError");
      if (result.code === "unsupported") lines.push(t("prepareUnsupported"));
      else if (result.code === "http") lines.push(t("prepareHttp", result));
      else if (result.code === "integrity") lines.push(t("prepareIntegrity", result));
      else if (result.code === "timeout") lines.push(t("prepareStalled", result));
      else if (result.code === "network") lines.push(t("prepareNetwork", result));
      else if (result.raw) lines.push(result.raw.slice(0, 500));
      break;
    case "prepareTimeout":
    case "compileTimeout":
      title = t(result.kind);
      break;
    case "link":
      title = t("badLink");
      if (guidance) lines.push(t("linkTip", { prototype: exercise.prototype || "int main(...)" }));
      raw();
      break;
    case "forbidden":
      title = t("badFunction");
      lines.push(`${t("calls")}  ${result.forbidden.join(", ")}`,
        `${t("allowed")}  ${exercise.allowed.join(", ") || t("none")}`);
      break;
    case "run":
    case "timeout": {
      const item = exercise.cases[result.index];
      lines.push(t("testCase", { index: result.index + 1, length: exercise.cases.length }));
      if (item.args.length) lines.push(`${t("args")}  ${item.args.map(quote).join(" ")}`);
      if (item.stdin !== null) lines.push(`${t("stdin")}  ${quote(item.stdin)}`);
      if (result.kind === "timeout") {
        title = t("timeout");
        if (guidance) lines.push(t("timeoutTip"));
        break;
      }
      if (result.outputLimit || result.error || result.exit !== 0) {
        title = t("badRun");
        lines.push(result.outputLimit ? t("outputLimit") : (result.error || t("exitCode", { code: result.exit })));
        if (result.stderr.length) lines.push(`${t("stderr")}  ${quote(decode(result.stderr))}`);
        break;
      }
      title = t("badResult");
      const expected = new TextEncoder().encode(item.out);
      const got = result.stdout;
      let i = 0;
      let line = 1;
      let col = 1;
      while (i < expected.length && i < got.length && expected[i] === got[i]) {
        if (expected[i] === 10) { line++; col = 1; }
        else col++;
        i++;
      }
      lines.push(`${t("expected")}  ${quote(item.out)}`, `${t("received")}  ${quote(decode(got))}`);
      if (i === expected.length && i === got.length) lines.push(`${t("stderr")}  ${quote(decode(result.stderr))}`);
      else {
        if (guidance && i === got.length && i === expected.length - 1 && expected[i] === 10) {
          lines.push(t("missingNewline"));
        }
        lines.push(t("diff", {
          line, col,
          want: i < expected.length ? quote(decode(expected.slice(i, i + 1))) : t("noOutput"),
          got: i < got.length ? quote(decode(got.slice(i, i + 1))) : t("noOutput"),
        }));
      }
      if (guidance && exercise.format) lines.push(exercise.format[language === "en" ? 1 : 0]);
      break;
    }
    default:
      title = t("internal");
      raw();
  }
  return { pass: false, title, message: lines.filter((line) => line !== undefined).join("\n") };
}
