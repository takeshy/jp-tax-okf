// 判定に必要な事実と出典を明示する。計算や未入力の値の補完は行わない。
import { methods } from "./asset-method.mjs";
import { readFileSync } from "node:fs";

const properties = {};
const concepts = {};
const sources = {};
export const schema = {
  format: "onto-schema/1",
  prefix: "https://github.com/takeshy/jp-tax-okf#",
  title: "個人事業の所得税（jp-tax-okf・参考判定）",
  properties, concepts, sources,
};

const yes = (property, value = true) => ({ op: "hasValue", property, value });
const range = (property, range) => ({ op: "dataSome", property, range });
const all = (...of) => ({ op: "intersection", of });
const any = (...of) => ({ op: "union", of });
const not = of => ({ op: "not", of });

function subject(name, label, fields) {
  concepts[name] = { label, properties: Object.keys(fields) };
  for (const [key, field] of Object.entries(fields)) {
    const [type, label] = Array.isArray(field) ? field : ["boolean", field];
    const spec = { type, label, functional: true };
    if (properties[key] && JSON.stringify(properties[key]) !== JSON.stringify(spec))
      throw Error("項目定義の重複: " + key);
    properties[key] = spec;
  }
  return (id, label, refs, ...conditions) => {
    for (const ref of refs) {
      const resource = "Knowledge/jp-tax-okf/sources/" + ref + ".md";
      const text = readFileSync(new URL("../../sources/" + ref + ".md", import.meta.url), "utf8");
      const title = JSON.parse(text.match(/^title: (".*")\r?$/m)?.[1] ?? "null");
      if (!title) throw Error("出典名を確認してください: " + ref);
      sources[ref] = { title, resource };
    }
    // onto-ts-core は JSON-LD の同値条件に subClassOf の親を含める。
    concepts[id] = { label, subClassOf: [name], equivalentTo: conditions, sources: refs };
  };
}

const blue = "青色申告の承認を受け、青色申告するか";
const asset = subject("Asset", "業務に使った減価償却資産（処理の候補）", {
  acquisition_cost: ["integer", "1単位の取得価額（円）"],
  acquired_on: ["date", "取得日"],
  lease_asset: "リース資産か",
  useful_life_under_1_year: "使用可能期間が1年未満か",
  lent_not_main_business: "主要な業務以外の貸付け用か",
  blue_return: blue,
  employees: ["integer", "常時使用する従業員数（人）"],
  within_annual_cap: "今回分を含め年300万円以内か（開廃業年は月割り）",
});
const cost = bounds => range("acquisition_cost", bounds);
const notLeased = yes("lease_asset", false);
const notLent = yes("lent_not_main_business", false);
const short = yes("useful_life_under_1_year");
const small = any(short, all(notLent, cost({ lt: 100000 })));
const depreciable = all(notLeased, cost({ gt: 0 }), not(small));
const ordinary = [notLeased, notLent, not(short)];
const s138 = "shotokuzeiho-shikorei-138";
asset("ShogakuAsset", "少額資産等の全額経費算入", [s138],
  notLeased, cost({ gt: 0 }), small);
asset("IkkatsuOption", "一括償却の候補", [s138, "shotokuzeiho-shikorei-139"],
  ...ordinary, cost({ gte: 100000, lt: 200000 }));
asset("NormalOption", "通常の減価償却の候補", [s138, "shotokuzeiho-49-1"], depreciable);
for (const [id, from, until, limit, staff, revision] of [
  ["ChushoBeforeReform", "2020-04-01", "2026-03-31", 300000, 500, "-r20260101"],
  ["ChushoTokureiOption", "2026-04-01", "2029-03-31", 400000, 400, ""],
]) {
  asset(id, "中小事業者の特例の候補（" + from + "〜" + until + " 取得）", [
    s138, "sochiho-28-2" + revision, "sochiho-shikorei-18-5" + revision,
    "sochiho-fusoku-r8-12-35", "sochiho-shikorei-fusoku-r8-98-9",
  ], ...ordinary, yes("blue_return"), yes("within_annual_cap"),
  range("acquired_on", { gte: from, lte: until }),
  cost({ gte: 100000, lt: limit }), range("employees", { gte: 0, lte: staff }));
}

// 処理の候補は複数成立し得る。確認したい処理だけを単一選択にする。
concepts.AssetMethod = { label: "確認する処理区分", oneOf: Object.keys(methods) };
properties.method = {
  label: "確認する処理", type: "object", range: "AssetMethod", functional: true, multiple: false,
};
concepts.Asset.properties.push("method");
const candidates = Object.values(methods).flat();
const methodSources = [...new Set(candidates.flatMap(id => concepts[id].sources))];
asset("SelectedOption", "選んだ処理が候補に含まれる", methodSources,
  any(...Object.entries(methods).map(([value, options]) =>
    all(yes("method", value), options.length === 1 ? options[0] : any(...options)))));

const expense = subject("Expense", "必要経費（一般の業務費用・債務確定の確認）", {
  business_expense: "その年の収入に直接必要な費用またはその年の業務上の費用か",
  excluded_by_45: "所得税法45条の不算入項目に該当するか（例外を除く）",
  obligation: "年末までに債務が成立したか",
  event_occurred: "年末までに給付の原因となる事実が発生したか",
  estimable: "年末までに金額を合理的に算定できたか",
});
const debt = [yes("obligation"), yes("event_occurred"), yes("estimable")];
const debtSources = ["shotokuzeiho-37", "kihon-tsutatsu-37-1-37-2"];
expense("DebtFixed", "債務確定の3要件", debtSources, ...debt);
expense("ExpenseCandidate", "必要経費の候補（償却費・特例を除く）",
  [...debtSources, "shotokuzeiho-45-1"], yes("business_expense"), yes("excluded_by_45", false), ...debt);

const shared = subject("SharedExpense", "家事関連費（業務分だけを判定）", {
  business_share_bp: ["integer", "業務に必要な割合（0.01%単位、50%なら5000）"],
  separable: "業務に必要な部分を明らかに区分できるか",
  blue_return: blue,
  documented: "取引記録等から業務に直接必要な部分が明らかか",
});
const share = (gt, lte) => range("business_share_bp", { gt, lte });
const sharedSources = ["shotokuzeiho-45-1", "shotokuzeiho-shikorei-96", "kihon-tsutatsu-45-1-45-2"];
shared("MajorBusinessUse", "業務が主で区分可能（令96条1号）", sharedSources,
  share(5000, 10000), yes("separable"));
shared("MinorBusinessUse", "50%以下でも区分可能（通達45－2ただし書）", sharedSources,
  share(0, 5000), yes("separable"));
shared("BlueRecordedUse", "青色申告の記録で明らかな部分（令96条2号）", sharedSources,
  yes("blue_return"), yes("documented"));

const filing = subject("BlueReturn", "青色申告特別控除（2026・2027年分の上限区分）", {
  tax_year: ["integer", "申告の対象年（2026 または 2027）"],
  blue_return: blue,
  has_jigyo: "事業所得を生ずべき事業を営むか",
  has_fudosan_jigyo: "不動産所得を生ずべき事業を事業的規模で営むか",
  cash_basis_67: "現金主義の特例の適用を受けるか",
  double_entry: "正規の簿記等の要件を満たすか",
  etax_on_time: "申告書と決算書等の情報を期限内にe-Taxで送信したか",
  bs_pl_attached: "控除の記載・貸借対照表と損益計算書等の添付があるか（2026年）",
  filed_on_time: "期限内に申告したか（2026年）",
  yuryo_denshi_choubo: "優良な電子帳簿の保存・届出要件を満たすか",
  books_electronic: "仕訳帳・総勘定元帳を最初から電子保存しているか（2027年）",
  denshi_torihiki_measures: "デジタルシームレス保存・届出要件を満たすか（2027年）",
  prior2_gross_revenue_jigyo: ["integer", "前々年の事業の総収入金額（円、2027年判定用）"],
  prior2_gross_revenue_fudosan: ["integer", "前々年の不動産の総収入金額（円、2027年判定用）"],
});
const base = all(any(yes("has_jigyo"), yes("has_fudosan_jigyo")), yes("cash_basis_67", false), yes("double_entry"));
const electronic = yes("etax_on_time");
const quality = yes("yuryo_denshi_choubo");
const paper = all(yes("bs_pl_attached"), yes("filed_on_time"));
const oldMain = all(base, any(electronic, paper));
const oldPremium = any(electronic, quality);
const newMain = all(base, electronic);
const newPremium = all(yes("books_electronic"), any(quality, yes("denshi_torihiki_measures")));
const limited = all(yes("cash_basis_67", false), any(
  all(yes("has_jigyo"), range("prior2_gross_revenue_jigyo", { gt: 10000000 })),
  all(yes("has_fudosan_jigyo"), range("prior2_gross_revenue_fudosan", { gt: 10000000 })),
));
function tier(year, amount, ...conditions) {
  const revision = year === 2026 ? "" : "-r20270101";
  filing("Blue" + year + "Tier" + amount, year + "年分・" + (amount ? "最高" + amount + "万円の候補" : "10万円の段の制限に該当"),
    ["sochiho-25-2" + revision, "sochiho-kisoku-9-6" + revision, "sochiho-fusoku-r8-12-33"],
    yes("tax_year", year), yes("blue_return"), ...conditions);
}
tier(2026, 65, oldMain, oldPremium);
tier(2026, 55, oldMain, not(oldPremium));
tier(2026, 10, not(oldMain));
tier(2027, 75, newMain, newPremium);
tier(2027, 65, newMain, not(newPremium));
tier(2027, 10, not(newMain), not(limited));
tier(2027, 0, not(newMain), limited);
