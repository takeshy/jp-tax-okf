import assert from "node:assert/strict";
import { DecisionForm, snapshotToMermaid, worldFromFacts } from "onto-ts-core";

// 同じ判定について、一つの回答だけが異なる収録例を並べる。
const comparisons = {
  Asset: {
    concept: "ChushoTokureiOption",
    ids: ["missingStaff", "staffAtLimit", "staffLimit"],
    context: "2026年4月1日に15万円で取得した資産です。常時使用する従業員数だけを変えて比べます。",
    hint: "「使用可能期間が1年未満」は不成立ですが、その先に「否定」があるため、この条件は満たしています。",
  },
  Expense: {
    concept: "ExpenseCandidate",
    ids: ["missingAmount", "fixed", "notEstimable"],
    context: "年末までに債務が成立し、給付の原因となる事実も発生した費用です。残る確認事項は金額の算定です。",
  },
  SharedExpense: {
    concept: "MinorBusinessUse",
    ids: ["halfUnknown", "half", "halfInseparable"],
    context: "業務割合が50%の例です。業務分を区分できる場合とできない場合を比べます。青色申告の記録による判定は別です。",
  },
  BlueReturn: {
    concept: "Blue2027Tier75",
    ids: ["missingMeasures", "seamless", "digital"],
    context: "2027年分を期限内にe-Taxで申告し、優良な電子帳簿の要件を満たさない例です。表は最高75万円の候補だけを示します。",
    hint: "「いずれか」に入る条件は一つ成立すれば足ります。この例ではデジタルシームレス保存・届出の回答で結果が決まります。",
  },
};

const statuses = { unknown: "未確定", entailed: "該当", refuted: "非該当" };
function answer(value) {
  if (value === undefined) return "未回答";
  if (typeof value === "boolean") return value ? "はい" : "いいえ";
  return String(value);
}

export function exampleSection(schema, subject, cases) {
  const { concept, ids, context, hint = "" } = comparisons[subject];
  const individuals = Object.assign({}, ...cases.map(c => c.individuals));
  const [id] = ids;
  const item = individuals[id];
  const form = new DecisionForm(schema, subject, { lang: "ja", judgements: [concept] });
  const { missing, concepts: [goal] } = form.evaluate(item.values);
  assert.equal(missing.length, 1, id);
  const [key] = missing;
  const rows = ids.map((caseId, index) => {
    const { [key]: value, ...rest } = individuals[caseId].values;
    assert.deepEqual(rest, item.values, caseId);
    const { concepts: [result] } = form.evaluate(individuals[caseId].values);
    assert.equal(result.status, ["unknown", "entailed", "refuted"][index], caseId);
    return `| ${answer(value)} | ${statuses[result.status]} | \`${caseId}\` |`;
  });

  const snapshot = worldFromFacts(schema, { individuals: { [id]: item } }).reason();
  // 範囲条件は色が付かないので、図の中でも入力値を読めるようにする。
  const labels = {};
  for (const field of form.fields) {
    if (field.type === "date" || (field.type === "integer" && field.key !== "tax_year")) {
      labels[field.key] = `${field.label}［${answer(item.values[field.key])}］`;
    }
  }
  const diagram = snapshotToMermaid(snapshot, id, { concept, lang: "ja", labels });
  const links = goal.citations.map(c => `- [${c.title}](../sources/${c.id}.md)`);
  assert.ok(links.length, concept);
  return [
    `## 判定例　${goal.label}`, "", context, "",
    `| ${schema.property(key).label} | 判定 | テスト例 |`,
    "|---|---|---|", ...rows, "",
    `図は未回答の例（\`${id}\`）です。各条件から右端の判定へ矢印をたどってください。${hint}`,
    "", "```mermaid", diagram, "```", "",
    "### この判定の出典", "", ...links,
  ].join("\n");
}
