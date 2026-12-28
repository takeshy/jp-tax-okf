---
type: Ontology
title: "青色申告特別控除（jp-tax-okf・参考判定）"
description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。"
stale_after: "2027-01-01"
---

# 青色申告特別控除

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

2026年分・2027年分だけを扱います。所得額による上限は別途確認してください。2027年分で二つの事業を営む場合は、いずれかの前々年の総収入金額が基準を超えると制限対象とする見本の解釈を使います。この解釈は未確認です。

Accounting では未確認の項目は未回答にしてください。対象期間外の「非該当」は、この見本に適用するルールがないことを表します。金額や処理の有利不利は計算しません。
出典は Vault の [OKF の目次](../index.md) から開けます。LLM Hub・Local LLM Hub の「オントロジーをテスト」では 19 件の例を切り替えて確認できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

## 判定例　2027年分・最高75万円の候補

2027年分を期限内にe-Taxで申告し、優良な電子帳簿の要件を満たさない例です。表は最高75万円の候補だけを示します。

| デジタルシームレス保存・届出要件を満たすか（2027年） | 判定 | テスト例 |
|---|---|---|
| 未回答 | 未確定 | `missingMeasures` |
| はい | 該当 | `seamless` |
| いいえ | 非該当 | `digital` |

図は未回答の例（`missingMeasures`）です。各条件から右端の判定へ矢印をたどってください。「いずれか」に入る条件は一つ成立すれば足ります。この例ではデジタルシームレス保存・届出の回答で結果が決まります。

```mermaid
graph LR
  n1["2027年分・最高75万円の候補 · 未確定"]:::unknown
  n2["申告の対象年（2026 または 2027） = 2027 · 成立"]:::entailed
  n3["青色申告の承認を受け、青色申告するか = はい · 成立"]:::entailed
  n4["すべて"]
  n5["すべて"]
  n6["いずれか"]
  n7["事業所得を生ずべき事業を営むか = はい · 成立"]:::entailed
  n8["不動産所得を生ずべき事業を事業的規模で営むか = はい · 不成立"]:::refuted
  n9["現金主義の特例の適用を受けるか = いいえ · 成立"]:::entailed
  n10["正規の簿記等の要件を満たすか = はい · 成立"]:::entailed
  n11["申告書と決算書等の情報を期限内にe-Taxで送信したか = はい · 成立"]:::entailed
  n12["すべて"]
  n13["仕訳帳・総勘定元帳を最初から電子保存しているか（2027年） = はい · 成立"]:::entailed
  n14["いずれか"]
  n15["優良な電子帳簿の保存・届出要件を満たすか = はい · 不成立"]:::refuted
  n16["デジタルシームレス保存・届出要件を満たすか（2027年） = はい · 未確定"]:::unknown
  n17["青色申告特別控除（2026・2027年分の上限区分） · 成立"]:::entailed
  n2 -->|"定義（すべて）"| n1
  n3 -->|"定義（すべて）"| n1
  n7 --> n6
  n8 --> n6
  n6 --> n5
  n9 --> n5
  n10 --> n5
  n5 --> n4
  n11 --> n4
  n4 -->|"定義（すべて）"| n1
  n13 --> n12
  n15 --> n14
  n16 --> n14
  n14 --> n12
  n12 -->|"定義（すべて）"| n1
  n17 -->|"必要条件"| n1
  classDef entailed fill:#dcfce7,stroke:#15803d,color:#14532d
  classDef refuted fill:#ffe4e6,stroke:#be123c,color:#881337
  classDef unknown fill:#fef3c7,stroke:#b45309,color:#78350f
```

### この判定の出典

- [租税特別措置法 第25条の2（2027-01-01施行版）（青色申告特別控除）](../sources/sochiho-25-2-r20270101.md)
- [租税特別措置法施行規則 第9条の6（2027-01-01施行版）（青色申告特別控除）](../sources/sochiho-kisoku-9-6-r20270101.md)
- [所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条（青色申告特別控除に関する経過措置）](../sources/sochiho-fusoku-r8-12-33.md)

## 判定定義

```jsonld
{
  "@context": {"owl":"http://www.w3.org/2002/07/owl#","rdfs":"http://www.w3.org/2000/01/rdf-schema#","xsd":"http://www.w3.org/2001/XMLSchema#","skos":"http://www.w3.org/2004/02/skos/core#","dct":"http://purl.org/dc/terms/","onto":"https://github.com/takeshy/onto-ts#","ex":{"@id":"https://github.com/takeshy/jp-tax-okf#","@prefix":true}},
  "@graph": [
    {"@id":"https://github.com/takeshy/jp-tax-okf#","@type":"owl:Ontology","dct:title":"青色申告特別控除（jp-tax-okf・参考判定）"},
    {"@id":"ex:source/sochiho-25-2","@type":"dct:BibliographicResource","dct:identifier":"sochiho-25-2","dct:title":"租税特別措置法 第25条の2（青色申告特別控除）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-25-2.md"},
    {"@id":"ex:source/sochiho-kisoku-9-6","@type":"dct:BibliographicResource","dct:identifier":"sochiho-kisoku-9-6","dct:title":"租税特別措置法施行規則 第9条の6（青色申告特別控除）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-kisoku-9-6.md"},
    {"@id":"ex:source/sochiho-fusoku-r8-12-33","@type":"dct:BibliographicResource","dct:identifier":"sochiho-fusoku-r8-12-33","dct:title":"所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条（青色申告特別控除に関する経過措置）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-fusoku-r8-12-33.md"},
    {"@id":"ex:source/sochiho-25-2-r20270101","@type":"dct:BibliographicResource","dct:identifier":"sochiho-25-2-r20270101","dct:title":"租税特別措置法 第25条の2（2027-01-01施行版）（青色申告特別控除）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-25-2-r20270101.md"},
    {"@id":"ex:source/sochiho-kisoku-9-6-r20270101","@type":"dct:BibliographicResource","dct:identifier":"sochiho-kisoku-9-6-r20270101","dct:title":"租税特別措置法施行規則 第9条の6（2027-01-01施行版）（青色申告特別控除）","dct:references":"Knowledge/jp-tax-okf/sources/sochiho-kisoku-9-6-r20270101.md"},
    {"@id":"ex:tax_year","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"申告の対象年（2026 または 2027）","rdfs:range":{"@id":"xsd:integer"}},
    {"@id":"ex:blue_return","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"青色申告の承認を受け、青色申告するか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:has_jigyo","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"事業所得を生ずべき事業を営むか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:has_fudosan_jigyo","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"不動産所得を生ずべき事業を事業的規模で営むか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:cash_basis_67","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"現金主義の特例の適用を受けるか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:double_entry","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"正規の簿記等の要件を満たすか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:etax_on_time","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"申告書と決算書等の情報を期限内にe-Taxで送信したか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:bs_pl_attached","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"控除の記載・貸借対照表と損益計算書等の添付があるか（2026年）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:filed_on_time","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"期限内に申告したか（2026年）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:yuryo_denshi_choubo","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"優良な電子帳簿の保存・届出要件を満たすか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:books_electronic","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"仕訳帳・総勘定元帳を最初から電子保存しているか（2027年）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:denshi_torihiki_measures","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"デジタルシームレス保存・届出要件を満たすか（2027年）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:prior2_gross_revenue_jigyo","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"前々年の事業の総収入金額（円、2027年判定用）","rdfs:range":{"@id":"xsd:integer"}},
    {"@id":"ex:prior2_gross_revenue_fudosan","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"前々年の不動産の総収入金額（円、2027年判定用）","rdfs:range":{"@id":"xsd:integer"}},
    {
      "@id": "ex:BlueReturn",
      "@type": "owl:Class",
      "skos:prefLabel": "青色申告特別控除（2026・2027年分の上限区分）",
      "onto:property": [
        {"@id":"ex:tax_year"},
        {"@id":"ex:blue_return"},
        {"@id":"ex:has_jigyo"},
        {"@id":"ex:has_fudosan_jigyo"},
        {"@id":"ex:cash_basis_67"},
        {"@id":"ex:double_entry"},
        {"@id":"ex:etax_on_time"},
        {"@id":"ex:bs_pl_attached"},
        {"@id":"ex:filed_on_time"},
        {"@id":"ex:yuryo_denshi_choubo"},
        {"@id":"ex:books_electronic"},
        {"@id":"ex:denshi_torihiki_measures"},
        {"@id":"ex:prior2_gross_revenue_jigyo"},
        {"@id":"ex:prior2_gross_revenue_fudosan"}
      ]
    },
    {
      "@id": "ex:Blue2026Tier65",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2"},{"@id":"ex:source/sochiho-kisoku-9-6"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2026年分・最高65万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2026},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                      ]
                    }
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true},{"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:bs_pl_attached"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:filed_on_time"},"owl:hasValue":true}]}}]
                    }
                  }
                ]
              }
            },
            {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:yuryo_denshi_choubo"},"owl:hasValue":true}]}}
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2026Tier55",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2"},{"@id":"ex:source/sochiho-kisoku-9-6"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2026年分・最高55万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2026},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                      ]
                    }
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true},{"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:bs_pl_attached"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:filed_on_time"},"owl:hasValue":true}]}}]
                    }
                  }
                ]
              }
            },
            {"@type":"owl:Class","owl:complementOf":{"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:yuryo_denshi_choubo"},"owl:hasValue":true}]}}}
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2026Tier10",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2"},{"@id":"ex:source/sochiho-kisoku-9-6"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2026年分・最高10万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2026},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {
                      "@type": "owl:Class",
                      "owl:intersectionOf": {
                        "@list": [
                          {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                        ]
                      }
                    },
                    {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true},{"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:bs_pl_attached"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:filed_on_time"},"owl:hasValue":true}]}}]
                      }
                    }
                  ]
                }
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2027Tier75",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2-r20270101"},{"@id":"ex:source/sochiho-kisoku-9-6-r20270101"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2027年分・最高75万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2027},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                      ]
                    }
                  },
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true}
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:books_electronic"},"owl:hasValue":true},
                  {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:yuryo_denshi_choubo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:denshi_torihiki_measures"},"owl:hasValue":true}]}}
                ]
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2027Tier65",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2-r20270101"},{"@id":"ex:source/sochiho-kisoku-9-6-r20270101"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2027年分・最高65万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2027},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                        {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                      ]
                    }
                  },
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true}
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:books_electronic"},"owl:hasValue":true},
                    {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:yuryo_denshi_choubo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:denshi_torihiki_measures"},"owl:hasValue":true}]}}
                  ]
                }
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2027Tier10",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2-r20270101"},{"@id":"ex:source/sochiho-kisoku-9-6-r20270101"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2027年分・最高10万円の候補",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2027},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {
                      "@type": "owl:Class",
                      "owl:intersectionOf": {
                        "@list": [
                          {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                        ]
                      }
                    },
                    {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true}
                  ]
                }
              }
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                    {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:prior2_gross_revenue_jigyo"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":10000000}]}}}]
                            }
                          },
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [
                                {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true},
                                {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:prior2_gross_revenue_fudosan"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":10000000}]}}}
                              ]
                            }
                          }
                        ]
                      }
                    }
                  ]
                }
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2027Tier0",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/sochiho-25-2-r20270101"},{"@id":"ex:source/sochiho-kisoku-9-6-r20270101"},{"@id":"ex:source/sochiho-fusoku-r8-12-33"}],
      "skos:prefLabel": "2027年分・10万円の段の制限に該当",
      "rdfs:subClassOf": [{"@id":"ex:BlueReturn"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:BlueReturn"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:tax_year"},"owl:hasValue":2027},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {
                      "@type": "owl:Class",
                      "owl:intersectionOf": {
                        "@list": [
                          {"@type":"owl:Class","owl:unionOf":{"@list":[{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true}]}},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                          {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:double_entry"},"owl:hasValue":true}
                        ]
                      }
                    },
                    {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:etax_on_time"},"owl:hasValue":true}
                  ]
                }
              }
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:cash_basis_67"},"owl:hasValue":false},
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_jigyo"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:prior2_gross_revenue_jigyo"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":10000000}]}}}]
                          }
                        },
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [
                              {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:has_fudosan_jigyo"},"owl:hasValue":true},
                              {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:prior2_gross_revenue_fudosan"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":10000000}]}}}
                            ]
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            }
          ]
        }
      }
    }
  ]
}
```

## テスト例

```json
{
  "individuals": {"paper":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"paper":{"Blue2026Tier65":"refuted","Blue2026Tier55":"entailed","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"quality":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":true,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"quality":{"Blue2026Tier65":"entailed","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"online":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":true,"bs_pl_attached":false,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"online":{"Blue2026Tier65":"entailed","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"simple":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":false,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"simple":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"entailed","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {
    "smallRevenue": {"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}
  },
  "expected": {"smallRevenue":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"entailed","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"highRevenue":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000001}}},
  "expected": {"highRevenue":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"entailed"}}
}
```

```json
{
  "individuals": {"digital":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":true,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"digital":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"entailed","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"seamless":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":true,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":true,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"seamless":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"entailed","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"otherYear":{"types":["BlueReturn"],"values":{"tax_year":2025,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"otherYear":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"missingRevenue":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false}}},
  "expected": {"missingRevenue":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"unknown","Blue2027Tier0":"unknown"}}
}
```

```json
{
  "individuals": {"missingMeasures":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":true,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"missingMeasures":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"unknown","Blue2027Tier65":"unknown","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"missingQuality":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"missingQuality":{"Blue2026Tier65":"unknown","Blue2026Tier55":"unknown","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"missingDeadline":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"missingDeadline":{"Blue2026Tier65":"refuted","Blue2026Tier55":"unknown","Blue2026Tier10":"unknown","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"latePaper":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":false,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"latePaper":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"entailed","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"noApproval":{"types":["BlueReturn"],"values":{"tax_year":2026,"blue_return":false,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"noApproval":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"paperBooks":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":false,"double_entry":true,"etax_on_time":true,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":false,"denshi_torihiki_measures":true,"prior2_gross_revenue_jigyo":10000000}}},
  "expected": {"paperBooks":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"entailed","Blue2027Tier10":"refuted","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {"cashBasis":{"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":true,"has_fudosan_jigyo":false,"cash_basis_67":true,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_jigyo":10000001}}},
  "expected": {"cashBasis":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"entailed","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {
    "rentalAtLimit": {"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":false,"has_fudosan_jigyo":true,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_fudosan":10000000}}
  },
  "expected": {"rentalAtLimit":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"entailed","Blue2027Tier0":"refuted"}}
}
```

```json
{
  "individuals": {
    "rentalOver": {"types":["BlueReturn"],"values":{"tax_year":2027,"blue_return":true,"has_jigyo":false,"has_fudosan_jigyo":true,"cash_basis_67":false,"double_entry":true,"etax_on_time":false,"bs_pl_attached":true,"filed_on_time":true,"yuryo_denshi_choubo":false,"books_electronic":true,"denshi_torihiki_measures":false,"prior2_gross_revenue_fudosan":10000001}}
  },
  "expected": {"rentalOver":{"Blue2026Tier65":"refuted","Blue2026Tier55":"refuted","Blue2026Tier10":"refuted","Blue2027Tier75":"refuted","Blue2027Tier65":"refuted","Blue2027Tier10":"refuted","Blue2027Tier0":"entailed"}}
}
```
