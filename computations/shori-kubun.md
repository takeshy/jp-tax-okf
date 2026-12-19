---
type: Attested Computation
title: 減価償却資産の処理区分の判定
description: 取得価額・取得日・青色かどうか・従業員数・その年の中小特例の使用額から、使える処理（少額・一括・中小特例・通常償却）を条文出典つきで列挙する。
tags: [所得税, 個人事業, 減価償却, 判定]
status: stable
runtime: python
computation: /references/computations/shori_kubun.py
parameters:
  - { name: acquisition_cost, type: integer, required: true }
  - { name: acquired_on, type: date, required: true }
  - { name: lease_asset, type: boolean }
  - { name: useful_life_under_1_year, type: boolean }
  - { name: lent_not_main_business, type: boolean }
  - { name: blue_return, type: boolean }
  - { name: employees, type: integer }
  - { name: tokurei_used_this_year, type: integer }
  - { name: business_months_this_year, type: integer }
executor:
  resource: /references/skills/run-python.md
  receipt: [computation, code_sha256, params, result]
attester:
  resource: /references/attesters/recompute.py
generated: { by: "agent:claude", at: "2026-12-19T05:00:00Z" }
stale_after: "2027-01-01"
sources:
  - id: procedure
    resource: /concepts/genka-shokyaku/shori-kubun.md
    title: 減価償却資産の処理区分（手順）
---

# 何を計算するか

[処理区分の手順](../concepts/genka-shokyaku/shori-kubun.md)を、そのまま実行できる形にしたものです。[^procedure]

| パラメータ | 意味 |
|---|---|
| `acquisition_cost` | 取得価額（円）。税込・税抜は利用側の経理方式に合わせる |
| `acquired_on` | 取得日（YYYY-MM-DD） |
| `lease_asset` | リース資産なら true |
| `useful_life_under_1_year` | 使用可能期間が1年未満なら true |
| `lent_not_main_business` | 主要な業務以外の貸付けに使うなら true |
| `blue_return` | 青色申告の承認を受けているなら true |
| `employees` | 常時使用する従業員の数 |
| `tokurei_used_this_year` | その年に中小特例で既に経費にした取得価額の合計（円） |
| `business_months_this_year` | 業務を始めた年・やめた年の営業月数（1〜12、既定12） |

結果は `options`（使える処理の一覧。各項目に `method`、`mandatory`、`cite`）と `notes`（限度超過などの説明）です。中小特例は取得日で新旧の基準（2026-04-01以後は40万円・400人、2020-04-01〜2026-03-31は30万円・500人）を使い分け、`price_limit` に使った基準額を返します。2020-03-31以前の取得は中小特例を判定せず、`notes` にそう書きます。

`acquisition_cost` は、その人の経理方式で計算した取得価額を渡します（税抜経理なら税抜、税込経理と消費税の免税事業者は税込）。国税庁の通達がこの扱いです（[少額の減価償却資産](../concepts/genka-shokyaku/shogaku-10man.md) の「消費税の扱い」）。

# 例

```sh
python3 references/computations/run.py shori_kubun '{"acquisition_cost": 150000, "acquired_on": "2026-06-01", "blue_return": true, "employees": 1}'
```

→ `ikkatsu`、`chusho_tokurei`、`normal` の3つが選べる、という結果になります。

[^procedure]: 減価償却資産の処理区分（手順）
