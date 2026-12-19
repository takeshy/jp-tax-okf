---
type: Attested Computation
title: 青色申告特別控除の額
description: 年分と、記帳・申告の方法などの事実から、青色申告特別控除の段（75万・65万・55万・10万・0円）と控除額を、条文出典つきで出す。2027年分以後は改正後の条文で判定する。
tags: [所得税, 個人事業, 青色申告, 青色申告特別控除, 判定]
status: stable
runtime: python
computation: /references/computations/aoiro_kojo.py
parameters:
  - { name: tax_year, type: integer, required: true }
  - { name: blue_return, type: boolean }
  - { name: has_jigyo, type: boolean }
  - { name: has_fudosan_jigyo, type: boolean }
  - { name: cash_basis_67, type: boolean }
  - { name: double_entry, type: boolean }
  - { name: bs_pl_attached, type: boolean }
  - { name: filed_on_time, type: boolean }
  - { name: etax_on_time, type: boolean }
  - { name: books_electronic, type: boolean }
  - { name: yuryo_denshi_choubo, type: boolean }
  - { name: denshi_torihiki_measures, type: boolean }
  - { name: prior2_gross_revenue_fudosan, type: integer }
  - { name: prior2_gross_revenue_jigyo, type: integer }
  - { name: income_fudosan_jigyo, type: integer }
  - { name: income_sanrin, type: integer }
executor:
  resource: /references/skills/run-python.md
  receipt: [computation, code_sha256, params, result]
attester:
  resource: /references/attesters/recompute.py
generated: { by: "agent:claude", at: "2026-12-19T06:30:00Z" }
stale_after: "2027-01-01"
sources:
  - id: rule-2026
    resource: /concepts/aoiro/tokubetsu-kojo-2026.md
    title: 青色申告特別控除（2026年分まで）
  - id: rule-2027
    resource: /concepts/aoiro/tokubetsu-kojo-2027.md
    title: 青色申告特別控除（令和9年分以後）
---

# 何を計算するか

`tax_year` が2026以下なら[現行条文の段](../concepts/aoiro/tokubetsu-kojo-2026.md)、2027以上なら[改正後の段](../concepts/aoiro/tokubetsu-kojo-2027.md)を、上から順に当てはめます。[^rule-2026] [^rule-2027] 各段の条件は、それぞれの概念の `x-jptax-tiers` と同じです。

| パラメータ | 意味 |
|---|---|
| `tax_year` | 年分（例 2026） |
| `blue_return` | 青色申告の承認を受けている |
| `has_jigyo` / `has_fudosan_jigyo` | 事業所得を生ずべき事業／不動産所得を生ずべき事業（事業的規模）を営む |
| `cash_basis_67` | 所得税法67条1項（現金主義の特例）の適用を受ける |
| `double_entry` | 所得税法施行規則57〜62条・64条のとおり記録し作成している（正規の簿記） |
| `bs_pl_attached` / `filed_on_time` | 申告書に控除の記載とBS・PL等を添付した／期限内に提出した（2026年分まで） |
| `etax_on_time` | 期限内に e-Tax で申告書とBS・PL等の情報を送信した |
| `books_electronic` | 仕訳帳・総勘定元帳を最初から電磁的記録で備え付け・保存している（2027年分以後） |
| `yuryo_denshi_choubo` | 優良な電子帳簿の要件を満たし、届出書を出している |
| `denshi_torihiki_measures` | 特定電子計算機処理システムで電子取引の記録を保存し、届出書を出している（2027年分以後） |
| `prior2_gross_revenue_fudosan` / `_jigyo` | 前々年分の不動産所得／事業所得の総収入金額（円、2027年分以後） |
| `income_fudosan_jigyo` / `income_sanrin` | 控除前の不動産所得＋事業所得の金額／山林所得の金額（円） |

これらの事実が成り立つかの判断（たとえばソフトが優良な電子帳簿の要件を満たすか）は、利用側が行います。

結果は `rules`（使った条文の版）、`paragraph`（25条の2の項）、`tier`（段の額）、`amount`（控除額）、`cite`、`notes` です。

# 例

```sh
python3 references/computations/run.py aoiro_kojo '{"tax_year": 2027, "blue_return": true, "has_jigyo": true, "double_entry": true, "bs_pl_attached": true, "filed_on_time": true, "income_fudosan_jigyo": 3000000}'
```

→ 2027年分は e-Tax でないので65万円の段に当たらず、10万円になります（2026年分なら55万円）。

[^rule-2026]: 青色申告特別控除（2026年分まで）
[^rule-2027]: 青色申告特別控除（令和9年分以後）
