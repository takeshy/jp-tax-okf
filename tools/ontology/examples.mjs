// 各例の入力と期待値は別のブロックにする。未回答と「いいえ」を区別する。
const individuals = {};
const expected = {};
export const examples = { individuals, expected };
function test(id, subject, values, results) {
  individuals[id] = { types: [subject], values };
  expected[id] = results;
}
const yes = "entailed", no = "refuted", pending = "unknown";
const asset = {
  acquisition_cost: 150000, acquired_on: "2026-04-01", lease_asset: false,
  useful_life_under_1_year: false, lent_not_main_business: false, blue_return: true,
  employees: 400, within_annual_cap: true,
};
function purchase(id, changes, small, pool, old, current, normal) {
  test(id, "Asset", { ...asset, ...changes }, {
    ShogakuAsset: small, IkkatsuOption: pool, ChushoBeforeReform: old,
    ChushoTokureiOption: current, NormalOption: normal,
  });
}
purchase("low", { acquisition_cost: 99999 }, yes, no, no, no, no);
purchase("boundary", { acquisition_cost: 100000 }, no, yes, no, yes, yes);
purchase("poolLimit", { acquisition_cost: 200000 }, no, no, no, yes, yes);
purchase("old", { acquired_on: "2026-03-31", acquisition_cost: 299999, employees: 500 }, no, no, yes, no, yes);
purchase("oldLimit", { acquired_on: "2026-03-31", acquisition_cost: 300000 }, no, no, no, no, yes);
purchase("new", { acquisition_cost: 399999 }, no, no, no, yes, yes);
purchase("newLimit", { acquisition_cost: 400000 }, no, no, no, no, yes);
purchase("staffLimit", { employees: 401 }, no, yes, no, no, yes);
purchase("lastDate", { acquired_on: "2029-03-31" }, no, yes, no, yes, yes);
purchase("expired", { acquired_on: "2029-04-01" }, no, yes, no, no, yes);
purchase("short", { useful_life_under_1_year: true, lent_not_main_business: true }, yes, no, no, no, no);
purchase("lease", { lease_asset: true }, no, no, no, no, no);
purchase("capExceeded", { within_annual_cap: false }, no, yes, no, no, yes);
purchase("capUnknown", { within_annual_cap: undefined }, no, yes, no, pending, yes);
purchase("missingStaff", { employees: undefined }, no, yes, no, pending, yes);
purchase("missingDate", { acquired_on: undefined }, no, yes, pending, pending, yes);

const bill = { business_expense: true, excluded_by_45: false, obligation: true, event_occurred: true, estimable: true };
test("fixed", "Expense", bill, { DebtFixed: yes, ExpenseCandidate: yes });
test("private", "Expense", { ...bill, excluded_by_45: true }, { DebtFixed: yes, ExpenseCandidate: no });
test("notYet", "Expense", { ...bill, event_occurred: false }, { DebtFixed: no, ExpenseCandidate: no });
test("missingAmount", "Expense", { ...bill, estimable: undefined }, { DebtFixed: pending, ExpenseCandidate: pending });

test("half", "SharedExpense", { business_share_bp: 5000, separable: true },
  { MajorBusinessUse: no, MinorBusinessUse: yes, BlueRecordedUse: pending });
test("majority", "SharedExpense", { business_share_bp: 5001, separable: true, blue_return: false },
  { MajorBusinessUse: yes, MinorBusinessUse: no, BlueRecordedUse: no });
test("documented", "SharedExpense", { business_share_bp: 2500, blue_return: true, documented: true },
  { MajorBusinessUse: no, MinorBusinessUse: pending, BlueRecordedUse: yes });

const filing = {
  tax_year: 2026, blue_return: true, has_jigyo: true, has_fudosan_jigyo: false,
  cash_basis_67: false, double_entry: true, etax_on_time: false, bs_pl_attached: true,
  filed_on_time: true, yuryo_denshi_choubo: false, books_electronic: true,
  denshi_torihiki_measures: false, prior2_gross_revenue_jigyo: 10000000,
};
function blue(id, changes, tier) {
  const values = { ...filing, ...changes };
  const eligible = "Blue" + values.tax_year + "Tier" + tier;
  const tiers = {};
  for (const name of ["Blue2026Tier65", "Blue2026Tier55", "Blue2026Tier10",
    "Blue2027Tier75", "Blue2027Tier65", "Blue2027Tier10", "Blue2027Tier0"]) {
    tiers[name] = name === eligible ? yes : no;
  }
  test(id, "BlueReturn", values, tiers);
}
blue("paper", {}, 55);
blue("quality", { yuryo_denshi_choubo: true }, 65);
blue("online", { etax_on_time: true, bs_pl_attached: false }, 65);
blue("simple", { double_entry: false }, 10);
blue("smallRevenue", { tax_year: 2027 }, 10);
blue("highRevenue", { tax_year: 2027, prior2_gross_revenue_jigyo: 10000001 }, 0);
blue("digital", { tax_year: 2027, etax_on_time: true }, 65);
blue("seamless", { tax_year: 2027, etax_on_time: true, denshi_torihiki_measures: true }, 75);
blue("otherYear", { tax_year: 2025 }, null);
test("missingRevenue", "BlueReturn", { ...filing, tax_year: 2027, prior2_gross_revenue_jigyo: undefined },
  { Blue2027Tier10: pending, Blue2027Tier0: pending });
