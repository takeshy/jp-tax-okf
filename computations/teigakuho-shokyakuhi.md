---
type: Attested Computation
title: 定額法の償却費
description: 平成19年4月1日以後に取得した資産の定額法の償却費を、取得価額・耐用年数（耐用年数表の行、年数、または償却率）・その年の使用月数・前年までの累積額・事業割合から計算し、取得価額−1円の限度を当てる。
tags: [所得税, 個人事業, 減価償却, 定額法]
status: stable
runtime: python
computation: /references/computations/teigakuho.py
parameters:
  - { name: acquisition_cost, type: integer, required: true }
  - { name: rate, type: string }
  - { name: useful_life, type: integer }
  - { name: asset, type: object }
  - { name: months_in_service, type: integer }
  - { name: accumulated, type: integer }
  - { name: business_ratio, type: string }
  - { name: intangible, type: boolean }
executor:
  resource: /references/skills/run-python.md
  receipt: [computation, code_sha256, data_sha256, params, result]
attester:
  resource: /references/attesters/recompute.py
generated: { by: "agent:claude", at: "2026-12-19T07:00:00Z" }
sources:
  - id: rule
    resource: /concepts/genka-shokyaku/teigakuho.md
    title: 定額法による償却
  - id: beppyo-8
    resource: /references/data/teigaku-shokyakuritsu.json
    title: 耐用年数省令 別表第八（定額法の償却率）
  - id: beppyo-1-6
    resource: /references/data/taiyo-nensu.json
    title: 耐用年数省令 別表第一〜第六（耐用年数表）
---

# 何を計算するか

[定額法による償却](../concepts/genka-shokyaku/teigakuho.md)の計算です。[^rule]

```
その年分の償却費 = 切り捨て(取得価額 × 償却率 × 月数 ÷ 12)
ただし 前年までの累積額 + その年分 ≦ 取得価額 − 1円（無形固定資産は取得価額）
必要経費算入額 = 切り捨て(その年分の償却費 × 事業割合)
```

| パラメータ | 意味 |
|---|---|
| `acquisition_cost` | 取得価額（円） |
| `asset` | 耐用年数表の行（例 `{"table": "別表第一", "row": 412}`）。渡すとその行の耐用年数を使う。見出しの行（耐用年数のない行）は受け付けない[^beppyo-1-6] |
| `useful_life` | 耐用年数（年）。渡すと別表第八から償却率を引く[^beppyo-8]。`asset` と両方渡したときは一致しないとエラー |
| `rate` | 定額法償却率を直接渡すとき（例 `"0.250"`）。`useful_life` より優先 |
| `months_in_service` | その年に業務に使った月数（1〜12、1月未満の端数は1月。既定12） |
| `accumulated` | 前年以前の償却費の累積額（円、既定0） |
| `business_ratio` | 事業に使う割合（0〜1、文字列。既定 `"1"`） |
| `intangible` | 無形固定資産なら true（限度が取得価額になる） |

結果は `rate`（使った償却率）、`depreciation`（その年分の償却費）、`expense`（必要経費算入額）、`book_value_after`（年末の未償却残高）、`capped_by_limit`（限度で減らしたか）、耐用年数を使ったときは `useful_life`、表の行を渡したときは `asset_row`（その行の内容）です。

# 例

取得価額30万円・耐用年数4年（別表第八の償却率0.250）・9月に使い始めた場合（9〜12月の4か月）:

```sh
python3 references/computations/run.py teigakuho '{"acquisition_cost": 300000, "useful_life": 4, "months_in_service": 4}'
```

表の行で渡すこともできます（別表第一の412行目、パーソナルコンピュータ4年）:

```sh
python3 references/computations/run.py teigakuho '{"acquisition_cost": 300000, "asset": {"table": "別表第一", "row": 412}, "months_in_service": 4}'
```

受領証には償却率表と耐用年数表のハッシュ（`data_sha256`）も入り、`recompute.py` は表が書き換えられていないことも確かめます。

# 範囲外

端数処理と、家事兼用資産の累積額の数え方は、定める条文・通達が見つかっていません（[概念](../concepts/genka-shokyaku/teigakuho.md)の「範囲外」を参照）。

[^rule]: 定額法による償却
[^beppyo-8]: 耐用年数省令 別表第八（定額法の償却率）
[^beppyo-1-6]: 耐用年数省令 別表第一〜第六（耐用年数表）
