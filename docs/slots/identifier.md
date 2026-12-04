

# Slot: identifier (identifier) 


_An unambiguous reference to the resource within a given context._





URI: [dct:identifier](http://purl.org/dc/terms/identifier)
Alias: identifier

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Quotation](../classes/Quotation.md) | A formal statement of promise (usually provided in response to a request for ... |  yes  |
| [EvaluationPanel](../classes/EvaluationPanel.md) | An identified group of people that assesses a matter collectively |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |
| [Invoice](../classes/Invoice.md) | An invoice for payment of goods or services |  yes  |







## Properties

* Range: NONE





## See Also

* [https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dct:identifier |
| native | ramo:identifier |




## LinkML Source

<details>
```yaml
name: identifier
description: An unambiguous reference to the resource within a given context.
title: identifier
from_schema: https://w3id.org/ramo/
see_also:
- https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
rank: 1000
slot_uri: dct:identifier
alias: identifier
domain_of:
- AccessRequest
- EvaluationPanel
- Quotation
- Invoice

```
</details>