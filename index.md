---
okf_version: "0.3"
title: 日本の所得税（個人事業）判定ナレッジ 見本
description: 個人事業の必要経費・家事按分・減価償却（少額・一括・中小特例・定額法）・青色申告特別控除を、条件・金額・条文出典つきで束ねた見本。会計ソフトの判定根拠や、税の質問に答えるエージェントの参照先に使う。
license: CC-BY-4.0
x-jptax-scope: "所得税・個人事業者（居住者）"
x-jptax-law-as-of: "e-Gov法令API v2 の現行版。施行前の改正版と改正前の版は各写しの改正版IDで固定。2026-12-19取得"
---

# 概念

* 個人事業の所得税のオントロジー（[減価償却・少額資産](ontologies/asset.md)、[必要経費](ontologies/expense.md)、[家事按分](ontologies/shared-expense.md)、[青色申告特別控除](ontologies/blue-return.md)） - Accounting 用の判定定義と Local LLM Hub・LLM Hub 用のテスト。専門家未確認。
* [概念の一覧](concepts/) - 必要経費、家事関連費、減価償却、青色申告
* [計算](computations/) - 決められた手順で値を出す計算（処理区分の判定、定額法の償却費、青色申告特別控除の段）

# 出典

* [条文と通達の写し](sources/) - e-Gov法令APIと国税庁サイトから取得した本文、財務省の改正解説の抜粋
* [償却率表](references/data/teigaku-shokyakuritsu.json) - 耐用年数省令 別表第八（定額法）をe-Govから取り込んだ表

# 参考

* [README](README.md) - 構成、e-Govからの作り直し方、概念の足し方
