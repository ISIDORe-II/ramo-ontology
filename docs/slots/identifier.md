

# Slot: identifier (identifier) 


_An unambiguous reference to the resource within a given context._





URI: [dct:identifier](http://purl.org/dc/terms/identifier)
Alias: identifier

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Invoice](../classes/Invoice.md) | An invoice for goods or services |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |
| [EvaluationPanel](../classes/EvaluationPanel.md) | An identified group of people that assesses a matter collectively |  yes  |
| [Quotation](../classes/Quotation.md) | A quotation for goods or services |  yes  |







## Properties

* Range: NONE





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