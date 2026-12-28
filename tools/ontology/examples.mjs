// 各例の入力と期待値は別のブロックにする。未回答と「いいえ」を区別する。
const individuals = {};
const expected = {};
export const examples = { individuals, expected };
function test(id, subject, values, results) {
  if (Object.hasOwn(individuals, id)) throw Error("テスト例の重複: " + id);
  const answers = Object.fromEntries(Object.entries(values).filter(([, v]) => v !== undefined));
  individuals[id] = { types: [subject], values: answers };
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
    SelectedOption: [small, pool, old, current, normal].every(v => v === no) ? no : pending,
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
purchase("missingCost", { acquisition_cost: undefined }, pending, pending, no, pending, pending);
purchase("staffAtLimit", {}, no, yes, no, yes, yes);
purchase("oldStaffOver", { acquired_on: "2026-03-31", employees: 501 }, no, yes, no, no, yes);
purchase("whiteReturn", { blue_return: false }, no, yes, no, no, yes);

// 同じ資産に処理を指定しても、個々の候補の判定は変わらない。
function choose(base, method, status) {
  test(base + "_" + method, "Asset", { ...individuals[base].values, method },
    { ...expected[base], SelectedOption: status });
}
choose("staffAtLimit", "shogaku", no);
choose("staffAtLimit", "ikkatsu", yes);
choose("staffAtLimit", "normal", yes);
choose("staffAtLimit", "chusho_tokurei", yes);
choose("poolLimit", "ikkatsu", no);
choose("poolLimit", "normal", yes);
choose("missingStaff", "chusho_tokurei", pending);
choose("missingDate", "chusho_tokurei", pending);
choose("missingCost", "ikkatsu", pending);
choose("staffLimit", "chusho_tokurei", no);
choose("old", "chusho_tokurei", yes);
choose("low", "shogaku", yes);

const bill = { business_expense: true, excluded_by_45: false, obligation: true, event_occurred: true, estimable: true };
test("fixed", "Expense", bill, { DebtFixed: yes, ExpenseCandidate: yes });
test("private", "Expense", { ...bill, excluded_by_45: true }, { DebtFixed: yes, ExpenseCandidate: no });
test("notYet", "Expense", { ...bill, event_occurred: false }, { DebtFixed: no, ExpenseCandidate: no });
test("missingAmount", "Expense", { ...bill, estimable: undefined }, { DebtFixed: pending, ExpenseCandidate: pending });
test("notEstimable", "Expense", { ...bill, estimable: false }, { DebtFixed: no, ExpenseCandidate: no });
test("noObligation", "Expense", { ...bill, obligation: false }, { DebtFixed: no, ExpenseCandidate: no });
test("unrelated", "Expense", { ...bill, business_expense: false }, { DebtFixed: yes, ExpenseCandidate: no });

test("half", "SharedExpense", { business_share_bp: 5000, separable: true },
  { MajorBusinessUse: no, MinorBusinessUse: yes, BlueRecordedUse: pending });
test("majority", "SharedExpense", { business_share_bp: 5001, separable: true, blue_return: false },
  { MajorBusinessUse: yes, MinorBusinessUse: no, BlueRecordedUse: no });
test("documented", "SharedExpense", { business_share_bp: 2500, blue_return: true, documented: true },
  { MajorBusinessUse: no, MinorBusinessUse: pending, BlueRecordedUse: yes });
test("halfUnknown", "SharedExpense", { business_share_bp: 5000 },
  { MajorBusinessUse: no, MinorBusinessUse: pending, BlueRecordedUse: pending });
test("halfInseparable", "SharedExpense", { business_share_bp: 5000, separable: false },
  { MajorBusinessUse: no, MinorBusinessUse: no, BlueRecordedUse: pending });
test("majorityUnknown", "SharedExpense", { business_share_bp: 5001, blue_return: true, documented: false },
  { MajorBusinessUse: pending, MinorBusinessUse: no, BlueRecordedUse: no });

const filing = {
  tax_year: 2026, blue_return: true, has_jigyo: true, has_fudosan_jigyo: false,
  cash_basis_67: false, double_entry: true, etax_on_time: false, bs_pl_attached: true,
  filed_on_time: true, yuryo_denshi_choubo: false, books_electronic: true,
  denshi_torihiki_measures: false, prior2_gross_revenue_jigyo: 10000000,
};
// 複数の段を渡した場合は、そのどれに当たるか未確定。
function blue(id, changes, ...possible) {
  const values = { ...filing, ...changes };
  const eligible = possible.map(tier => "Blue" + values.tax_year + "Tier" + tier);
  const tiers = {};
  for (const name of ["Blue2026Tier65", "Blue2026Tier55", "Blue2026Tier10",
    "Blue2027Tier75", "Blue2027Tier65", "Blue2027Tier10", "Blue2027Tier0"]) {
    tiers[name] = !eligible.includes(name) ? no : eligible.length === 1 ? yes : pending;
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
blue("otherYear", { tax_year: 2025 });
blue("missingRevenue", { tax_year: 2027, prior2_gross_revenue_jigyo: undefined }, 10, 0);
blue("missingMeasures", { tax_year: 2027, etax_on_time: true, denshi_torihiki_measures: undefined }, 75, 65);
blue("missingQuality", { yuryo_denshi_choubo: undefined }, 65, 55);
blue("missingDeadline", { filed_on_time: undefined }, 55, 10);
blue("latePaper", { filed_on_time: false }, 10);
blue("noApproval", { blue_return: false });
blue("paperBooks", { tax_year: 2027, etax_on_time: true, books_electronic: false, denshi_torihiki_measures: true }, 65);
blue("cashBasis", { tax_year: 2027, cash_basis_67: true, prior2_gross_revenue_jigyo: 10000001 }, 10);
const rental = { tax_year: 2027, has_jigyo: false, has_fudosan_jigyo: true, prior2_gross_revenue_jigyo: undefined };
blue("rentalAtLimit", { ...rental, prior2_gross_revenue_fudosan: 10000000 }, 10);
blue("rentalOver", { ...rental, prior2_gross_revenue_fudosan: 10000001 }, 0);
