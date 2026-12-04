

# Slot: currency (currency) 


_Currency used for monetary amounts on this record, expressed as a three-letter ISO 4217 code._





URI: [frapo:hasCurrencyCode](http://purl.org/cerif/frapo/hasCurrencyCode)
Alias: currency

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CostComponent](../classes/CostComponent.md) | A separately identifiable charge with a stated purpose and scope |  yes  |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |
| [Invoice](../classes/Invoice.md) | An invoice for goods or services |  yes  |
| [FundingDecision](../classes/FundingDecision.md) | A formal decision on whether financial support is awarded for the scope conce... |  yes  |
| [Quotation](../classes/Quotation.md) | A quotation for goods or services |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | frapo:hasCurrencyCode |
| native | ramo:currency |




## LinkML Source

<details>
```yaml
name: currency
description: Currency used for monetary amounts on this record, expressed as a three-letter
  ISO 4217 code.
title: currency
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: frapo:hasCurrencyCode
alias: currency
domain_of:
- RequestedItem
- FundingDecision
- Quotation
- CostComponent
- Invoice

```
</details>