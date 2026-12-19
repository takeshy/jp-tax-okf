---
type: Tax Rule
title: 青色申告特別控除（2027-01-01施行版・令和9年分以後）
description: 令和八年法律第十二号による改正後の租税特別措置法25条の2。正規の簿記でe-Taxで期限内に申告すると65万円、さらに電子帳簿の要件を満たすと75万円。55万円の段はなくなり、前々年の総収入金額が1000万円を超えると10万円控除も使えない。令和9年分以後に適用。
tags: [所得税, 個人事業, 青色申告, 青色申告特別控除, 租税特別措置, 改正]
status: stable
generated: { by: "agent:claude", at: "2026-12-19T07:10:00Z" }
sources:
  - id: sochi-25-2-r2027
    resource: /sources/sochiho-25-2-r20270101.md
    title: 租税特別措置法 第25条の2（2027-01-01施行版）
  - id: sochikisoku-9-6-r2027
    resource: /sources/sochiho-kisoku-9-6-r20270101.md
    title: 租税特別措置法施行規則 第9条の6（2027-01-01施行版）
  - id: denki-5-4-r2027
    resource: /sources/denchoho-kisoku-5-4-r20270101.md
    title: 電子帳簿保存法施行規則 第5条第4項（2027-01-01施行版）
  - id: denki-5-5-r2027
    resource: /sources/denchoho-kisoku-5-5-r20270101.md
    title: 電子帳簿保存法施行規則 第5条第5項（2027-01-01施行版）
  - id: shokisoku-57
    resource: /sources/shotokuzeiho-shikokisoku-57.md
    title: 所得税法施行規則 第57条
  - id: fusoku-1
    resource: /sources/sochiho-fusoku-r8-12-1.md
    title: 租税特別措置法 附則（令和八年法律第十二号）第1条
  - id: kokuji-r7-2
    resource: /sources/nta-kokuji-r7-2.md
    title: 国税庁告示第2号（令和7年3月31日）
  - id: fusoku-33
    resource: /sources/sochiho-fusoku-r8-12-33.md
    title: 所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条
  - id: mof
    resource: /sources/mof-r8-zeisei-kaisei.md
    title: 財務省「令和8年度税制改正」
x-jptax-tax: 所得税
x-jptax-taxpayer: 個人（居住者）
x-jptax-applies-to-tax-years: { from: 2027 }
x-jptax-law-revision-id: "332AC0000000026_20270101_508AC0000000012"
x-jptax-revision-status: UnEnforced
x-jptax-effective-from: "2027-01-01"
x-jptax-computation: /computations/aoiro-kojo.md
x-jptax-tiers:
  - amount: 750000
    paragraph: "5"
    cap: income_fudosan_jigyo
    all: [blue_return, "has_jigyo | has_fudosan_jigyo", "!cash_basis_67", double_entry, etax_on_time, books_electronic, "yuryo_denshi_choubo | denshi_torihiki_measures"]
    source: sochi-25-2-r2027
  - amount: 650000
    paragraph: "4"
    cap: income_fudosan_jigyo
    all: [blue_return, "has_jigyo | has_fudosan_jigyo", "!cash_basis_67", double_entry, etax_on_time]
    source: sochi-25-2-r2027
  - amount: 0
    paragraph: "2"
    all: [blue_return, "!cash_basis_67", "(has_fudosan_jigyo & prior2_gross_revenue_fudosan > 10000000) | (has_jigyo & prior2_gross_revenue_jigyo > 10000000)"]
    note: 上の段に当たらず、前々年分の総収入金額が1000万円超なら10万円控除も適用されない
    source: sochi-25-2-r2027
  - amount: 100000
    paragraph: "1"
    cap: income_fudosan_jigyo + income_sanrin
    all: [blue_return]
    source: sochi-25-2-r2027
---

# 要点

2027-01-01 施行の第25条の2です。[^sochi-25-2-r2027] 施行日は附則1条5号ロで令和9年1月1日とされ、[^fusoku-1] 改正法の附則33条で**令和9年分（2027年分）以後の所得税に適用**され、令和8年分以前は従前の例によります。[^fusoku-33] 財務省の資料も同じです。[^mof]

上の段から順に当てはめ、最初に当たった段を使います。どの段も、控除額と所得金額の合計額のいずれか低い方です。[^sochi-25-2-r2027]

| 控除額 | 条件 |
|---|---|
| **75万円**（5項・新設） | 65万円の条件を満たし、仕訳帳と総勘定元帳を最初から電磁的記録で備え付け・保存し、さらに (1) 優良な電子帳簿の要件を満たして届出書を出しているか、(2) 電子取引の記録を特定電子計算機処理システムで要件どおり保存して届出書を出している[^sochi-25-2-r2027] [^sochikisoku-9-6-r2027] |
| **65万円**（4項・7項） | 不動産所得または事業所得を生ずべき事業を営み（所得税法67条1項の適用者を除く）、正規の簿記で記録・作成し[^shokisoku-57]、**申告期限までに e-Tax で**申告書とBS・PL等の情報を送信した[^sochi-25-2-r2027] [^sochikisoku-9-6-r2027] |
| **55万円** | **なくなる**（e-Tax を使わない正規の簿記の段がない） |
| **0円**（2項） | 上の段に当たらず、事業を営む人で、**前々年分の不動産所得または事業所得の総収入金額が1000万円を超える**とき。10万円控除も適用されない[^sochi-25-2-r2027] |
| **10万円**（1項） | 上の段に当たらない青色申告者[^sochi-25-2-r2027] |

# 75万円の電子帳簿の要件

- **優良な電子帳簿（5項1号）**: 電子帳簿保存法施行規則5条4項の要件です。中身は現行の5条5項と同じで、訂正・削除の履歴、遅れた入力の確認、帳簿間の関連、取引年月日・金額・取引先での検索などです。[^denki-5-4-r2027] [^sochikisoku-9-6-r2027]
- **電子取引の保存（5項2号）**: 特定電子計算機処理システム（訂正・削除の履歴が残るか訂正・削除ができないもので、国税庁長官の基準に適合するもの）を事業に使い、電子取引の取引情報をそのシステムで要件どおり保存することです。[^sochikisoku-9-6-r2027] [^denki-5-5-r2027] 届出書の提出も要ります。[^sochikisoku-9-6-r2027]
- **国税庁長官の基準**: 令和9年1月1日から適用される国税庁告示で、次のどちらかの電子取引の記録を、5条5項各号の要件を満たして保存できる機能を持つこととされています。[^kokuji-r7-2]
  1. デジタル庁が管理する仕様に従って提供された、仕入明細書または適格請求書（インボイス）の記載事項の電子取引の記録
  2. 銀行など金融機関の預金・貯金口座の、本人の委託による振込などの資金移動の取引の記録

# 判定の実装

[青色申告特別控除の額](../../computations/aoiro-kojo.md) は、`tax_year` が2027以上ならこの段の表で判定します。

# 会計ソフトでの影響

- 紙で申告すると、正規の簿記でも10万円控除になり、前々年の総収入金額が1000万円を超えると控除がなくなります。e-Tax 送信用のデータを書き出せるかが、控除額に直結します。
- 75万円には、訂正・削除の履歴を残す、または電子取引データを特定のシステムで保存する作りが要ります。

# 範囲外

- 2項は「次の各号に掲げる者の区分に応じ当該各号に定める要件を満たすもの」とだけ書いていて、不動産所得と事業所得の両方の事業を営む人が、両方の号の要件を満たす必要があるのか、どちらかでよいのかは条文からは決まりません。これを示した通達も見つかりませんでした。計算は、どちらかが1000万円を超えれば制限されるとして扱い、そう `notes` に書きます。

[^sochi-25-2-r2027]: 租税特別措置法 第25条の2（2027-01-01施行版）
[^sochikisoku-9-6-r2027]: 租税特別措置法施行規則 第9条の6（2027-01-01施行版）
[^denki-5-4-r2027]: 電子帳簿保存法施行規則 第5条第4項（2027-01-01施行版）
[^denki-5-5-r2027]: 電子帳簿保存法施行規則 第5条第5項（2027-01-01施行版）
[^shokisoku-57]: 所得税法施行規則 第57条
[^fusoku-1]: 租税特別措置法 附則（令和八年法律第十二号）第1条
[^fusoku-33]: 所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条
[^mof]: 財務省「令和8年度税制改正」
[^kokuji-r7-2]: 国税庁告示第2号（令和7年3月31日）
