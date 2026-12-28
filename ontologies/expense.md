---
type: Ontology
title: "必要経費（jp-tax-okf・参考判定）"
description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。"
stale_after: "2027-01-01"
---

# 必要経費

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

一般の業務費用について年末の債務確定と不算入項目を確認します。償却費・現金主義等の特例は対象外です。

Accounting では未確認の項目は未回答にしてください。対象期間外の「非該当」は、この見本に適用するルールがないことを表します。金額や処理の有利不利は計算しません。
出典は Vault の [OKF の目次](../index.md) から開けます。LLM Hub・Local LLM Hub の「オントロジーをテスト」では 7 件の例を切り替えて確認できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

## 判定例　必要経費の候補（償却費・特例を除く）

年末までに債務が成立し、給付の原因となる事実も発生した費用です。残る確認事項は金額の算定です。

| 年末までに金額を合理的に算定できたか | 判定 | テスト例 |
|---|---|---|
| 未回答 | 未確定 | `missingAmount` |
| はい | 該当 | `fixed` |
| いいえ | 非該当 | `notEstimable` |

図は未回答の例（`missingAmount`）です。各条件から右端の判定へ矢印をたどってください。

```mermaid
graph LR
  n1["必要経費の候補（償却費・特例を除く） · 未確定"]:::unknown
  n2["その年の収入に直接必要な費用またはその年の業務上の費用か = はい · 成立"]:::entailed
  n3["所得税法45条の不算入項目に該当するか（例外を除く） = いいえ · 成立"]:::entailed
  n4["年末までに債務が成立したか = はい · 成立"]:::entailed
  n5["年末までに給付の原因となる事実が発生したか = はい · 成立"]:::entailed
  n6["年末までに金額を合理的に算定できたか = はい · 未確定"]:::unknown
  n7["必要経費（一般の業務費用・債務確定の確認） · 成立"]:::entailed
  n2 -->|"定義（すべて）"| n1
  n3 -->|"定義（すべて）"| n1
  n4 -->|"定義（すべて）"| n1
  n5 -->|"定義（すべて）"| n1
  n6 -->|"定義（すべて）"| n1
  n7 -->|"必要条件"| n1
  classDef entailed fill:#dcfce7,stroke:#15803d,color:#14532d
  classDef refuted fill:#ffe4e6,stroke:#be123c,color:#881337
  classDef unknown fill:#fef3c7,stroke:#b45309,color:#78350f
```

### この判定の出典

- [所得税法 第37条（必要経費）](../sources/shotokuzeiho-37.md)
- [所得税基本通達 37－1・37－2（債務が確定している費用）](../sources/kihon-tsutatsu-37-1-37-2.md)
- [所得税法 第45条第1項（家事関連費等の必要経費不算入等）](../sources/shotokuzeiho-45-1.md)

## 判定定義

```jsonld
{
  "@context": {"owl":"http://www.w3.org/2002/07/owl#","rdfs":"http://www.w3.org/2000/01/rdf-schema#","xsd":"http://www.w3.org/2001/XMLSchema#","skos":"http://www.w3.org/2004/02/skos/core#","dct":"http://purl.org/dc/terms/","onto":"https://github.com/takeshy/onto-ts#","ex":{"@id":"https://github.com/takeshy/jp-tax-okf#","@prefix":true}},
  "@graph": [
    {"@id":"https://github.com/takeshy/jp-tax-okf#","@type":"owl:Ontology","dct:title":"必要経費（jp-tax-okf・参考判定）"},
    {"@id":"ex:source/shotokuzeiho-37","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-37","dct:title":"所得税法 第37条（必要経費）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-37.md"},
    {"@id":"ex:source/kihon-tsutatsu-37-1-37-2","@type":"dct:BibliographicResource","dct:identifier":"kihon-tsutatsu-37-1-37-2","dct:title":"所得税基本通達 37－1・37－2（債務が確定している費用）","dct:references":"Knowledge/jp-tax-okf/sources/kihon-tsutatsu-37-1-37-2.md"},
    {"@id":"ex:source/shotokuzeiho-45-1","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-45-1","dct:title":"所得税法 第45条第1項（家事関連費等の必要経費不算入等）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-45-1.md"},
    {"@id":"ex:business_expense","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"その年の収入に直接必要な費用またはその年の業務上の費用か","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:excluded_by_45","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"所得税法45条の不算入項目に該当するか（例外を除く）","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:obligation","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"年末までに債務が成立したか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:event_occurred","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"年末までに給付の原因となる事実が発生したか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:estimable","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"年末までに金額を合理的に算定できたか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:Expense","@type":"owl:Class","skos:prefLabel":"必要経費（一般の業務費用・債務確定の確認）","onto:property":[{"@id":"ex:business_expense"},{"@id":"ex:excluded_by_45"},{"@id":"ex:obligation"},{"@id":"ex:event_occurred"},{"@id":"ex:estimable"}]},
    {
      "@id": "ex:DebtFixed",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-37"},{"@id":"ex:source/kihon-tsutatsu-37-1-37-2"}],
      "skos:prefLabel": "債務確定の3要件",
      "rdfs:subClassOf": [{"@id":"ex:Expense"}],
      "owl:equivalentClass": {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@id":"ex:Expense"},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:obligation"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:event_occurred"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:estimable"},"owl:hasValue":true}]}}
    },
    {
      "@id": "ex:ExpenseCandidate",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-37"},{"@id":"ex:source/kihon-tsutatsu-37-1-37-2"},{"@id":"ex:source/shotokuzeiho-45-1"}],
      "skos:prefLabel": "必要経費の候補（償却費・特例を除く）",
      "rdfs:subClassOf": [{"@id":"ex:Expense"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:Expense"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:business_expense"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:excluded_by_45"},"owl:hasValue":false},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:obligation"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:event_occurred"},"owl:hasValue":true},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:estimable"},"owl:hasValue":true}
          ]
        }
      }
    }
  ]
}
```

## テスト例

```json
{"individuals":{"fixed":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":false,"obligation":true,"event_occurred":true,"estimable":true}}},"expected":{"fixed":{"DebtFixed":"entailed","ExpenseCandidate":"entailed"}}}
```

```json
{"individuals":{"private":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":true,"obligation":true,"event_occurred":true,"estimable":true}}},"expected":{"private":{"DebtFixed":"entailed","ExpenseCandidate":"refuted"}}}
```

```json
{"individuals":{"notYet":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":false,"obligation":true,"event_occurred":false,"estimable":true}}},"expected":{"notYet":{"DebtFixed":"refuted","ExpenseCandidate":"refuted"}}}
```

```json
{"individuals":{"missingAmount":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":false,"obligation":true,"event_occurred":true}}},"expected":{"missingAmount":{"DebtFixed":"unknown","ExpenseCandidate":"unknown"}}}
```

```json
{"individuals":{"notEstimable":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":false,"obligation":true,"event_occurred":true,"estimable":false}}},"expected":{"notEstimable":{"DebtFixed":"refuted","ExpenseCandidate":"refuted"}}}
```

```json
{"individuals":{"noObligation":{"types":["Expense"],"values":{"business_expense":true,"excluded_by_45":false,"obligation":false,"event_occurred":true,"estimable":true}}},"expected":{"noObligation":{"DebtFixed":"refuted","ExpenseCandidate":"refuted"}}}
```

```json
{"individuals":{"unrelated":{"types":["Expense"],"values":{"business_expense":false,"excluded_by_45":false,"obligation":true,"event_occurred":true,"estimable":true}}},"expected":{"unrelated":{"DebtFixed":"entailed","ExpenseCandidate":"refuted"}}}
```
