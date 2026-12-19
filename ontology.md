---
type: Ontology
title: "個人事業の所得税（jp-tax-okf・参考判定）"
description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。"
stale_after: "2027-01-01"
---

# 個人事業の所得税を確認する

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

Accounting の「OKF のルールで判定」で対象を選びます。未確認の項目は未回答にしてください。
「該当」は記載した条件についての結果です。必要経費や控除の金額、処理の有利不利は計算しません。

- 減価償却資産は業務に使った1単位ごとに入力します。中小特例の判定期間は取得日が2020-04-01〜2029-03-31のものに限ります。年の限度は今回分を含む合計で確認します。開廃業年は300万円×業務月数÷12です。一括償却と中小特例は併用しません。
- 必要経費は一般の業務費用について年末の債務確定と不算入項目を確認します。償却費・現金主義等の特例は対象外です。
- 家事関連費の業務割合は0.01%単位で入力します。50%なら5000です。対象は業務に必要な部分だけです。
- 青色申告特別控除は2026年分・2027年分だけを扱います。所得額による上限は別途確認してください。2027年分で二つの事業を営む場合は、いずれかの前々年の総収入金額が基準を超えると制限対象とする見本の解釈を使います。この解釈は未確認です。
- 対象期間外の「非該当」は、この見本に適用するルールがないことを表します。

根拠の資料は同じフォルダの sources にあります。判定結果から開けます。
Local LLM Hub または LLM Hub の「オントロジーをテスト」で末尾の例と期待値を照合できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

```jsonld
{
  "@context": {
    "owl": "http://www.w3.org/2002/07/owl#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
    "skos": "http://www.w3.org/2004/02/skos/core#",
    "dct": "http://purl.org/dc/terms/",
    "onto": "https://github.com/takeshy/onto-ts#",
    "ex": {
      "@id": "https://github.com/takeshy/jp-tax-okf#",
      "@prefix": true
    }
  },
  "@graph": [
    {
      "@id": "https://github.com/takeshy/jp-tax-okf#",
      "@type": "owl:Ontology",
      "dct:title": "個人事業の所得税（jp-tax-okf・参考判定）"
    },
    {
      "@id": "ex:source/shotokuzeiho-shikorei-138",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-shikorei-138",
      "dct:title": "所得税法施行令 第138条（少額の減価償却資産の取得価額の必要経費算入）",
      "dct:references": "/sources/shotokuzeiho-shikorei-138.md"
    },
    {
      "@id": "ex:source/shotokuzeiho-shikorei-139",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-shikorei-139",
      "dct:title": "所得税法施行令 第139条（一括償却資産の必要経費算入）",
      "dct:references": "/sources/shotokuzeiho-shikorei-139.md"
    },
    {
      "@id": "ex:source/shotokuzeiho-49-1",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-49-1",
      "dct:title": "所得税法 第49条第1項（減価償却資産の償却費の計算及びその償却の方法）",
      "dct:references": "/sources/shotokuzeiho-49-1.md"
    },
    {
      "@id": "ex:source/sochiho-28-2-r20260101",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-28-2-r20260101",
      "dct:title": "租税特別措置法 第28条の2（2026-03-31以前に取得した資産に適用される旧条文）（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）",
      "dct:references": "/sources/sochiho-28-2-r20260101.md"
    },
    {
      "@id": "ex:source/sochiho-shikorei-18-5-r20260101",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-shikorei-18-5-r20260101",
      "dct:title": "租税特別措置法施行令 第18条の5（2026-03-31以前に取得した資産に適用される旧条文）（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）",
      "dct:references": "/sources/sochiho-shikorei-18-5-r20260101.md"
    },
    {
      "@id": "ex:source/sochiho-fusoku-r8-12-35",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-fusoku-r8-12-35",
      "dct:title": "租税特別措置法 附則（令和八年法律第十二号）第35条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）",
      "dct:references": "/sources/sochiho-fusoku-r8-12-35.md"
    },
    {
      "@id": "ex:source/sochiho-shikorei-fusoku-r8-98-9",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-shikorei-fusoku-r8-98-9",
      "dct:title": "租税特別措置法施行令 附則（令和八年政令第九十八号）第9条（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例に関する経過措置）",
      "dct:references": "/sources/sochiho-shikorei-fusoku-r8-98-9.md"
    },
    {
      "@id": "ex:source/sochiho-28-2",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-28-2",
      "dct:title": "租税特別措置法 第28条の2（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）",
      "dct:references": "/sources/sochiho-28-2.md"
    },
    {
      "@id": "ex:source/sochiho-shikorei-18-5",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-shikorei-18-5",
      "dct:title": "租税特別措置法施行令 第18条の5（中小事業者の少額減価償却資産の取得価額の必要経費算入の特例）",
      "dct:references": "/sources/sochiho-shikorei-18-5.md"
    },
    {
      "@id": "ex:source/shotokuzeiho-37",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-37",
      "dct:title": "所得税法 第37条（必要経費）",
      "dct:references": "/sources/shotokuzeiho-37.md"
    },
    {
      "@id": "ex:source/kihon-tsutatsu-37-1-37-2",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "kihon-tsutatsu-37-1-37-2",
      "dct:title": "所得税基本通達 37－1・37－2（債務が確定している費用）",
      "dct:references": "/sources/kihon-tsutatsu-37-1-37-2.md"
    },
    {
      "@id": "ex:source/shotokuzeiho-45-1",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-45-1",
      "dct:title": "所得税法 第45条第1項（家事関連費等の必要経費不算入等）",
      "dct:references": "/sources/shotokuzeiho-45-1.md"
    },
    {
      "@id": "ex:source/shotokuzeiho-shikorei-96",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "shotokuzeiho-shikorei-96",
      "dct:title": "所得税法施行令 第96条（家事関連費）",
      "dct:references": "/sources/shotokuzeiho-shikorei-96.md"
    },
    {
      "@id": "ex:source/kihon-tsutatsu-45-1-45-2",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "kihon-tsutatsu-45-1-45-2",
      "dct:title": "所得税基本通達 45－1・45－2（家事関連費）",
      "dct:references": "/sources/kihon-tsutatsu-45-1-45-2.md"
    },
    {
      "@id": "ex:source/sochiho-25-2",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-25-2",
      "dct:title": "租税特別措置法 第25条の2（青色申告特別控除）",
      "dct:references": "/sources/sochiho-25-2.md"
    },
    {
      "@id": "ex:source/sochiho-kisoku-9-6",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-kisoku-9-6",
      "dct:title": "租税特別措置法施行規則 第9条の6（青色申告特別控除）",
      "dct:references": "/sources/sochiho-kisoku-9-6.md"
    },
    {
      "@id": "ex:source/sochiho-fusoku-r8-12-33",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-fusoku-r8-12-33",
      "dct:title": "所得税法等の一部を改正する法律（令和八年法律第十二号）附則 第33条（青色申告特別控除に関する経過措置）",
      "dct:references": "/sources/sochiho-fusoku-r8-12-33.md"
    },
    {
      "@id": "ex:source/sochiho-25-2-r20270101",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-25-2-r20270101",
      "dct:title": "租税特別措置法 第25条の2（2027-01-01施行版）（青色申告特別控除）",
      "dct:references": "/sources/sochiho-25-2-r20270101.md"
    },
    {
      "@id": "ex:source/sochiho-kisoku-9-6-r20270101",
      "@type": "dct:BibliographicResource",
      "dct:identifier": "sochiho-kisoku-9-6-r20270101",
      "dct:title": "租税特別措置法施行規則 第9条の6（2027-01-01施行版）（青色申告特別控除）",
      "dct:references": "/sources/sochiho-kisoku-9-6-r20270101.md"
    },
    {
      "@id": "ex:acquisition_cost",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "1単位の取得価額（円）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:acquired_on",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "取得日",
      "rdfs:range": {
        "@id": "xsd:date"
      }
    },
    {
      "@id": "ex:lease_asset",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "リース資産か",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:useful_life_under_1_year",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "使用可能期間が1年未満か",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:lent_not_main_business",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "主要な業務以外の貸付け用か",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:blue_return",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "青色申告の承認を受け、青色申告するか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:employees",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "常時使用する従業員数（人）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:within_annual_cap",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "今回分を含め年300万円以内か（開廃業年は月割り）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:business_expense",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "その年の収入に直接必要な費用またはその年の業務上の費用か",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:excluded_by_45",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "所得税法45条の不算入項目に該当するか（例外を除く）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:obligation",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "年末までに債務が成立したか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:event_occurred",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "年末までに給付の原因となる事実が発生したか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:estimable",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "年末までに金額を合理的に算定できたか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:business_share_bp",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "業務に必要な割合（0.01%単位、50%なら5000）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:separable",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "業務に必要な部分を明らかに区分できるか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:documented",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "取引記録等から業務に直接必要な部分が明らかか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:tax_year",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "申告の対象年（2026 または 2027）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:has_jigyo",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "事業所得を生ずべき事業を営むか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:has_fudosan_jigyo",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "不動産所得を生ずべき事業を事業的規模で営むか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:cash_basis_67",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "現金主義の特例の適用を受けるか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:double_entry",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "正規の簿記等の要件を満たすか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:etax_on_time",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "申告書と決算書等の情報を期限内にe-Taxで送信したか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:bs_pl_attached",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "控除の記載・貸借対照表と損益計算書等の添付があるか（2026年）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:filed_on_time",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "期限内に申告したか（2026年）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:yuryo_denshi_choubo",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "優良な電子帳簿の保存・届出要件を満たすか",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:books_electronic",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "仕訳帳・総勘定元帳を最初から電子保存しているか（2027年）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:denshi_torihiki_measures",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "デジタルシームレス保存・届出要件を満たすか（2027年）",
      "rdfs:range": {
        "@id": "xsd:boolean"
      }
    },
    {
      "@id": "ex:prior2_gross_revenue_jigyo",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "前々年の事業の総収入金額（円、2027年判定用）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:prior2_gross_revenue_fudosan",
      "@type": [
        "owl:DatatypeProperty",
        "owl:FunctionalProperty"
      ],
      "rdfs:label": "前々年の不動産の総収入金額（円、2027年判定用）",
      "rdfs:range": {
        "@id": "xsd:integer"
      }
    },
    {
      "@id": "ex:Asset",
      "@type": "owl:Class",
      "skos:prefLabel": "業務に使った減価償却資産（処理の候補）",
      "onto:property": [
        {
          "@id": "ex:acquisition_cost"
        },
        {
          "@id": "ex:acquired_on"
        },
        {
          "@id": "ex:lease_asset"
        },
        {
          "@id": "ex:useful_life_under_1_year"
        },
        {
          "@id": "ex:lent_not_main_business"
        },
        {
          "@id": "ex:blue_return"
        },
        {
          "@id": "ex:employees"
        },
        {
          "@id": "ex:within_annual_cap"
        }
      ]
    },
    {
      "@id": "ex:ShogakuAsset",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-shikorei-138"
        }
      ],
      "skos:prefLabel": "少額資産等の全額経費算入",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Asset"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Asset"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lease_asset"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquisition_cost"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minExclusive": 0
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Class",
              "owl:unionOf": {
                "@list": [
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:useful_life_under_1_year"
                    },
                    "owl:hasValue": true
                  },
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:lent_not_main_business"
                          },
                          "owl:hasValue": false
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:acquisition_cost"
                          },
                          "owl:someValuesFrom": {
                            "@type": "rdfs:Datatype",
                            "owl:onDatatype": {
                              "@id": "xsd:integer"
                            },
                            "owl:withRestrictions": {
                              "@list": [
                                {
                                  "xsd:maxExclusive": 100000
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
          ]
        }
      }
    },
    {
      "@id": "ex:IkkatsuOption",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-shikorei-138"
        },
        {
          "@id": "ex:source/shotokuzeiho-shikorei-139"
        }
      ],
      "skos:prefLabel": "一括償却の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Asset"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Asset"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lease_asset"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lent_not_main_business"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Restriction",
                "owl:onProperty": {
                  "@id": "ex:useful_life_under_1_year"
                },
                "owl:hasValue": true
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquisition_cost"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": 100000
                    },
                    {
                      "xsd:maxExclusive": 200000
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
      "@id": "ex:NormalOption",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-shikorei-138"
        },
        {
          "@id": "ex:source/shotokuzeiho-49-1"
        }
      ],
      "skos:prefLabel": "通常の減価償却の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Asset"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Asset"
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:lease_asset"
                    },
                    "owl:hasValue": false
                  },
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:acquisition_cost"
                    },
                    "owl:someValuesFrom": {
                      "@type": "rdfs:Datatype",
                      "owl:onDatatype": {
                        "@id": "xsd:integer"
                      },
                      "owl:withRestrictions": {
                        "@list": [
                          {
                            "xsd:minExclusive": 0
                          }
                        ]
                      }
                    }
                  },
                  {
                    "@type": "owl:Class",
                    "owl:complementOf": {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:useful_life_under_1_year"
                            },
                            "owl:hasValue": true
                          },
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:lent_not_main_business"
                                  },
                                  "owl:hasValue": false
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:acquisition_cost"
                                  },
                                  "owl:someValuesFrom": {
                                    "@type": "rdfs:Datatype",
                                    "owl:onDatatype": {
                                      "@id": "xsd:integer"
                                    },
                                    "owl:withRestrictions": {
                                      "@list": [
                                        {
                                          "xsd:maxExclusive": 100000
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
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-shikorei-138"
        },
        {
          "@id": "ex:source/sochiho-28-2-r20260101"
        },
        {
          "@id": "ex:source/sochiho-shikorei-18-5-r20260101"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-35"
        },
        {
          "@id": "ex:source/sochiho-shikorei-fusoku-r8-98-9"
        }
      ],
      "skos:prefLabel": "中小事業者の特例の候補（2020-04-01〜2026-03-31 取得）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Asset"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Asset"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lease_asset"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lent_not_main_business"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Restriction",
                "owl:onProperty": {
                  "@id": "ex:useful_life_under_1_year"
                },
                "owl:hasValue": true
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:within_annual_cap"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquired_on"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:date"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": {
                        "@type": "xsd:date",
                        "@value": "2020-04-01"
                      }
                    },
                    {
                      "xsd:maxInclusive": {
                        "@type": "xsd:date",
                        "@value": "2026-03-31"
                      }
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquisition_cost"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": 100000
                    },
                    {
                      "xsd:maxExclusive": 300000
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:employees"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": 0
                    },
                    {
                      "xsd:maxInclusive": 500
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
      "@id": "ex:ChushoTokureiOption",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-shikorei-138"
        },
        {
          "@id": "ex:source/sochiho-28-2"
        },
        {
          "@id": "ex:source/sochiho-shikorei-18-5"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-35"
        },
        {
          "@id": "ex:source/sochiho-shikorei-fusoku-r8-98-9"
        }
      ],
      "skos:prefLabel": "中小事業者の特例の候補（2026-04-01〜2029-03-31 取得）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Asset"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Asset"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lease_asset"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:lent_not_main_business"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Restriction",
                "owl:onProperty": {
                  "@id": "ex:useful_life_under_1_year"
                },
                "owl:hasValue": true
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:within_annual_cap"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquired_on"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:date"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": {
                        "@type": "xsd:date",
                        "@value": "2026-04-01"
                      }
                    },
                    {
                      "xsd:maxInclusive": {
                        "@type": "xsd:date",
                        "@value": "2029-03-31"
                      }
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:acquisition_cost"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": 100000
                    },
                    {
                      "xsd:maxExclusive": 400000
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:employees"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minInclusive": 0
                    },
                    {
                      "xsd:maxInclusive": 400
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
      "@id": "ex:Expense",
      "@type": "owl:Class",
      "skos:prefLabel": "必要経費（一般の業務費用・債務確定の確認）",
      "onto:property": [
        {
          "@id": "ex:business_expense"
        },
        {
          "@id": "ex:excluded_by_45"
        },
        {
          "@id": "ex:obligation"
        },
        {
          "@id": "ex:event_occurred"
        },
        {
          "@id": "ex:estimable"
        }
      ]
    },
    {
      "@id": "ex:DebtFixed",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-37"
        },
        {
          "@id": "ex:source/kihon-tsutatsu-37-1-37-2"
        }
      ],
      "skos:prefLabel": "債務確定の3要件",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Expense"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Expense"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:obligation"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:event_occurred"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:estimable"
              },
              "owl:hasValue": true
            }
          ]
        }
      }
    },
    {
      "@id": "ex:ExpenseCandidate",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-37"
        },
        {
          "@id": "ex:source/kihon-tsutatsu-37-1-37-2"
        },
        {
          "@id": "ex:source/shotokuzeiho-45-1"
        }
      ],
      "skos:prefLabel": "必要経費の候補（償却費・特例を除く）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:Expense"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:Expense"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:business_expense"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:excluded_by_45"
              },
              "owl:hasValue": false
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:obligation"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:event_occurred"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:estimable"
              },
              "owl:hasValue": true
            }
          ]
        }
      }
    },
    {
      "@id": "ex:SharedExpense",
      "@type": "owl:Class",
      "skos:prefLabel": "家事関連費（業務分だけを判定）",
      "onto:property": [
        {
          "@id": "ex:business_share_bp"
        },
        {
          "@id": "ex:separable"
        },
        {
          "@id": "ex:blue_return"
        },
        {
          "@id": "ex:documented"
        }
      ]
    },
    {
      "@id": "ex:MajorBusinessUse",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-45-1"
        },
        {
          "@id": "ex:source/shotokuzeiho-shikorei-96"
        },
        {
          "@id": "ex:source/kihon-tsutatsu-45-1-45-2"
        }
      ],
      "skos:prefLabel": "業務が主で区分可能（令96条1号）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:SharedExpense"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:SharedExpense"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:business_share_bp"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minExclusive": 5000
                    },
                    {
                      "xsd:maxInclusive": 10000
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:separable"
              },
              "owl:hasValue": true
            }
          ]
        }
      }
    },
    {
      "@id": "ex:MinorBusinessUse",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-45-1"
        },
        {
          "@id": "ex:source/shotokuzeiho-shikorei-96"
        },
        {
          "@id": "ex:source/kihon-tsutatsu-45-1-45-2"
        }
      ],
      "skos:prefLabel": "50%以下でも区分可能（通達45－2ただし書）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:SharedExpense"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:SharedExpense"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:business_share_bp"
              },
              "owl:someValuesFrom": {
                "@type": "rdfs:Datatype",
                "owl:onDatatype": {
                  "@id": "xsd:integer"
                },
                "owl:withRestrictions": {
                  "@list": [
                    {
                      "xsd:minExclusive": 0
                    },
                    {
                      "xsd:maxInclusive": 5000
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:separable"
              },
              "owl:hasValue": true
            }
          ]
        }
      }
    },
    {
      "@id": "ex:BlueRecordedUse",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/shotokuzeiho-45-1"
        },
        {
          "@id": "ex:source/shotokuzeiho-shikorei-96"
        },
        {
          "@id": "ex:source/kihon-tsutatsu-45-1-45-2"
        }
      ],
      "skos:prefLabel": "青色申告の記録で明らかな部分（令96条2号）",
      "rdfs:subClassOf": [
        {
          "@id": "ex:SharedExpense"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:SharedExpense"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:documented"
              },
              "owl:hasValue": true
            }
          ]
        }
      }
    },
    {
      "@id": "ex:BlueReturn",
      "@type": "owl:Class",
      "skos:prefLabel": "青色申告特別控除（2026・2027年分の上限区分）",
      "onto:property": [
        {
          "@id": "ex:tax_year"
        },
        {
          "@id": "ex:blue_return"
        },
        {
          "@id": "ex:has_jigyo"
        },
        {
          "@id": "ex:has_fudosan_jigyo"
        },
        {
          "@id": "ex:cash_basis_67"
        },
        {
          "@id": "ex:double_entry"
        },
        {
          "@id": "ex:etax_on_time"
        },
        {
          "@id": "ex:bs_pl_attached"
        },
        {
          "@id": "ex:filed_on_time"
        },
        {
          "@id": "ex:yuryo_denshi_choubo"
        },
        {
          "@id": "ex:books_electronic"
        },
        {
          "@id": "ex:denshi_torihiki_measures"
        },
        {
          "@id": "ex:prior2_gross_revenue_jigyo"
        },
        {
          "@id": "ex:prior2_gross_revenue_fudosan"
        }
      ]
    },
    {
      "@id": "ex:Blue2026Tier65",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2026年分・最高65万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2026
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:unionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_fudosan_jigyo"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:cash_basis_67"
                          },
                          "owl:hasValue": false
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:double_entry"
                          },
                          "owl:hasValue": true
                        }
                      ]
                    }
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:etax_on_time"
                          },
                          "owl:hasValue": true
                        },
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:bs_pl_attached"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:filed_on_time"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:unionOf": {
                "@list": [
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:etax_on_time"
                    },
                    "owl:hasValue": true
                  },
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:yuryo_denshi_choubo"
                    },
                    "owl:hasValue": true
                  }
                ]
              }
            }
          ]
        }
      }
    },
    {
      "@id": "ex:Blue2026Tier55",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2026年分・最高55万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2026
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:unionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_fudosan_jigyo"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:cash_basis_67"
                          },
                          "owl:hasValue": false
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:double_entry"
                          },
                          "owl:hasValue": true
                        }
                      ]
                    }
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:etax_on_time"
                          },
                          "owl:hasValue": true
                        },
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:bs_pl_attached"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:filed_on_time"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        }
                      ]
                    }
                  }
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:unionOf": {
                  "@list": [
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:etax_on_time"
                      },
                      "owl:hasValue": true
                    },
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:yuryo_denshi_choubo"
                      },
                      "owl:hasValue": true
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
      "@id": "ex:Blue2026Tier10",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2026年分・最高10万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2026
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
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
                          {
                            "@type": "owl:Class",
                            "owl:unionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_jigyo"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_fudosan_jigyo"
                                  },
                                  "owl:hasValue": true
                                }
                              ]
                            }
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:cash_basis_67"
                            },
                            "owl:hasValue": false
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:double_entry"
                            },
                            "owl:hasValue": true
                          }
                        ]
                      }
                    },
                    {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:etax_on_time"
                            },
                            "owl:hasValue": true
                          },
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:bs_pl_attached"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:filed_on_time"
                                  },
                                  "owl:hasValue": true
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
      }
    },
    {
      "@id": "ex:Blue2027Tier75",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2-r20270101"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6-r20270101"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2027年分・最高75万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2027
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:unionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_fudosan_jigyo"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:cash_basis_67"
                          },
                          "owl:hasValue": false
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:double_entry"
                          },
                          "owl:hasValue": true
                        }
                      ]
                    }
                  },
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:etax_on_time"
                    },
                    "owl:hasValue": true
                  }
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:books_electronic"
                    },
                    "owl:hasValue": true
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:yuryo_denshi_choubo"
                          },
                          "owl:hasValue": true
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:denshi_torihiki_measures"
                          },
                          "owl:hasValue": true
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
    },
    {
      "@id": "ex:Blue2027Tier65",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2-r20270101"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6-r20270101"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2027年分・最高65万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2027
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Class",
                    "owl:intersectionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:unionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_fudosan_jigyo"
                                },
                                "owl:hasValue": true
                              }
                            ]
                          }
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:cash_basis_67"
                          },
                          "owl:hasValue": false
                        },
                        {
                          "@type": "owl:Restriction",
                          "owl:onProperty": {
                            "@id": "ex:double_entry"
                          },
                          "owl:hasValue": true
                        }
                      ]
                    }
                  },
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:etax_on_time"
                    },
                    "owl:hasValue": true
                  }
                ]
              }
            },
            {
              "@type": "owl:Class",
              "owl:complementOf": {
                "@type": "owl:Class",
                "owl:intersectionOf": {
                  "@list": [
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:books_electronic"
                      },
                      "owl:hasValue": true
                    },
                    {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:yuryo_denshi_choubo"
                            },
                            "owl:hasValue": true
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:denshi_torihiki_measures"
                            },
                            "owl:hasValue": true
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
      "@id": "ex:Blue2027Tier10",
      "@type": "owl:Class",
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2-r20270101"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6-r20270101"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2027年分・最高10万円の候補",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2027
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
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
                          {
                            "@type": "owl:Class",
                            "owl:unionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_jigyo"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_fudosan_jigyo"
                                  },
                                  "owl:hasValue": true
                                }
                              ]
                            }
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:cash_basis_67"
                            },
                            "owl:hasValue": false
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:double_entry"
                            },
                            "owl:hasValue": true
                          }
                        ]
                      }
                    },
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:etax_on_time"
                      },
                      "owl:hasValue": true
                    }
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
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:cash_basis_67"
                      },
                      "owl:hasValue": false
                    },
                    {
                      "@type": "owl:Class",
                      "owl:unionOf": {
                        "@list": [
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_jigyo"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:prior2_gross_revenue_jigyo"
                                  },
                                  "owl:someValuesFrom": {
                                    "@type": "rdfs:Datatype",
                                    "owl:onDatatype": {
                                      "@id": "xsd:integer"
                                    },
                                    "owl:withRestrictions": {
                                      "@list": [
                                        {
                                          "xsd:minExclusive": 10000000
                                        }
                                      ]
                                    }
                                  }
                                }
                              ]
                            }
                          },
                          {
                            "@type": "owl:Class",
                            "owl:intersectionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_fudosan_jigyo"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:prior2_gross_revenue_fudosan"
                                  },
                                  "owl:someValuesFrom": {
                                    "@type": "rdfs:Datatype",
                                    "owl:onDatatype": {
                                      "@id": "xsd:integer"
                                    },
                                    "owl:withRestrictions": {
                                      "@list": [
                                        {
                                          "xsd:minExclusive": 10000000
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
      "dct:source": [
        {
          "@id": "ex:source/sochiho-25-2-r20270101"
        },
        {
          "@id": "ex:source/sochiho-kisoku-9-6-r20270101"
        },
        {
          "@id": "ex:source/sochiho-fusoku-r8-12-33"
        }
      ],
      "skos:prefLabel": "2027年分・10万円の段の制限に該当",
      "rdfs:subClassOf": [
        {
          "@id": "ex:BlueReturn"
        }
      ],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {
              "@id": "ex:BlueReturn"
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:tax_year"
              },
              "owl:hasValue": 2027
            },
            {
              "@type": "owl:Restriction",
              "owl:onProperty": {
                "@id": "ex:blue_return"
              },
              "owl:hasValue": true
            },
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
                          {
                            "@type": "owl:Class",
                            "owl:unionOf": {
                              "@list": [
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_jigyo"
                                  },
                                  "owl:hasValue": true
                                },
                                {
                                  "@type": "owl:Restriction",
                                  "owl:onProperty": {
                                    "@id": "ex:has_fudosan_jigyo"
                                  },
                                  "owl:hasValue": true
                                }
                              ]
                            }
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:cash_basis_67"
                            },
                            "owl:hasValue": false
                          },
                          {
                            "@type": "owl:Restriction",
                            "owl:onProperty": {
                              "@id": "ex:double_entry"
                            },
                            "owl:hasValue": true
                          }
                        ]
                      }
                    },
                    {
                      "@type": "owl:Restriction",
                      "owl:onProperty": {
                        "@id": "ex:etax_on_time"
                      },
                      "owl:hasValue": true
                    }
                  ]
                }
              }
            },
            {
              "@type": "owl:Class",
              "owl:intersectionOf": {
                "@list": [
                  {
                    "@type": "owl:Restriction",
                    "owl:onProperty": {
                      "@id": "ex:cash_basis_67"
                    },
                    "owl:hasValue": false
                  },
                  {
                    "@type": "owl:Class",
                    "owl:unionOf": {
                      "@list": [
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:prior2_gross_revenue_jigyo"
                                },
                                "owl:someValuesFrom": {
                                  "@type": "rdfs:Datatype",
                                  "owl:onDatatype": {
                                    "@id": "xsd:integer"
                                  },
                                  "owl:withRestrictions": {
                                    "@list": [
                                      {
                                        "xsd:minExclusive": 10000000
                                      }
                                    ]
                                  }
                                }
                              }
                            ]
                          }
                        },
                        {
                          "@type": "owl:Class",
                          "owl:intersectionOf": {
                            "@list": [
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:has_fudosan_jigyo"
                                },
                                "owl:hasValue": true
                              },
                              {
                                "@type": "owl:Restriction",
                                "owl:onProperty": {
                                  "@id": "ex:prior2_gross_revenue_fudosan"
                                },
                                "owl:someValuesFrom": {
                                  "@type": "rdfs:Datatype",
                                  "owl:onDatatype": {
                                    "@id": "xsd:integer"
                                  },
                                  "owl:withRestrictions": {
                                    "@list": [
                                      {
                                        "xsd:minExclusive": 10000000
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

```json
{
  "individuals": {
    "low": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 99999,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "boundary": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 100000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "poolLimit": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 200000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "old": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 299999,
        "acquired_on": "2026-03-31",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 500,
        "within_annual_cap": true
      }
    },
    "oldLimit": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 300000,
        "acquired_on": "2026-03-31",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "new": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 399999,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "newLimit": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 400000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "staffLimit": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 401,
        "within_annual_cap": true
      }
    },
    "lastDate": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2029-03-31",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "expired": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2029-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "short": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": true,
        "lent_not_main_business": true,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "lease": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": true,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "capExceeded": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": false
      }
    },
    "capUnknown": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400
      }
    },
    "missingStaff": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "acquired_on": "2026-04-01",
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "within_annual_cap": true
      }
    },
    "missingDate": {
      "types": [
        "Asset"
      ],
      "values": {
        "acquisition_cost": 150000,
        "lease_asset": false,
        "useful_life_under_1_year": false,
        "lent_not_main_business": false,
        "blue_return": true,
        "employees": 400,
        "within_annual_cap": true
      }
    },
    "fixed": {
      "types": [
        "Expense"
      ],
      "values": {
        "business_expense": true,
        "excluded_by_45": false,
        "obligation": true,
        "event_occurred": true,
        "estimable": true
      }
    },
    "private": {
      "types": [
        "Expense"
      ],
      "values": {
        "business_expense": true,
        "excluded_by_45": true,
        "obligation": true,
        "event_occurred": true,
        "estimable": true
      }
    },
    "notYet": {
      "types": [
        "Expense"
      ],
      "values": {
        "business_expense": true,
        "excluded_by_45": false,
        "obligation": true,
        "event_occurred": false,
        "estimable": true
      }
    },
    "missingAmount": {
      "types": [
        "Expense"
      ],
      "values": {
        "business_expense": true,
        "excluded_by_45": false,
        "obligation": true,
        "event_occurred": true
      }
    },
    "half": {
      "types": [
        "SharedExpense"
      ],
      "values": {
        "business_share_bp": 5000,
        "separable": true
      }
    },
    "majority": {
      "types": [
        "SharedExpense"
      ],
      "values": {
        "business_share_bp": 5001,
        "separable": true,
        "blue_return": false
      }
    },
    "documented": {
      "types": [
        "SharedExpense"
      ],
      "values": {
        "business_share_bp": 2500,
        "blue_return": true,
        "documented": true
      }
    },
    "paper": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2026,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "quality": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2026,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": true,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "online": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2026,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": true,
        "bs_pl_attached": false,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "simple": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2026,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": false,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "smallRevenue": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2027,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "highRevenue": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2027,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000001
      }
    },
    "digital": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2027,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": true,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "seamless": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2027,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": true,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": true,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "otherYear": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2025,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false,
        "prior2_gross_revenue_jigyo": 10000000
      }
    },
    "missingRevenue": {
      "types": [
        "BlueReturn"
      ],
      "values": {
        "tax_year": 2027,
        "blue_return": true,
        "has_jigyo": true,
        "has_fudosan_jigyo": false,
        "cash_basis_67": false,
        "double_entry": true,
        "etax_on_time": false,
        "bs_pl_attached": true,
        "filed_on_time": true,
        "yuryo_denshi_choubo": false,
        "books_electronic": true,
        "denshi_torihiki_measures": false
      }
    }
  },
  "expected": {
    "low": {
      "ShogakuAsset": "entailed",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "refuted"
    },
    "boundary": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "entailed",
      "NormalOption": "entailed"
    },
    "poolLimit": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "entailed",
      "NormalOption": "entailed"
    },
    "old": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "entailed",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "oldLimit": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "new": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "entailed",
      "NormalOption": "entailed"
    },
    "newLimit": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "staffLimit": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "lastDate": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "entailed",
      "NormalOption": "entailed"
    },
    "expired": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "short": {
      "ShogakuAsset": "entailed",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "refuted"
    },
    "lease": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "refuted",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "refuted"
    },
    "capExceeded": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "refuted",
      "NormalOption": "entailed"
    },
    "capUnknown": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "unknown",
      "NormalOption": "entailed"
    },
    "missingStaff": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "refuted",
      "ChushoTokureiOption": "unknown",
      "NormalOption": "entailed"
    },
    "missingDate": {
      "ShogakuAsset": "refuted",
      "IkkatsuOption": "entailed",
      "ChushoBeforeReform": "unknown",
      "ChushoTokureiOption": "unknown",
      "NormalOption": "entailed"
    },
    "fixed": {
      "DebtFixed": "entailed",
      "ExpenseCandidate": "entailed"
    },
    "private": {
      "DebtFixed": "entailed",
      "ExpenseCandidate": "refuted"
    },
    "notYet": {
      "DebtFixed": "refuted",
      "ExpenseCandidate": "refuted"
    },
    "missingAmount": {
      "DebtFixed": "unknown",
      "ExpenseCandidate": "unknown"
    },
    "half": {
      "MajorBusinessUse": "refuted",
      "MinorBusinessUse": "entailed",
      "BlueRecordedUse": "unknown"
    },
    "majority": {
      "MajorBusinessUse": "entailed",
      "MinorBusinessUse": "refuted",
      "BlueRecordedUse": "refuted"
    },
    "documented": {
      "MajorBusinessUse": "refuted",
      "MinorBusinessUse": "unknown",
      "BlueRecordedUse": "entailed"
    },
    "paper": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "entailed",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "quality": {
      "Blue2026Tier65": "entailed",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "online": {
      "Blue2026Tier65": "entailed",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "simple": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "entailed",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "smallRevenue": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "entailed",
      "Blue2027Tier0": "refuted"
    },
    "highRevenue": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "entailed"
    },
    "digital": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "entailed",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "seamless": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "entailed",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "otherYear": {
      "Blue2026Tier65": "refuted",
      "Blue2026Tier55": "refuted",
      "Blue2026Tier10": "refuted",
      "Blue2027Tier75": "refuted",
      "Blue2027Tier65": "refuted",
      "Blue2027Tier10": "refuted",
      "Blue2027Tier0": "refuted"
    },
    "missingRevenue": {
      "Blue2027Tier10": "unknown",
      "Blue2027Tier0": "unknown"
    }
  }
}
```
