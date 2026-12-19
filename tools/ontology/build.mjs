import assert from "node:assert/strict";
import { readFileSync, writeFileSync } from "node:fs";
import { evaluateOntologyTest, extractOntologyFacts, ontologyDocument, validateOntology } from "onto-ts";
import { schema } from "./rules.mjs";
import { examples } from "./examples.mjs";

const path = new URL("../../ontology.md", import.meta.url);
const body = `# 個人事業の所得税を確認する

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

Accounting の「OKF のルールで判定」で対象を選びます。未確認の項目は未回答にしてください。
「該当」は記載した条件についての結果です。必要経費や控除の金額、処理の有利不利は計算しません。

- 減価償却資産は業務に使った1単位ごとに入力します。中小特例の判定期間は取得日が2020-04-01〜2029-03-31のものに限ります。年の限度は今回分を含む合計で確認します。開廃業年は300万円×業務月数÷12です。一括償却と中小特例は併用しません。
- 必要経費は一般の業務費用について年末の債務確定と不算入項目を確認します。償却費・現金主義等の特例は対象外です。
- 家事関連費の業務割合は0.01%単位で入力します。50%なら5000です。対象は業務に必要な部分だけです。
- 青色申告特別控除は2026年分・2027年分だけを扱います。所得額による上限は別途確認してください。2027年分で二つの事業を営む場合は、いずれかの前々年の総収入金額が基準を超えると制限対象とする見本の解釈を使います。この解釈は未確認です。
- 対象期間外の「非該当」は、この見本に適用するルールがないことを表します。

根拠の資料は同じフォルダの sources にあります。判定結果から開けます。
Local LLM Hub または LLM Hub の「オントロジーをテスト」で末尾の例と期待値を照合できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->`;
const note = ontologyDocument(schema, {
  description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。",
  body, facts: examples,
}).replace("\n---\n", '\nstale_after: "2027-01-01"\n---\n');
const parsed = validateOntology(note);
if (!parsed.ok) throw Error(JSON.stringify(parsed.issues));
assert.deepEqual(parsed.lint, []);
const facts = JSON.parse(extractOntologyFacts(note));
const test = evaluateOntologyTest(parsed.schema, facts, { evidence: false });
if (test.status !== "ok") throw Error(JSON.stringify(test).slice(0, 1000));
const count = Object.values(examples.expected).reduce((n, v) => n + Object.keys(v).length, 0);
assert.equal(test.checks.length, count);
assert.deepEqual(test.checks.filter(x => x.expected !== x.actual), []);
console.log(Object.keys(examples.individuals).length + " cases, " + count + " checks, " + parsed.summary.sources + " sources");
if (process.argv[2] === "--write") writeFileSync(path, note);
else if (process.argv[2] !== "--check" || readFileSync(path, "utf8").replaceAll("\r\n", "\n") !== note)
  throw Error("ontology.md を再生成してください: npm run build --prefix tools/ontology");
