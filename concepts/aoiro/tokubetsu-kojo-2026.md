---
type: Tax Rule
title: 青色申告特別控除（2026年分まで・現行条文）
description: 現行の租税特別措置法25条の2では、正規の簿記で記帳しBS・PLを付けて期限内に申告すれば55万円、さらに優良な電子帳簿かe-Taxなら65万円、それ以外の青色申告者は10万円（いずれも所得額が上限）。2027年分からは別の条文になる。
tags: [所得税, 個人事業, 青色申告, 青色申告特別控除, 租税特別措置]
status: stable
generated: { by: "agent:claude", at: "2026-12-19T07:10:00Z" }
stale_after: "2027-01-01"
sources:
  - id: sochi-25-2
    resource: /sources/sochiho-25-2.md
    title: 租税特別措置法 第25条の2（現行・2026-12-01施行版）
  - id: sochikisoku-9-6
    resource: /sources/sochiho-kisoku-9-6.md
    title: 租税特別措置法施行規則 第9条の6（現行）
  - id: shokisoku-57
    resource: /sources/shotokuzeiho-shikokisoku-57.md
    title: 所得税法施行規則 第57条
  - id: denki-5-5
    resource: /sources/denchoho-kisoku-5-5.md
    title: 電子帳簿保存法施行規則 第5条第5項（現行）
  - id: shoho-67-1
    resource: /sources/shotokuzeiho-67-1.md
    title: 所得税法 第67条第1項
  - id: shoho-148-1
    resource: /sources/shotokuzeiho-148-1.md
    title: 所得税法 第148条第1項
  - id: shorei-195
    resource: /sources/shotokuzeiho-shikorei-195.md
    title: 所得税法施行令 第195条
  - id: shorei-197
    resource: /sources/shotokuzeiho-shikorei-197.md
    title: 所得税法施行令 第197条
  - id: shokisoku-65
    resource: /sources/shotokuzeiho-shikokisoku-65.md
    title: 所得税法施行規則 第65条
  - id: sochi-25-2-r2022
    resource: /sources/sochiho-25-2-r20220101.md
    title: 租税特別措置法 第25条の2（2022-01-01施行版）
  - id: fusoku-33
    resource: /sources/sochiho-fusoku-r8-12-33.md
    title: 所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条
  - id: mof
    resource: /sources/mof-r8-zeisei-kaisei.md
    title: 財務省「令和8年度税制改正」
x-jptax-tax: 所得税
x-jptax-taxpayer: 個人（居住者）
x-jptax-applies-to-tax-years: { until: 2026 }
x-jptax-law-revision-id: "332AC0000000026_20261201_508AC0000000012"
x-jptax-computation: /computations/aoiro-kojo.md
x-jptax-tiers:
  - amount: 650000
    paragraph: "4-2"
    cap: income_fudosan_jigyo
    all: [blue_return, "has_jigyo | has_fudosan_jigyo", "!cash_basis_67", double_entry, etax_on_time]
    source: sochi-25-2
  - amount: 650000
    paragraph: "4-1"
    cap: income_fudosan_jigyo
    all: [blue_return, "has_jigyo | has_fudosan_jigyo", "!cash_basis_67", double_entry, yuryo_denshi_choubo, bs_pl_attached, filed_on_time]
    source: sochi-25-2
  - amount: 550000
    paragraph: "3"
    cap: income_fudosan_jigyo
    all: [blue_return, "has_jigyo | has_fudosan_jigyo", "!cash_basis_67", double_entry, bs_pl_attached, filed_on_time]
    source: sochi-25-2
  - amount: 100000
    paragraph: "1"
    cap: income_fudosan_jigyo + income_sanrin
    all: [blue_return]
    source: sochi-25-2
---

# 要点

青色申告の承認を受けている人は、その年分の不動産所得・事業所得・山林所得の金額から、次の額を控除します。どの段も、**控除額と所得金額の合計額のいずれか低い方**です。[^sochi-25-2] 上の段から順に当てはめ、最初に当たった段を使います。

| 控除額 | 条件 |
|---|---|
| **65万円**（4項2号） | 55万円の記帳の条件を満たし、**申告期限までに e-Tax で**申告書とBS・PL等の情報を送信した。このときは6項の記載・添付・期限内提出の条件は適用されない[^sochi-25-2] [^sochikisoku-9-6] |
| **65万円**（4項1号） | 55万円の条件をすべて満たし、仕訳帳と総勘定元帳を**優良な電子帳簿**として最初から電磁的記録で備え付け・保存し、届出書を出している[^sochi-25-2] [^sochikisoku-9-6] [^denki-5-5] |
| **55万円**（3項・6項） | 不動産所得または事業所得を生ずべき**事業**を営み（所得税法67条1項の現金主義の特例を受ける人を除く）、帳簿を**正規の簿記**で記録して作成し、申告書に控除の記載と**BS・PL等を添付**して**期限内に提出**した[^sochi-25-2] [^sochikisoku-9-6] [^shokisoku-57] [^shoho-67-1] |
| **10万円**（1項） | 上の段に当たらない青色申告者[^sochi-25-2] |

# 条件の中身

- **正規の簿記**: 「一切の取引の内容を詳細に記録している場合」として財務省令が定めるのは、所得税法施行規則57条〜62条・64条のとおり記録し作成している場合です。[^sochikisoku-9-6] 57条は、一切の取引を正規の簿記の原則に従って整然かつ明りょうに記録し、その記録に基づいて貸借対照表と損益計算書を作ることを求めています。[^shokisoku-57] 58条〜62条・64条の中身（仕訳帳と総勘定元帳、決算と棚卸表、BS・PL など）は [青色申告の承認](aoiro-shinkoku.md) の「帳簿と決算」にまとめています。簡易な帳簿（規則56条1項ただし書）では57条〜59条・61条・64条によらないため、この段には当たりません。
- **優良な電子帳簿**: 対象の帳簿は仕訳帳と総勘定元帳です。[^sochikisoku-9-6] 要件は、訂正・削除の事実と内容を確認できること、通常の期間を過ぎた入力の事実を確認できること、関連する帳簿と相互に関連を確認できること、取引年月日・金額・取引先で検索でき、日付・金額は範囲指定、2つ以上の項目を組み合わせて検索できることです（電磁的記録の提示・提出の求めに応じられるときは検索の一部要件が外れます）。[^denki-5-5] あわせて届出書の提出が要ります。[^sochikisoku-9-6]
- **e-Tax**: 申告書の記載事項と、所得税法施行規則65条1項各号の書類（貸借対照表と損益計算書、所得の計算の明細書、純損失の計算の明細書）の記載事項を、申告期限までに送信します。[^sochikisoku-9-6] [^shokisoku-65]
- **現金主義の特例**: 所得税法67条1項は、小規模事業者として政令の要件に当たる青色申告者が、収入した金額と支出した費用で所得を計算できるとする規定です。これを受けている人は55万円・65万円の段から外れます。[^shoho-67-1] [^sochi-25-2] 政令の要件は、**前々年分の不動産所得と事業所得の合計（専従者給与の特例を当てずに計算）が300万円以下**であること、一度やめた人は再び受けるのに税務署長の承認を受けていることです。[^shorei-195] 受けるには、その年の3月15日まで（1月16日以後に業務を始めたときは開始から2か月以内）に届出書を出します。[^shorei-197]

青色申告者には、帳簿書類を備え付けて取引を記録し保存する義務もあります。[^shoho-148-1]

# 判定の実装

`x-jptax-tiers` の `all` は、[青色申告特別控除の額](../../computations/aoiro-kojo.md) の入力の名前です。`!` は「でない」、`|` は「どちらか」を表します。計算は上の段から順に判定し、条文出典を返します。

# 年分の注意

改正法の附則33条で、改正後の条文は**令和9年分（2027年分）以後**の所得税に適用され、**令和8年分以前は従前の例**（この条文）によります。[^fusoku-33] [^mof] したがってこの条文は2026年分まで使います（→ [2027-01-01施行版](tokubetsu-kojo-2027.md)）。e-Gov の過去の版では、25条の2の本文は 2022-01-01 施行版から今の版（2026-12-01施行版）まで同じです。[^sochi-25-2-r2022] [^sochi-25-2] どの版がどの年分に適用されたかは、各改正法の附則で確かめていません。

[^sochi-25-2]: 租税特別措置法 第25条の2（現行・2026-12-01施行版）
[^sochikisoku-9-6]: 租税特別措置法施行規則 第9条の6（現行）
[^shokisoku-57]: 所得税法施行規則 第57条
[^denki-5-5]: 電子帳簿保存法施行規則 第5条第5項（現行）
[^shoho-67-1]: 所得税法 第67条第1項
[^shoho-148-1]: 所得税法 第148条第1項
[^fusoku-33]: 所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条
[^mof]: 財務省「令和8年度税制改正」
[^shorei-195]: 所得税法施行令 第195条
[^shorei-197]: 所得税法施行令 第197条
[^shokisoku-65]: 所得税法施行規則 第65条
[^sochi-25-2-r2022]: 租税特別措置法 第25条の2（2022-01-01施行版）
