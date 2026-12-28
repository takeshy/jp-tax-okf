---
type: Ontology
title: "家事按分（jp-tax-okf・参考判定）"
description: "個人事業の判定例と出典。2026-12-19 収録、専門家未確認。"
stale_after: "2027-01-01"
---

# 家事按分

[takeshy / jp-tax-okf](https://github.com/takeshy/jp-tax-okf) ・ [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
2026-12-19 収録の資料を基にした見本です。専門家の確認は受けていません。申告前に出典と適用年分を確認してください。

業務に必要な部分だけが対象です。50% なら Accounting の割合欄には 50、テストの business_share_bp には 5000（0.01%単位）と入力します。

Accounting では未確認の項目は未回答にしてください。対象期間外の「非該当」は、この見本に適用するルールがないことを表します。金額や処理の有利不利は計算しません。
出典は Vault の [OKF の目次](../index.md) から開けます。LLM Hub・Local LLM Hub の「オントロジーをテスト」では 6 件の例を切り替えて確認できます。

<!-- tools/ontology から生成。変更は生成元へ。 -->

## 判定例　50%以下でも区分可能（通達45－2ただし書）

業務割合が50%の例です。業務分を区分できる場合とできない場合を比べます。青色申告の記録による判定は別です。

| 業務に必要な部分を明らかに区分できるか | 判定 | テスト例 |
|---|---|---|
| 未回答 | 未確定 | `halfUnknown` |
| はい | 該当 | `half` |
| いいえ | 非該当 | `halfInseparable` |

図は未回答の例（`halfUnknown`）です。各条件から右端の判定へ矢印をたどってください。

```mermaid
graph LR
  n1["50#37;以下でも区分可能（通達45－2ただし書） · 未確定"]:::unknown
  n2["業務に必要な割合（0.01#37;単位、50#37;なら5000）［5000］（いずれか）#62; 0 ∧ ≤ 5000"]
  n3["業務に必要な部分を明らかに区分できるか = はい · 未確定"]:::unknown
  n4["家事関連費（業務分だけを判定） · 成立"]:::entailed
  n2 -->|"定義（すべて）"| n1
  n3 -->|"定義（すべて）"| n1
  n4 -->|"必要条件"| n1
  classDef entailed fill:#dcfce7,stroke:#15803d,color:#14532d
  classDef refuted fill:#ffe4e6,stroke:#be123c,color:#881337
  classDef unknown fill:#fef3c7,stroke:#b45309,color:#78350f
```

### この判定の出典

- [所得税法 第45条第1項（家事関連費等の必要経費不算入等）](../sources/shotokuzeiho-45-1.md)
- [所得税法施行令 第96条（家事関連費）](../sources/shotokuzeiho-shikorei-96.md)
- [所得税基本通達 45－1・45－2（家事関連費）](../sources/kihon-tsutatsu-45-1-45-2.md)

## 判定定義

```jsonld
{
  "@context": {"owl":"http://www.w3.org/2002/07/owl#","rdfs":"http://www.w3.org/2000/01/rdf-schema#","xsd":"http://www.w3.org/2001/XMLSchema#","skos":"http://www.w3.org/2004/02/skos/core#","dct":"http://purl.org/dc/terms/","onto":"https://github.com/takeshy/onto-ts#","ex":{"@id":"https://github.com/takeshy/jp-tax-okf#","@prefix":true}},
  "@graph": [
    {"@id":"https://github.com/takeshy/jp-tax-okf#","@type":"owl:Ontology","dct:title":"家事按分（jp-tax-okf・参考判定）"},
    {"@id":"ex:source/shotokuzeiho-45-1","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-45-1","dct:title":"所得税法 第45条第1項（家事関連費等の必要経費不算入等）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-45-1.md"},
    {"@id":"ex:source/shotokuzeiho-shikorei-96","@type":"dct:BibliographicResource","dct:identifier":"shotokuzeiho-shikorei-96","dct:title":"所得税法施行令 第96条（家事関連費）","dct:references":"Knowledge/jp-tax-okf/sources/shotokuzeiho-shikorei-96.md"},
    {"@id":"ex:source/kihon-tsutatsu-45-1-45-2","@type":"dct:BibliographicResource","dct:identifier":"kihon-tsutatsu-45-1-45-2","dct:title":"所得税基本通達 45－1・45－2（家事関連費）","dct:references":"Knowledge/jp-tax-okf/sources/kihon-tsutatsu-45-1-45-2.md"},
    {"@id":"ex:business_share_bp","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"業務に必要な割合（0.01%単位、50%なら5000）","rdfs:range":{"@id":"xsd:integer"}},
    {"@id":"ex:separable","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"業務に必要な部分を明らかに区分できるか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:blue_return","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"青色申告の承認を受け、青色申告するか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:documented","@type":["owl:DatatypeProperty","owl:FunctionalProperty"],"rdfs:label":"取引記録等から業務に直接必要な部分が明らかか","rdfs:range":{"@id":"xsd:boolean"}},
    {"@id":"ex:SharedExpense","@type":"owl:Class","skos:prefLabel":"家事関連費（業務分だけを判定）","onto:property":[{"@id":"ex:business_share_bp"},{"@id":"ex:separable"},{"@id":"ex:blue_return"},{"@id":"ex:documented"}]},
    {
      "@id": "ex:MajorBusinessUse",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-45-1"},{"@id":"ex:source/shotokuzeiho-shikorei-96"},{"@id":"ex:source/kihon-tsutatsu-45-1-45-2"}],
      "skos:prefLabel": "業務が主で区分可能（令96条1号）",
      "rdfs:subClassOf": [{"@id":"ex:SharedExpense"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:SharedExpense"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:business_share_bp"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":5000},{"xsd:maxInclusive":10000}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:separable"},"owl:hasValue":true}
          ]
        }
      }
    },
    {
      "@id": "ex:MinorBusinessUse",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-45-1"},{"@id":"ex:source/shotokuzeiho-shikorei-96"},{"@id":"ex:source/kihon-tsutatsu-45-1-45-2"}],
      "skos:prefLabel": "50%以下でも区分可能（通達45－2ただし書）",
      "rdfs:subClassOf": [{"@id":"ex:SharedExpense"}],
      "owl:equivalentClass": {
        "@type": "owl:Class",
        "owl:intersectionOf": {
          "@list": [
            {"@id":"ex:SharedExpense"},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:business_share_bp"},"owl:someValuesFrom":{"@type":"rdfs:Datatype","owl:onDatatype":{"@id":"xsd:integer"},"owl:withRestrictions":{"@list":[{"xsd:minExclusive":0},{"xsd:maxInclusive":5000}]}}},
            {"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:separable"},"owl:hasValue":true}
          ]
        }
      }
    },
    {
      "@id": "ex:BlueRecordedUse",
      "@type": "owl:Class",
      "dct:source": [{"@id":"ex:source/shotokuzeiho-45-1"},{"@id":"ex:source/shotokuzeiho-shikorei-96"},{"@id":"ex:source/kihon-tsutatsu-45-1-45-2"}],
      "skos:prefLabel": "青色申告の記録で明らかな部分（令96条2号）",
      "rdfs:subClassOf": [{"@id":"ex:SharedExpense"}],
      "owl:equivalentClass": {"@type":"owl:Class","owl:intersectionOf":{"@list":[{"@id":"ex:SharedExpense"},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:blue_return"},"owl:hasValue":true},{"@type":"owl:Restriction","owl:onProperty":{"@id":"ex:documented"},"owl:hasValue":true}]}}
    }
  ]
}
```

## テスト例

```json
{"individuals":{"half":{"types":["SharedExpense"],"values":{"business_share_bp":5000,"separable":true}}},"expected":{"half":{"MajorBusinessUse":"refuted","MinorBusinessUse":"entailed","BlueRecordedUse":"unknown"}}}
```

```json
{"individuals":{"majority":{"types":["SharedExpense"],"values":{"business_share_bp":5001,"separable":true,"blue_return":false}}},"expected":{"majority":{"MajorBusinessUse":"entailed","MinorBusinessUse":"refuted","BlueRecordedUse":"refuted"}}}
```

```json
{"individuals":{"documented":{"types":["SharedExpense"],"values":{"business_share_bp":2500,"blue_return":true,"documented":true}}},"expected":{"documented":{"MajorBusinessUse":"refuted","MinorBusinessUse":"unknown","BlueRecordedUse":"entailed"}}}
```

```json
{"individuals":{"halfUnknown":{"types":["SharedExpense"],"values":{"business_share_bp":5000}}},"expected":{"halfUnknown":{"MajorBusinessUse":"refuted","MinorBusinessUse":"unknown","BlueRecordedUse":"unknown"}}}
```

```json
{"individuals":{"halfInseparable":{"types":["SharedExpense"],"values":{"business_share_bp":5000,"separable":false}}},"expected":{"halfInseparable":{"MajorBusinessUse":"refuted","MinorBusinessUse":"refuted","BlueRecordedUse":"unknown"}}}
```

```json
{"individuals":{"majorityUnknown":{"types":["SharedExpense"],"values":{"business_share_bp":5001,"blue_return":true,"documented":false}}},"expected":{"majorityUnknown":{"MajorBusinessUse":"unknown","MinorBusinessUse":"refuted","BlueRecordedUse":"refuted"}}}
```
