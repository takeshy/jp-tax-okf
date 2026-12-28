---
type: Ontology
title: "減価償却・少額資産（jp-tax-okf・参考判定）"
description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。"
stale_after: "2027-01-01"
---

# 減価償却・少額資産

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

業務に使った1単位ごとに入力します。中小特例の判定期間は取得日が2020-04-01〜2029-03-31のものに限ります。年の限度は今回分を含む合計で確認します。開廃業年は300万円×業務月数÷12です。一括償却と中小特例は併用しません。

「確認する処理」は任意です。未回答でも個々の候補を判定できます。一つ選ぶと「選んだ処理が候補に含まれる」に結果が出ます。

| 選択肢 | 処理 |
|---|---|
| `shogaku` | 少額資産等の全額経費算入 |
| `ikkatsu` | 一括償却 |
| `chusho_tokurei` | 中小事業者の特例（取得日で改正前後を判定） |
| `normal` | 通常の減価償却 |

Accounting では未確認の項目は未回答にしてください。対象期間外の「非該当」は、この見本に適用するルールがないことを表します。金額や処理の有利不利は計算しません。
出典は Vault の [OKF の目次](../index.md) から開けます。LLM Hub・Local LLM Hub の「オントロジーをテスト」では 32 件の例を切り替えて確認できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

## 判定例　中小事業者の特例の候補（2026-04-01〜2029-03-31 取得）

2026年4月1日に15万円で取得した資産です。常時使用する従業員数だけを変えて比べます。

| 常時使用する従業員数（人） | 判定 | テスト例 |
|---|---|---|
| 未回答 | 未確定 | `missingStaff` |
| 400 | 該当 | `staffAtLimit` |
| 401 | 非該当 | `staffLimit` |

図は未回答の例（`missingStaff`）です。各条件から右端の判定へ矢印をたどってください。「使用可能期間が1年未満」は不成立ですが、その先に「否定」があるため、この条件は満たしています。

```mermaid
graph LR
  n1["中小事業者の特例の候補（2026-04-01〜2029-03-31 取得） · 未確定"]:::unknown
  n2["リース資産か = いいえ · 成立"]:::entailed
  n3["主要な業務以外の貸付け用か = いいえ · 成立"]:::entailed
  n4["否定"]
  n5["使用可能期間が1年未満か = はい · 不成立"]:::refuted
  n6["青色申告の承認を受け、青色申告するか = はい · 成立"]:::entailed
  n7["今回分を含め年300万円以内か（開廃業年は月割り） = はい · 成立"]:::entailed
  n8["取得日［2026-04-01］（いずれか）≥ 2026-04-01 ∧ ≤ 2029-03-31"]
  n9["1単位の取得価額（円）［150000］（いずれか）≥ 100000 ∧ #60; 400000"]
  n10["常時使用する従業員数（人）［未回答］（いずれか）≥ 0 ∧ ≤ 400"]
  n11["業務に使った減価償却資産（処理の候補） · 成立"]:::entailed
  n2 -->|"定義（すべて）"| n1
  n3 -->|"定義（すべて）"| n1
  n5 --> n4
  n4 -->|"定義（すべて）"| n1
  n6 -->|"定義（すべて）"| n1
  n7 -->|"定義（すべて）"| n1
  n8 -->|"定義（すべて）"| n1
  n9 -->|"定義（すべて）"| n1
  n10 -->|"定義（すべて）"| n1
  n11 -->|"必要条件"| n1
  classDef entailed fill:#dcfce7,stroke:#15803d,color:#14532d
  classDef refuted fill:#ffe4e6,stroke:#be123c,color:#881337
  classDef unknown fill:#fef3c7,stroke:#b45309,color:#78350f
```

### この判定の出典

- [所得税法施行令 第138条（少額の減価償却資産の取得価額の必要経費算入）](../sources/shotokuzeiho-shikorei-138.md)
- [租税特別措置法 第28条の2（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）](../sources/sochiho-28-2.md)
- [租税特別措置法施行令 第18条の5（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）](../sources/sochiho-shikorei-18-5.md)
- [租税特別措置法 附則（令和八年法律第十二号）第35条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）](../sources/sochiho-fusoku-r8-12-35.md)
- [租税特別措置法施行令 附則（令和八年政令第九十八号）第9条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）](../sources/sochiho-shikorei-fusoku-r8-98-9.md)

## 判定定義

```jsonld
{
  "@context": {"owl":"http://www.w3.org/2002/07/owl#","rdfs":"http://www.w3.org/2000/01/rdf-schema#","xsd":"http://www.w3.org/2001/XMLSchema#","skos":"http://www.w3.org/2004/02/skos/core#","dct":"http://purl.org/dc/terms/","onto":"https://github.com/takeshy/onto-ts#","ex":{"@id":"https://github.com/takeshy/jp-tax-okf#","@prefix":true}},
  "@graph": [
    {"@id":"https://github.com/takeshy/jp-tax-okf#","@type":"owl:Ontology","dct:title":"減価償却・少額資産（jp-tax-okf・参考判定）"},
    {"@id":"ex:source/shotokuzeiho-shikorei-138","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-shikorei-138","dct:title":"所得税法施行令 第138条（少額の減価償却資産の取得価額の必要経費算入）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-shikorei-138.md"},
    {"@id":"ex:source/shotokuzeiho-shikorei-139","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-shikorei-139","dct:title":"所得税法施行令 第139条（一括償却資産の必要経費算入）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-shikorei-139.md"},
    {"@id":"ex:source/shotokuzeiho-49-1","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-49-1","dct:title":"所得税法 第49条第1項（減価償却資産の償却費の計算及びその償却の方法）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-49-1.md"},
    {"@id":"ex:source/sochiho-28-2-r20260101","@type":"dct:BibliographicResource","dct:identifier":"sochiho-28-2-r20260101","dct:title":"租税特別措置法 第28条の2（2026-03-31以前に取得した資産に適用される旧条文）（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-28-2-r20260101.md"},
    {"@id":"ex:source/sochiho-shikorei-18-5-r20260101","@type":"dct:BibliographicResource","dct:identifier":"sochiho-shikorei-18-5-r20260101","dct:title":"租税特別措置法施行令 第18条の5（2026-03-31以前に取得した資産に適用される旧条文）（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-shikorei-18-5-r20260101.md"},
    {"@id":"ex:source/sochiho-fusoku-r8-12-35","@type":"dct:BibliographicResource","dct:identifier":"sochiho-fusoku-r8-12-35","dct:title":"租税特別措置法 附則（令和八年法律第十二号）第35条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-fusoku-r8-12-35.md"},
    {"@id":"ex:source/sochiho-shikorei-fusoku-r8-98-9","@type":"dct:BibliographicResource","dct:identifier":"sochiho-shikorei-fusoku-r8-98-9","dct:title":"租税特別措置法施行令 附則（令和八年政令第九十八号）第9条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-shikorei-fusoku-r8-98-9.md"},
    {"@id":"ex:source/sochiho-28-2","@type":"dct:BibliographicResource","dct:identifier":"sochiho-28-2","dct:title":"租税特別措置法 第28条の2（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-28-2.md"},
    {"@id":"ex:source/sochiho-shikorei-18-5","@type":"dct:BibliographicResource","dct:identifier":"sochiho-shikorei-18-5","dct:title":"租税特別措置法施行令 第18条の5（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-shikorei-18-5.md"},
    {"@id":"ex:acquisition_cost","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"1単位の取得価額（円）","rdfs:range":{"@id":"xsd:integer"}},
    {"@id":"ex:acquired_on","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"取得日","rdfs:range":{"@id":"xsd:date"}},
    {"@id":"ex:lease_asset","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"リース資産か","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:useful_life_under_1_year","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"使用可能期間が1年未満か","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:lent_not_main_business","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"主要な業務以外の貸付け用か","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:blue_return","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"青色申告の承認を受け、青色申告するか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:employees","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"常時使用する従業員数（人）","rdfs:range":{"@id":"xsd:integer"}},
    {"@id":"ex:within_annual_cap","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"今回分を含め年300万円以内か（開廃業年は月割り）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:method","@type":["owl:ObjectProperty","owl:FunctionalProperty"],"rdfs:label":"確認する処理","rdfs:range":{"@id":"ex:AssetMethod"},"onto:multiple":false},
    {"@id":"ex:Asset","@type":"owl:Class","skos:prefLabel":"業務に使った減価償却資産（処理の候補）","onto:property":[{"@id":"ex:acquisition_cost"},{"@id":"ex:acquired_on"},{"@id":"ex:lease_asset"},{"@id":"ex:useful_life_under_1_year"},{"@id":"ex:lent_not_main_business"},{"@id":"ex:blue_return"},{"@id":"ex:employees"},{"@id":"ex:within_annual_cap"},{"@id":"ex:method"}]},
    {
      "@id": "ex:ShogakuAsset",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-shikorei-138"}],
      "skos:prefLabel": "少額資産等の全額経費算入",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lease_asset"},"owl:hasValue":false},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":0}]}}},
            {
              "@type": "owl:Class",
              "owl:unionOf": {
                "@list": [
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:useful_life_under_1_year"},"owl:hasValue":true},
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lent_not_main_business"},"owl:hasValue":false},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:maxExclusive":100000}]}}}]}
                  }
                ]
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:IkkatsuOption",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-shikorei-138"},{"@id":"ex:source/shotokuzeiho-shikorei-139"}],
      "skos:prefLabel": "一括償却の候補",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lease_asset"},"owl:hasValue":false},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lent_not_main_business"},"owl:hasValue":false},
            {"@type":"owl:Class","owl:complementOf":{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:useful_life_under_1_year"},"owl:hasValue":true}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":100000},{"xsd:maxExclusive":200000}]}}}
          ]
        }
      }
    },
    {
      "@id": "ex:NormalOption",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-shikorei-138"},{"@id":"ex:source/shotokuzeiho-49-1"}],
      "skos:prefLabel": "通常の減価償却の候補",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lease_asset"},"owl:hasValue":false},
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":0}]}}},
                  {
                    "@type": "owl:Class",
                    "owl:complementOf": {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:useful_life_under_1_year"},"owl:hasValue":true},
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lent_not_main_business"},"owl:hasValue":false},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:maxExclusive":100000}]}}}]
                            }
                          }
                        ]
                      }
                    }
                  }
                ]
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:ChushoBeforeReform",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-shikorei-138"},{"@id":"ex:source/sochiho-28-2-r20260101"},{"@id":"ex:source/sochiho-shikorei-18-5-r20260101"},{"@id":"ex:source/sochiho-fusoku-r8-12-35"},{"@id":"ex:source/sochiho-shikorei-fusoku-r8-98-9"}],
      "skos:prefLabel": "中小事業者の特例の候補（2020-04-01〜2026-03-31 取得）",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lease_asset"},"owl:hasValue":false},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lent_not_main_business"},"owl:hasValue":false},
            {"@type":"owl:Class","owl:complementOf":{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:useful_life_under_1_year"},"owl:hasValue":true}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:within_annual_cap"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquired_on"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:date"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":{"@type":"xsd:date","@value":"2020-04-01"}},{"xsd:maxInclusive":{"@type":"xsd:date","@value":"2026-03-31"}}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":100000},{"xsd:maxExclusive":300000}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:employees"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":0},{"xsd:maxInclusive":500}]}}}
          ]
        }
      }
    },
    {
      "@id": "ex:ChushoTokureiOption",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-shikorei-138"},{"@id":"ex:source/sochiho-28-2"},{"@id":"ex:source/sochiho-shikorei-18-5"},{"@id":"ex:source/sochiho-fusoku-r8-12-35"},{"@id":"ex:source/sochiho-shikorei-fusoku-r8-98-9"}],
      "skos:prefLabel": "中小事業者の特例の候補（2026-04-01〜2029-03-31 取得）",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lease_asset"},"owl:hasValue":false},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:lent_not_main_business"},"owl:hasValue":false},
            {"@type":"owl:Class","owl:complementOf":{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:useful_life_under_1_year"},"owl:hasValue":true}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:within_annual_cap"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquired_on"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:date"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":{"@type":"xsd:date","@value":"2026-04-01"}},{"xsd:maxInclusive":{"@type":"xsd:date","@value":"2029-03-31"}}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:acquisition_cost"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":100000},{"xsd:maxExclusive":400000}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:employees"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minInclusive":0},{"xsd:maxInclusive":400}]}}}
          ]
        }
      }
    },
    {
      "@id": "ex:SelectedOption",
      "@type": "owl:Class",
      "dct:source": [
        {"@id":"ex:source/shotokuzeiho-shikorei-138"},
        {"@id":"ex:source/shotokuzeiho-shikorei-139"},
        {"@id":"ex:source/sochiho-28-2-r20260101"},
        {"@id":"ex:source/sochiho-shikorei-18-5-r20260101"},
        {"@id":"ex:source/sochiho-fusoku-r8-12-35"},
        {"@id":"ex:source/sochiho-shikorei-fusoku-r8-98-9"},
        {"@id":"ex:source/sochiho-28-2"},
        {"@id":"ex:source/sochiho-shikorei-18-5"},
        {"@id":"ex:source/shotokuzeiho-49-1"}
      ],
      "skos:prefLabel": "選んだ処理が候補に含まれる",
      "rdfs:subClassOf": [{"@id":"ex:Asset"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Asset"},
            {
              "@type": "owl:Class",
              "owl:unionOf": {
                "@list": [
                  {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:method"},"owl:hasValue":{"@id":"ex:shogaku"}},{"@id":"ex:ShogakuAsset"}]}},
                  {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:method"},"owl:hasValue":{"@id":"ex:ikkatsu"}},{"@id":"ex:IkkatsuOption"}]}},
                  {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:method"},"owl:hasValue":{"@id":"ex:chusho_tokurei"}},{"@type":"owl:Class","owl:unionOf":{"@list":[{"@id":"ex:ChushoBeforeReform"},{"@id":"ex:ChushoTokureiOption"}]}}]}},
                  {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:method"},"owl:hasValue":{"@id":"ex:normal"}},{"@id":"ex:NormalOption"}]}}
                ]
              }
            }
          ]
        }
      }
    },
    {"@id":"ex:shogaku","@type":"owl:NamedIndividual"},
    {"@id":"ex:ikkatsu","@type":"owl:NamedIndividual"},
    {"@id":"ex:chusho_tokurei","@type":"owl:NamedIndividual"},
    {"@id":"ex:normal","@type":"owl:NamedIndividual"},
    {"@type":"owl:AllDifferent","owl:distinctMembers":{"@list":[{"@id":"ex:shogaku"},{"@id":"ex:ikkatsu"},{"@id":"ex:chusho_tokurei"},{"@id":"ex:normal"}]}},
    {"@id":"ex:AssetMethod","@type":"owl:Class","skos:prefLabel":"確認する処理区分","owl:equivalentClass":{"@type":"owl:Class","owl:oneOf":{"@list":[{"@id":"ex:shogaku"},{"@id":"ex:ikkatsu"},{"@id":"ex:chusho_tokurei"},{"@id":"ex:normal"}]}}}
  ]
}
```

## テスト例

```json
{
  "individuals": {"low":{"types":["Asset"],"values":{"acquisition_cost":99999,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"low":{"ShogakuAsset":"entailed","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"refuted","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"boundary":{"types":["Asset"],"values":{"acquisition_cost":100000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"boundary":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"poolLimit":{"types":["Asset"],"values":{"acquisition_cost":200000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"poolLimit":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"old":{"types":["Asset"],"values":{"acquisition_cost":299999,"acquired_on":"2026-03-31","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":500,"within_annual_cap":true}}},
  "expected": {"old":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"entailed","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"oldLimit":{"types":["Asset"],"values":{"acquisition_cost":300000,"acquired_on":"2026-03-31","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"oldLimit":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"new":{"types":["Asset"],"values":{"acquisition_cost":399999,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"new":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"newLimit":{"types":["Asset"],"values":{"acquisition_cost":400000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"newLimit":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"staffLimit":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":401,"within_annual_cap":true}}},
  "expected": {"staffLimit":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"lastDate":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2029-03-31","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"lastDate":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"expired":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2029-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"expired":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"short":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":true,"lent_not_main_business":true,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"short":{"ShogakuAsset":"entailed","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"refuted","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"lease":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":true,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"lease":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"refuted","SelectedOption":"refuted"}}
}
```

```json
{
  "individuals": {"capExceeded":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":false}}},
  "expected": {"capExceeded":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"capUnknown":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400}}},
  "expected": {"capUnknown":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"unknown","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"missingStaff":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"within_annual_cap":true}}},
  "expected": {"missingStaff":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"unknown","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"missingDate":{"types":["Asset"],"values":{"acquisition_cost":150000,"lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"missingDate":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"unknown","ChushoTokureiOption":"unknown","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"missingCost":{"types":["Asset"],"values":{"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"missingCost":{"ShogakuAsset":"unknown","IkkatsuOption":"unknown","ChushoBeforeReform":"refuted","ChushoTokureiOption":"unknown","NormalOption":"unknown","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"staffAtLimit":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true}}},
  "expected": {"staffAtLimit":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"oldStaffOver":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-03-31","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":501,"within_annual_cap":true}}},
  "expected": {"oldStaffOver":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"whiteReturn":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":false,"employees":400,"within_annual_cap":true}}},
  "expected": {"whiteReturn":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"staffAtLimit_shogaku":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"shogaku"}}},
  "expected": {"staffAtLimit_shogaku":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"refuted"}}
}
```

```json
{
  "individuals": {"staffAtLimit_ikkatsu":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"ikkatsu"}}},
  "expected": {"staffAtLimit_ikkatsu":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"entailed"}}
}
```

```json
{
  "individuals": {"staffAtLimit_normal":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"normal"}}},
  "expected": {"staffAtLimit_normal":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"entailed"}}
}
```

```json
{
  "individuals": {"staffAtLimit_chusho_tokurei":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"chusho_tokurei"}}},
  "expected": {"staffAtLimit_chusho_tokurei":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"entailed"}}
}
```

```json
{
  "individuals": {"poolLimit_ikkatsu":{"types":["Asset"],"values":{"acquisition_cost":200000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"ikkatsu"}}},
  "expected": {"poolLimit_ikkatsu":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"refuted"}}
}
```

```json
{
  "individuals": {"poolLimit_normal":{"types":["Asset"],"values":{"acquisition_cost":200000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"normal"}}},
  "expected": {"poolLimit_normal":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"entailed","NormalOption":"entailed","SelectedOption":"entailed"}}
}
```

```json
{
  "individuals": {"missingStaff_chusho_tokurei":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"within_annual_cap":true,"method":"chusho_tokurei"}}},
  "expected": {"missingStaff_chusho_tokurei":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"unknown","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"missingDate_chusho_tokurei":{"types":["Asset"],"values":{"acquisition_cost":150000,"lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"chusho_tokurei"}}},
  "expected": {"missingDate_chusho_tokurei":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"unknown","ChushoTokureiOption":"unknown","NormalOption":"entailed","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"missingCost_ikkatsu":{"types":["Asset"],"values":{"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"ikkatsu"}}},
  "expected": {"missingCost_ikkatsu":{"ShogakuAsset":"unknown","IkkatsuOption":"unknown","ChushoBeforeReform":"refuted","ChushoTokureiOption":"unknown","NormalOption":"unknown","SelectedOption":"unknown"}}
}
```

```json
{
  "individuals": {"staffLimit_chusho_tokurei":{"types":["Asset"],"values":{"acquisition_cost":150000,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":401,"within_annual_cap":true,"method":"chusho_tokurei"}}},
  "expected": {"staffLimit_chusho_tokurei":{"ShogakuAsset":"refuted","IkkatsuOption":"entailed","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"refuted"}}
}
```

```json
{
  "individuals": {"old_chusho_tokurei":{"types":["Asset"],"values":{"acquisition_cost":299999,"acquired_on":"2026-03-31","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":500,"within_annual_cap":true,"method":"chusho_tokurei"}}},
  "expected": {"old_chusho_tokurei":{"ShogakuAsset":"refuted","IkkatsuOption":"refuted","ChushoBeforeReform":"entailed","ChushoTokureiOption":"refuted","NormalOption":"entailed","SelectedOption":"entailed"}}
}
```

```json
{
  "individuals": {"low_shogaku":{"types":["Asset"],"values":{"acquisition_cost":99999,"acquired_on":"2026-04-01","lease_asset":false,"useful_life_under_1_year":false,"lent_not_main_business":false,"blue_return":true,"employees":400,"within_annual_cap":true,"method":"shogaku"}}},
  "expected": {"low_shogaku":{"ShogakuAsset":"entailed","IkkatsuOption":"refuted","ChushoBeforeReform":"refuted","ChushoTokureiOption":"refuted","NormalOption":"refuted","SelectedOption":"entailed"}}
}
```
