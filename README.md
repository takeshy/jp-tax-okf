# tax-okf（見本）

日本の所得税のうち、個人事業の **必要経費・家事按分・減価償却・青色申告特別控除** を、条件・金額・条文出典つきで束ねた [Open Knowledge Format (OKF) v0.3](https://github.com/open-knowledge-format/open-knowledge-format) のバンドルです。

ねらいは、条文を「読める形のまま持ち歩く」ことではなく、**判定に使える単位（概念）にコンパイルし、各判定から条文の一字一句までたどれる**ようにすることです。会計ソフトの判定根拠にも、税の質問に答えるエージェントの参照先にも使えます。

> **注意（2026-12-19 時点）**
>
> - これは見本です。税理士などの人による確認はまだ受けていません（どの概念にも `verified` がなく、OKF の信頼度は unverified です）。申告の判断に使う前に、条文と専門家で確かめてください。
> - `sources/` の条文の写しは、**まだ e-Gov と機械的に照合していません**。ブラウザで e-Gov 法令API の応答を開いて写したもので、転記の誤りがないかは `python3 tools/regen.py --check` で確かめる必要があります（下の「e-Gov から作り直す」を参照）。
> - 2027-01-01 施行の青色申告特別控除の改正（55万円の段の廃止、75万円の段の新設など）が**どの年分から適用されるかは未確認**です。改正法（令和八年法律第十二号）の附則を取得していません。中小事業者の少額減価償却資産の特例（40万円未満）の経過措置も同じく未確認です。

## 構成

```
tax-okf/
  index.md               バンドルのメタデータ（okf_version など）と目次
  log.md                 変更履歴
  concepts/              判定に使う概念（type: Tax Rule / Decision Procedure）
    hitsuyo-keihi.md       必要経費の範囲
    kaji-kanrenhi.md       家事関連費と按分
    genka-shokyaku/        減価償却（処理区分、10万・20万・40万、定額法）
    aoiro/                 青色申告（承認、特別控除の現行版と2027-01-01施行版）
  computations/          決められた手順で値を出す計算（type: Attested Computation）
  sources/               条文・通達の写し（type: Statute Provision / Tax Circular）
  references/            計算のコード、受領証の検証コード、実行手順
  tools/                 e-Gov からの作り直し、バンドル検査、テスト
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
| `type: Statute Provision` / `Tax Circular` | 条文・通達の写し |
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
- 通達は e-Gov の対象外なので照合されません。国税庁のページで手で確かめます。

**取得の経緯（2026-12-19）**: この見本を作った環境からは e-Gov の API に直接つなげなかったため、写しはブラウザで API の JSON を開いて取りました。`regen.py` の描画が写しと同じ形になることは、同じ JSON を使ったテスト（`tools/tests/fixtures/`）で確かめています。e-Gov につながる環境で一度 `--check` を流し、写しに誤りがないことを確かめてください。

## 年分と改正

税は年分ごとに条文が変わります。このバンドルでは次のように扱います。

- 概念は、どの改正版の条文に基づくかを `x-jptax-law-revision-id` などで持ちます。
- 施行前の改正は、別の概念として並べます（例: [青色申告特別控除の2027-01-01施行版](concepts/aoiro/tokubetsu-kojo-2027.md)）。
- **どの年分から適用されるか（改正法の附則）は、この見本では取得していません。** 各概念の「年分の注意」「未確認」に書いています。

取得時点で分かった大きな点は2つです。

1. 租税特別措置法28条の2（中小事業者の少額減価償却資産）は、現行条文で **40万円未満・令和11年3月31日まで**。
2. 2027-01-01施行の租税特別措置法25条の2では、青色申告特別控除の **55万円の段がなくなり、65万円は e-Tax が必須、75万円の段ができ**、前々年の総収入金額が1000万円を超えると10万円控除も条件付きになります。

## 計算を使う

```sh
python3 references/computations/run.py shori_kubun '{"acquisition_cost": 150000, "acquired_on": "2026-06-01", "blue_return": true, "employees": 1}'
python3 references/computations/run.py teigakuho '{"acquisition_cost": 300000, "rate": "0.250", "months_in_service": 4}' > receipt.json
python3 references/attesters/recompute.py < receipt.json   # {"ok": true}
```

計算は OKF の Attested Computation です。利用側（エージェントや会計ソフト）はパラメータの値だけを渡し、コードは書き換えません。受領証の `code_sha256` と計算し直した結果を `recompute.py` が照らし合わせるので、別のコードで出した値は通りません。

## obsidian-accounting から使う場合の案

- **資産を登録するとき**: `shori_kubun` を呼び、使える処理（少額・一括・中小特例・通常償却）と、それぞれの `cite`（条文の写し）を表示する。
- **仕訳を入れるとき**: 所得税・住民税・罰金など [必要経費にならないもの](concepts/hitsuyo-keihi.md) を経費科目に入れようとしたら警告し、根拠の条文を示す。
- **家事按分**: 按分比率と根拠の記録を一緒に保存する（[家事関連費](concepts/kaji-kanrenhi.md)の令96条・通達45-2）。
- **決算のとき**: 記帳方式・BS/PL の作成・e-Tax の有無から、青色申告特別控除の段を出す。2027年施行版も並べて、e-Tax 対応の必要性を示す。

obsidian-accounting のコードはこの見本の作成では読んでいないので、組み込み方はコードに合わせて決めてください。

## 概念を足す

1. `tools/manifest.json` に条・項を足し、`python3 tools/regen.py --write` で `sources/` に写しを作る（項単位で取ると見出しが付かないので `caption` を書く）。
2. `concepts/` に概念を書く。frontmatter の `sources` に写しを並べ、本文の主張ごとに脚注を付ける。基準額は `x-jptax-thresholds` にも書く。
3. 条文で確かめられなかったことは、推測で埋めずに「未確認」に書く。
4. その階層の `index.md` に1行足し、`log.md` に日付付きで記録する。
5. `python3 tools/check_bundle.py` と `python3 -m unittest discover -s tools/tests -p 'test_*.py'` を流す。
6. 人が確かめたら、その概念に `verified: { by: "human:<名前>", at: "<日時>" }` を足す。内容を書き換えたら、OKF の決まりで確認はやり直しになります。

次に足す候補: 耐用年数省令の別表（償却率）、所得税法施行令6条（資産の区分）、措置法10条8項6号（中小事業者）、青色事業専従者給与（所得税法57条）、改正法附則（適用年分）、措置法施行規則（青色申告特別控除の記帳要件）。

## 検査

```sh
python3 tools/check_bundle.py                                   # OKF の約束、リンク、脚注と sources の対応
python3 -m unittest discover -s tools/tests -p 'test_*.py'      # 描画と計算のテスト
```

`check_bundle.py` は PyYAML を使います。

## ライセンス

`index.md` の `license: CC-BY-4.0` は仮に置いたものです。公開するときに決めてください。
