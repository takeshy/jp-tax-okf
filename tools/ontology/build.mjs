import assert from "node:assert/strict";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import {
  DecisionForm, evaluateOntologySuite, extractOntologyTests, formSubjects, ontologyDocument, schemaFromJSON, validateOntology,
} from "onto-ts-core";
import { checkMethods } from "./asset-method.mjs";
import { exampleSection } from "./diagrams.mjs";
import { schema } from "./rules.mjs";
import { examples } from "./examples.mjs";

const topics = {
  Asset: ["asset", "減価償却・少額資産",
    "業務に使った1単位ごとに入力します。中小特例の判定期間は取得日が2020-04-01〜2029-03-31のものに限ります。年の限度は今回分を含む合計で確認します。開廃業年は300万円×業務月数÷12です。一括償却と中小特例は併用しません。" +
    "\n\n「確認する処理」は任意です。未回答でも個々の候補を判定できます。一つ選ぶと「選んだ処理が候補に含まれる」に結果が出ます。" +
    "\n\n| 選択肢 | 処理 |\n|---|---|\n| `shogaku` | 少額資産等の全額経費算入 |\n| `ikkatsu` | 一括償却 |" +
    "\n| `chusho_tokurei` | 中小事業者の特例（取得日で改正前後を判定） |\n| `normal` | 通常の減価償却 |"],
  Expense: ["expense", "必要経費",
    "一般の業務費用について年末の債務確定と不算入項目を確認します。償却費・現金主義等の特例は対象外です。"],
  SharedExpense: ["shared-expense", "家事按分",
    "業務に必要な部分だけが対象です。50% なら Accounting の割合欄には 50、テストの business_share_bp には 5000（0.01%単位）と入力します。"],
  BlueReturn: ["blue-return", "青色申告特別控除",
    "2026年分・2027年分だけを扱います。所得額による上限は別途確認してください。2027年分で二つの事業を営む場合は、いずれかの前々年の総収入金額が基準を超えると制限対象とする見本の解釈を使います。この解釈は未確認です。"],
};

// Keep each JSON value readable without thousands of lines of nested indentation.
function compact(value, indent = "") {
  const line = JSON.stringify(value);
  if (line.length + indent.length <= 360 || !value || typeof value !== "object") return line;
  const next = indent + "  ";
  const array = Array.isArray(value);
  const parts = Object.entries(value).map(([k, v]) =>
    next + (array ? "" : JSON.stringify(k) + ": ") + compact(v, next));
  return (array ? "[" : "{") + "\n" + parts.join(",\n") + "\n" + indent + (array ? "]" : "}");
}

function pick(data, keys) {
  return Object.fromEntries([...new Set(keys)].map(key => {
    assert.ok(Object.hasOwn(data, key), key);
    return [key, data[key]];
  }));
}

const emitted = new Set();
const tested = new Set();
const writing = process.argv[2] === "--write";
if (!writing) assert.equal(process.argv[2], "--check");
for (const [subject, [name, title, scope]] of Object.entries(topics)) {
  const concepts = Object.fromEntries(Object.entries(schema.concepts)
    .filter(([id, spec]) => id === subject || spec.subClassOf?.includes(subject)));
  const properties = pick(schema.properties, concepts[subject].properties);
  for (const { range } of Object.values(properties)) {
    if (range) concepts[range] = schema.concepts[range];
  }
  for (const id of Object.keys(concepts)) {
    assert.ok(!emitted.has(id), id);
    emitted.add(id);
  }
  const sources = pick(schema.sources, Object.values(concepts).flatMap(c => c.sources ?? []));
  const topic = schemaFromJSON({ ...schema, title: title + "（jp-tax-okf・参考判定）", concepts, properties, sources });
  const facts = Object.entries(examples.individuals).filter(([, item]) => item.types.includes(subject))
    .map(([id, item]) => {
      assert.ok(!tested.has(id), id);
      tested.add(id);
      return { individuals: { [id]: item }, expected: { [id]: examples.expected[id] } };
    });
  const body = `# ${title}

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

${scope}

Accounting では未確認の項目は未回答にしてください。対象期間外の「非該当」は、この見本に適用するルールがないことを表します。金額や処理の有利不利は計算しません。
出典は Vault の [OKF の目次](../index.md) から開けます。LLM Hub・Local LLM Hub の「オントロジーをテスト」では ${facts.length} 件の例を切り替えて確認できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

${exampleSection(topic, subject, facts)}`;
  const note = ontologyDocument(topic, { description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。", body, facts })
    .replace("\n---\n", '\nstale_after: "2027-01-01"\n---\n')
    .replace("```jsonld\n", "## 判定定義\n\n```jsonld\n")
    .replace("```json\n", "## テスト例\n\n```json\n")
    .replace(/(```json(?:ld)?\n)([\s\S]*?)(?=\n```)/g, (_, start, json) => start + compact(JSON.parse(json)));
  const parsed = validateOntology(note);
  if (!parsed.ok) throw Error(JSON.stringify(parsed.issues));
  assert.deepEqual(parsed.lint, []);
  assert.deepEqual(formSubjects(parsed.schema), [subject]);
  const cases = extractOntologyTests(note).map(block => JSON.parse(block));
  assert.deepEqual(cases, facts);
  assert.ok(cases.length);
  const result = evaluateOntologySuite(parsed.schema, cases, { coverage: true });
  assert.deepEqual(result.errors, []);
  assert.deepEqual(result.checks.filter(c => c.actual !== c.expected), []);
  // Subjects and enumerations are inputs. Cover every outcome of every judgement.
  const form = new DecisionForm(parsed.schema, subject, { lang: "ja" });
  for (const [status, metric] of Object.entries(result.coverage.outcomes)) {
    assert.deepEqual(metric.untested.filter(id => form.judgements.includes(id)), [], `${name}: ${status}`);
  }
  // Accounting supplies answers to a DecisionForm, whereas the chat tools consume facts.
  // Exercise both paths for every example, including unanswered questions and explicit false.
  for (const { individuals, expected } of cases) {
    const [id, item] = Object.entries(individuals)[0];
    const statuses = form.evaluate(item.values).concepts.map(c => [c.concept, c.status]);
    assert.deepEqual(Object.fromEntries(statuses), expected[id], id);
  }
  assert.equal(result.passed, cases.length * form.judgements.length);
  const { conditions, mcdc } = result.coverage;
  console.log(name, cases.length, "cases,", result.passed, "checks,", parsed.summary.sources, "sources,",
    `conditions ${conditions.covered}/${conditions.total}, MC/DC ${mcdc.covered}/${mcdc.total}`);
  if (subject === "Asset") checkMethods(parsed.schema, cases);
  const output = new URL("../../ontologies/", import.meta.url);
  const file = new URL(name + ".md", output);
  if (writing) {
    mkdirSync(output, { recursive: true });
    writeFileSync(file, note);
  } else {
    assert.equal(readFileSync(file, "utf8").replaceAll("\r\n", "\n"), note, "npm run build --prefix tools/ontology");
  }
}
assert.deepEqual(emitted, new Set(Object.keys(schema.concepts)));
assert.deepEqual(tested, new Set(Object.keys(examples.individuals)));
assert.deepEqual(tested, new Set(Object.keys(examples.expected)));
