

# Slot: currency (currency) 


_The three-letter currency code used to identify a currency, as defined by ISO 4217 (e.g. EUR or GBP)._





URI: [frapo:hasCurrencyCode](http://purl.org/cerif/frapo/hasCurrencyCode)
Alias: currency

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CostComponent](../classes/CostComponent.md) | A separately identifiable charge with a stated purpose and scope |  yes  |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |
| [Invoice](../classes/Invoice.md) | An invoice for payment of goods or services |  yes  |
| [FundingDecision](../classes/FundingDecision.md) | A formal decision on whether financial support is awarded for the scope conce... |  yes  |
| [Quotation](../classes/Quotation.md) | A formal statement of promise (usually provided in response to a request for ... |  yes  |







## Properties

* Range: NONE





## See Also

* [https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl](https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl)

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
description: The three-letter currency code used to identify a currency, as defined
  by ISO 4217 (e.g. EUR or GBP).
title: currency
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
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