import assert from "node:assert/strict";
import { DecisionForm, FactsJSONError, worldFromFacts } from "onto-ts-core";

// shori_kubun の method は一つずつ確認する。候補同士は排他的ではない。
export const methods = {
  shogaku: ["ShogakuAsset"],
  ikkatsu: ["IkkatsuOption"],
  chusho_tokurei: ["ChushoBeforeReform", "ChushoTokureiOption"],
  normal: ["NormalOption"],
};

export function checkMethods(schema, cases) {
  const form = new DecisionForm(schema, "Asset", { lang: "ja" });
  const field = form.fields.find(f => f.key === "method");
  assert.equal(field.multiple, false);
  assert.deepEqual(field.choices.map(c => c.value), Object.keys(methods));
  for (const method of ["typo", ["normal", "ikkatsu"]]) {
    const item = { types: ["Asset"], values: { method } };
    assert.throws(() => worldFromFacts(schema, { individuals: { item } }), FactsJSONError);
    assert.throws(() => form.evaluate(item.values), /method/);
  }
  for (const { individuals, expected } of cases) {
    const [id, item] = Object.entries(individuals)[0];
    if (item.values.method !== undefined) continue;
    for (const [method, options] of Object.entries(methods)) {
      const statuses = options.map(key => expected[id][key]);
      const selected = statuses.includes("entailed") ? "entailed" : statuses.includes("unknown") ? "unknown" : "refuted";
      const result = form.evaluate({ ...item.values, method });
      assert.deepEqual(Object.fromEntries(result.concepts.map(c => [c.concept, c.status])),
        { ...expected[id], SelectedOption: selected }, id + ": " + method);
    }
  }
}
