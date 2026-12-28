# tax-okf（見本）

日本の所得税のうち、個人事業の **必要経費・家事按分・減価償却・青色申告特別控除** を、条件・金額・条文出典つきで束ねた [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format) のバンドルです。

ねらいは、条文を「読める形のまま持ち歩く」ことではなく、**判定に使える単位（概念）にコンパイルし、各判定から条文の一字一句までたどれる**ようにすることです。会計ソフトの判定根拠にも、税の質問に答えるエージェントの参照先にも使えます。

> **注意（2026-12-19 時点）**
>
> - これは見本です。税理士などの人による確認はまだ受けていません（どの概念にも `verified` がなく、OKF の信頼度は unverified です）。申告の判断に使う前に、条文と専門家で確かめてください。
> - `sources/` の条文の写し58件と、耐用年数省令の別表（第一〜第六の耐用年数表、第八の償却率表）は、2026-12-19 に e-Gov 法令API の条文と照合し、すべて一字一句一致しました（施行前・過去の改正版は、その版に固定して照合）。
> - 通達の写し6件（所得税基本通達、措置法通達、消費税の経理の通達）、告示2件（国税庁告示、財務大臣の告示）、国税庁の案内2件は、2026-12-19 に `python3 tools/check_circulars.py` で国税庁・財務省の実際のページ（HTML と PDF）と照合し、本文がそのまま含まれることを確かめました。国税庁の案内（タックスアンサー、申告の手引き）は法令でも通達でもなく、`type: NTA Guidance` として区別しています。
> - 2027-01-01 施行の青色申告特別控除の改正が「令和9年分以後の所得税」に適用されることは、改正法の附則33条で確かめました。この条は e-Gov の抄録に入っていないため、衆議院の制定法律のページから写し、同じツールでページと照合しています。

## 判定例を読む

各ノートの冒頭で、一つの項目だけを変えた3例を比較できます。表の下には、未回答の例を判定したときの条件を示す Mermaid 図と、根拠の条文・通達へのリンクがあります。図は左から右へ読みます。途中の「成立」「不成立」は個々の条件の結果です。全体の判定は右端にあります。

| 判定ノート | 例で変える項目 |
|---|---|
| [減価償却・少額資産](ontologies/asset.md) | 常時使用する従業員数を未回答・400人・401人で比較 |
| [必要経費](ontologies/expense.md) | 年末までに金額を合理的に算定できたか |
| [家事按分](ontologies/shared-expense.md) | 業務割合が50%のとき、業務分を明らかに区分できるか |
| [青色申告特別控除](ontologies/blue-return.md) | 2027年分でデジタルシームレス保存・届出の要件を満たすか |

ほかの例を図で確認するには、`npx onto-ts-studio` で [onto-ts Studio](https://github.com/takeshy/onto-ts/blob/main/guides/jp-tax-okf.md) を起動し、`ontologies/` のノートを開きます。図解の全体図でテスト結果を選ぶと、その例の判定をたどれます。

### 減価償却の処理を一つ選んで確認する

Accounting または Studio で [減価償却・少額資産](ontologies/asset.md) を開き、判定フォームの「確認する処理」で一つ選びます。既存の候補一覧に加えて、「選んだ処理が候補に含まれる」を確認できます。例えば `poolLimit_ikkatsu` と `poolLimit_normal` の2例は取得価額が同じ20万円で、一括償却なら不成立、通常償却なら成立です。

この入力は `owl:oneOf` で [処理区分の計算](computations/shori-kubun.md)と同じ4つの値（`shogaku`、`ikkatsu`、`chusho_tokurei`、`normal`）に限定しています。未回答のままでも各候補を判定できます。候補が複数ある場合の有利不利は扱いません。

**更新の順序**　`onto-ts` 1.0.0 を使う旧版の Accounting は列挙を読み込めません。先に Accounting を 0.10.0 以降に更新し、その後で税務ルールを取り込んでください。

## Accounting で判定する

1. [Releases](https://github.com/takeshy/jp-tax-okf/releases/latest) の `jp-tax-okf-ontology.zip` を Vault のルートに展開します。Accounting 0.10.0 以降では、帳簿管理の「税務ルールを取り込む」でも同じ配置になります。
2. `Knowledge/jp-tax-okf/ontologies/` には [減価償却・少額資産](ontologies/asset.md)、[必要経費](ontologies/expense.md)、[家事按分](ontologies/shared-expense.md)、[青色申告特別控除](ontologies/blue-return.md) の4つの定義が入ります。`Knowledge/jp-tax-okf/index.md` からは判定ノート、概念の解説、計算方法、出典を開けます。
3. [Accounting](https://github.com/takeshy/obsidian-accounting) の「ルールで判定」から分野を選び、確認できた項目だけ回答します。「出典」から条文や通達を開けます。判定に AI や Python は不要です。
4. Local LLM Hub・LLM Hub・Gemini Helper の「知識」→「＋」から判定ノートを選びます。OKF を有効にして参照先を既定の `Knowledge` にすると、「OKF」から「日本の所得税（個人事業）」の資料も選べます。「オントロジーをテスト」で事例を1件ずつ切り替えられます。

例えば減価償却資産の取得価額を 150000 円、取得日を 2026-04-01 とし、リース・使用可能期間1年未満・主要業務以外の貸付け用をすべて「いいえ」、青色申告と年の限度内を「はい」にします。従業員数が空欄の間は改正後の中小特例が「未確定」、400 人なら「該当」、401 人なら「非該当」です。

| 対象 | 判定する内容 | 別途確認すること |
|---|---|---|
| 業務用の減価償却資産 | 少額・一括・通常・中小特例の候補。特例は取得日が 2020-04-01〜2029-03-31 の範囲 | 取得単位、業務供用、年の限度の残額、適用手続き。複数の候補を併用できるとは限りません |
| 必要経費 | 一般の費用の債務確定と不算入項目の確認 | 償却費や現金主義等の特例、45条の不算入項目に当たるか |
| 家事関連費 | 業務分の区分、通達の取扱い、青色申告の記録による確認 | 按分基準と実際の金額。業務割合が 50% なら Accounting には 50、テストの business_share_bp には 5000 と入力 |
| 青色申告特別控除 | 2026年分と2027年分の上限区分 | 所得による限度、保存・届出の要件。複数事業の2027年分の制限には未確認の解釈を含みます |

機械的なテストは、専門家による税務上の確認とは別です。対象外の期間に表示される「非該当」は、その期間の制度についての結論には使えません。金額の計算は [計算の一覧](computations/index.md) を参照してください。

### 配布用 ZIP を作る

Node.js 22.18 以上、Python 3、PyYAML を使います。保存済み PDF の照合には日本語を扱える Poppler の `pdftotext` が必要です。

```sh
npm ci --prefix tools/ontology --ignore-scripts
python3 tools/package_ontology.py
```

生成物は `dist/jp-tax-okf-ontology.zip` です。バンドル検査とテストを通してから、判定定義と閲覧用の OKF（概念・計算の解説、出典、表データ、目次、履歴、ライセンス）を収録します。Python の計算プログラムは含みません。

生成・検証には `onto-ts-core` 1.3.1 を使います。JSON-LD を検証し、配布版の64例・357項目について、直接判定と `DecisionForm` 経由の判定をそれぞれ期待値と照合します。18種類の判定すべてに「該当」「非該当」「未確定」の例が必要です。収録例のほかに、減価償却の処理を指定していない20例それぞれで4つの処理を選んだ結果を確認します。

判定条件は `tools/ontology/rules.mjs`、処理の選択肢は `asset-method.mjs`、入力と期待値は `examples.mjs`、図に使う例の組み合わせは `diagrams.mjs` で変更します。条文の収録内容が変わった場合は、条件と期待値も見直してください。

```sh
npm run build --prefix tools/ontology  # 配布用の4ノートを再生成する
npm test --prefix tools/ontology       # 判定の検証とノートの再生成漏れの確認
```

隣に `obsidian-accounting` をチェックアウトして依存を導入してある場合は、ZIP の取り込みと全事例の判定を Accounting 側でも検証できます。

```sh
(cd ../obsidian-accounting && JP_TAX_OKF_ZIP=../jp-tax-okf/dist/jp-tax-okf-ontology.zip npm test)
```

GitHub Actions は pull request、main への push、手動実行で ZIP を検査し、成果物に保存します。`ontology-v` で始まるタグの push 時だけ、そのタグの GitHub Release に検査した ZIP を添付します。

## 構成

```
tax-okf/
  index.md               バンドルのメタデータ（okf_version など）と目次
  log.md                 変更履歴
  ontologies/            分野ごとの JSON-LD 定義、判定範囲、期待値付きのテスト
  concepts/              判定に使う概念（type: Tax Rule / Decision Procedure）
    hitsuyo-keihi.md       必要経費の範囲
    kaji-kanrenhi.md       家事関連費と按分
    genka-shokyaku/        減価償却（処理区分、10万・20万・40万、定額法）
    aoiro/                 青色申告（承認、特別控除の現行版と2027-01-01施行版）
  computations/          決められた手順で値を出す計算（type: Attested Computation）
  sources/               条文・通達・告示の写し（type: Statute Provision / Tax Circular / Public Notice）
  references/            計算のコード、受領証の検証コード、実行手順
    data/                計算が引く表（耐用年数表と定額法の償却率。e-Gov から作り直せる）
  tools/                 e-Gov からの作り直し、耐用年数表・償却率表と通達の照合、出典の目次、バンドル検査、テスト
```

## 根拠のたどり方

1. 概念の本文の各主張に脚注（例 `[^sochi-28-2]`）が付いています。
2. 脚注のラベルは、その概念の frontmatter の `sources[].id` です。`resource` が `sources/` の写しを指します。
3. 写しには条文の本文がそのまま入っていて、`x-jptax-law-revision-id`（e-Gov の改正版ID）と、取得元の API の URL（`resource`）が付いています。

会計ソフトが判定結果を表示するとき、この3段をたどれば「なぜそう判定したか」を条文で示せます。

## このバンドル独自の項目

OKF は型や項目を決めていないので、次を自分で決めています。拡張キーは OKF の推奨どおり `x-` で始めています。

| 項目 | 意味 |
|---|---|
| `type: Tax Rule` | 条件と効果を持つ税のルール |
| `type: Decision Procedure` | 複数のルールから処理を選ぶ手順 |
| `type: Statute Provision` / `Tax Circular` / `Public Notice` | 条文・通達・告示の写し |
| `type: NTA Guidance` | 国税庁の一般向けの案内（タックスアンサー、申告の手引き）の抜粋。法令・通達ではなく拘束力はない（`x-jptax-weight` に明記） |
| `x-jptax-thresholds` | 金額などの基準値。`op`・`value`・`unit` と、根拠の `source`（sources の id） |
| `x-jptax-tiers` | 段階のある控除（青色申告特別控除）の各段と条件 |
| `x-jptax-blue-return-required` / `x-jptax-elective` | 青色が要件か、選択できる処理か |
| `x-jptax-law-revision-id` | どの改正版の条文に基づくか |
| `stale_after` | OKF 標準。条文の改正が予定されていて見直しが要る日（措置法は 2027-01-01） |

会計ソフトは、本文を解析しなくても `x-jptax-thresholds` から基準額を読めます。

## e-Gov から作り直す

条文の写しは `tools/regen.py` で e-Gov 法令API v2 から取り直せます（標準ライブラリのみ）。

```sh
python3 tools/regen.py --check       # 今の条文と写しを照合する（書き換えない）
python3 tools/regen.py --write       # 写しを取り直した条文で書き換える
python3 tools/regen.py --revisions   # 各法令の未施行の改正を一覧する
```

- 取り出す条・項は `tools/manifest.json` に並んでいます。`revision_id` を書くと、その改正版（未施行版を含む）に固定して取ります。
- 写しの本文が変わったら、その写しを引いている概念の記述も見直してください（`grep -rl sources/<ファイル名> concepts computations`）。
- 改正法の附則は、改正された法令の中の `SupplProvision` から取ります（manifest の `suppl` に改正法の番号と条を書く）。
- 耐用年数表（別表第一〜第六）と償却率表（別表第八）は `python3 tools/rates.py --check`（`--write` で作り直し）で耐用年数省令と照合します。耐用年数表は行を上から順に並べ、耐用年数のない見出しの行も残します（表に字下げの情報がないため、見出しがどこまでの行をまとめるかは決めていません）。
- `sources/index.md` は `python3 tools/build_index.py` で manifest と写しから作り直します。
- 通達・告示・国税庁の案内は e-Gov の対象外です。PDF のページ（財務省の告示、国税庁の手引き）は `pdftotext -raw` で読みます。e-Gov の抄録にない改正法の附則（附則33条）は衆議院のページから写し、frontmatter の `x-jptax-page-check: true` で同じ照合の対象にしています。`python3 tools/check_circulars.py` が国税庁のページを取り、写しの本文がページにそのまま含まれるかを確かめます（`--html DIR` で保存したページを使えます）。国税庁のページは charset を HTTP ヘッダで送らず meta で Shift_JIS と宣言しているので、meta を読み、cp932 として読みます。

**取得と照合の経緯（2026-12-19）**: 写しは最初、ブラウザで e-Gov 法令API の JSON を開いて取りました。その後、e-Gov につながる環境で `python3 tools/regen.py --check` を流し、17件すべてが一致することを確かめました。その後、附則・施行令・施行規則・電子帳簿保存法施行規則・改正前の版などを足して58件にし、同じく e-Gov から取り直して一致を確かめています。

## 年分と改正

税は年分ごとに条文が変わります。このバンドルでは次のように扱います。

- 概念は、どの改正版の条文に基づくかを `x-jptax-law-revision-id` などで持ちます。
- 施行前の改正は、別の概念として並べます（例: [青色申告特別控除の2027-01-01施行版](concepts/aoiro/tokubetsu-kojo-2027.md)）。
- 改正法の附則で、どの取得日・年分から新しい条文になるかを確かめ、概念に書いています。

取得時点で分かった主な点です。

1. 租税特別措置法28条の2（中小事業者の少額減価償却資産）は、令和8年4月1日以後に取得した資産から **40万円未満・常時使用する従業員400人以下**、令和11年3月31日まで。それより前に取得した資産は改正前の **30万円未満・500人以下** のまま（令和8年法律12号附則35条、令和8年政令98号附則9条。500人の基準は2020-04-01施行版の政令から）。年300万円の上限は変わりません。
2. 2027-01-01施行の租税特別措置法25条の2は **令和9年分以後** に適用され、令和8年分以前は従前の例です（令和8年法律12号附則33条）。55万円の段がなくなり、65万円は e-Tax が必須、優良な電子帳簿などで75万円の段ができ、前々年の総収入金額が1000万円を超えると10万円控除も現金主義の人に限られます。
3. 65万・75万円の記帳の要件は、措置法施行規則9条の6から所得税法施行規則57条以下と電子帳簿保存法施行規則5条へつながります（2027年版では5条4項・5項1号に番号が変わる）。各段の条件は `x-jptax-tiers` に判定できる形で書き、計算 `aoiro_kojo` で判定できます。75万円の電子取引の段の「特定電子計算機処理システム」の基準は、令和9年1月1日から適用される国税庁告示（インボイスなどのデジタル庁の仕様の電子取引と、銀行口座の資金移動の記録）です。
4. 少額・一括償却・中小特例の金額の基準は、国税庁の通達で、その人の経理方式（税抜か税込か）で計算した取得価額で判定し、消費税の免税事業者は税込です。一括償却資産を3年の途中で売却・除却しても、各年3分の1ずつのままです（所得税基本通達49－40の2）。

## 計算を使う

```sh
python3 references/computations/run.py shori_kubun '{"acquisition_cost": 150000, "acquired_on": "2026-06-01", "blue_return": true, "employees": 1}'
python3 references/computations/run.py teigakuho '{"acquisition_cost": 300000, "asset": {"table": "別表第一", "row": 412}, "months_in_service": 4}' > receipt.json
python3 references/attesters/recompute.py < receipt.json   # {"ok": true}
```

計算は OKF の Attested Computation です。利用側（エージェントや会計ソフト）はパラメータの値だけを渡し、コードは書き換えません。受領証の `code_sha256`・`data_sha256`（耐用年数表・償却率表など引いた表のハッシュ）と計算し直した結果を `recompute.py` が照らし合わせるので、別のコードや別の表で出した値は通りません。

青色申告特別控除の段は `aoiro_kojo` で判定します（年分、e-Tax、複式簿記、優良な電子帳簿などの事実を渡す）。

## 概念を足す

1. `tools/manifest.json` に条・項を足し、`python3 tools/regen.py --write` で `sources/` に写しを作る（項単位で取ると見出しが付かないので `caption` を書く）。
2. `concepts/` に概念を書く。frontmatter の `sources` に写しを並べ、本文の主張ごとに脚注を付ける。基準額は `x-jptax-thresholds` にも書く。
3. 条文で確かめられなかったことは、推測で埋めずに「範囲外」に理由と一緒に書く。
4. その階層の `index.md` に1行足し、`log.md` に日付付きで記録する。
5. `python3 tools/check_bundle.py` と `python3 -m unittest discover -s tools/tests -p 'test_*.py'` を流す。
6. 人が確かめたら、その概念に `verified: { by: "human:<名前>", at: "<日時>" }` を足す。内容を書き換えたら、OKF の決まりで確認はやり直しになります。

まだ取り込んでいない・決まっていないこと（各概念の「範囲外」に理由を書いています）:

- **条文にも通達にも国税庁の案内にも決まりが見つからないもの**: 円未満の端数（計算は切り捨て）、一括償却の3で割り切れない端数、家事兼用資産の事業に使っていない部分の償却費を累積額に入れるか、少額特例の300万円を超える資産の一部算入（タックスアンサーも条文と同じ言い方）。探したのはタックスアンサー No.2100・2106・2108・2210、質疑応答事例の2件、令和6年分の決算の手引き。
- **国税庁の案内だけがあるもの**: 按分比率の決め方。決算の手引きが「使用面積や保険金額、点灯時間などの適切な基準」と例を挙げるだけで、法令・通達の定めはない。
- **条文から決まらないもの**: 2027年施行の25条の2第2項で、不動産所得と事業所得の両方の事業を営む人の1000万円の判定（両方か、どちらかか）。計算はどちらかが超えれば制限としている。
- **取り込めなかったもの**: 昭和42年大蔵省告示第112号の別表第一（帳簿の記載事項の表）。縦書きの PDF から表の欄の切れ目を確実に読み出せないため。本文と別表第二（科目）は収録済み。
- **扱わない範囲**: 2020-03-31以前に取得した資産の中小特例（条文の版を取り込んでいない）、償却資産税（地方税）。

## 検査

```sh
python3 tools/check_bundle.py                                   # OKF の約束、リンク、脚注と sources の対応
python3 -m unittest discover -s tools/tests -p 'test_*.py'      # 描画と計算のテスト
python3 tools/regen.py --check                                  # 条文の写しを e-Gov と照合
python3 tools/rates.py --check                                  # 耐用年数表・償却率表を e-Gov と照合
python3 tools/check_circulars.py                                # 通達・告示の写しを国税庁のページと照合
python3 tools/build_index.py --check                            # sources/index.md が manifest と写しに合っているか
```

`check_bundle.py` は PyYAML を使います。

## ライセンス

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)（クリエイティブ・コモンズ 表示 4.0 国際）です。[LICENSE](LICENSE) はクリエイティブ・コモンズが公開している法的条項の全文（legalcode.txt）そのままです。クレジット（takeshy / jp-tax-okf）とライセンスへのリンクを示し、変更したならその旨を書けば、商用を含めて共有・改変できます。

`sources/` の条文・告示・通達の本文は、著作権法13条により著作権の対象になりません。ライセンスが及ぶのは、このバンドル自身の部分（概念、計算、ツール、データの構造、説明）です。財務省の資料の抜粋は、出典を示した引用です。
