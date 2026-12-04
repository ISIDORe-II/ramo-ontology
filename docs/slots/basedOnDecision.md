

# Slot: based on decision (basedOnDecision) 


_Earlier decision taken into account. No rule for combining outcomes is implied._





URI: [ramo:basedOnDecision](https://w3id.org/ramo/basedOnDecision)
Alias: basedOnDecision

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AccessDecision](../classes/AccessDecision.md) | A formal decision on whether access is granted for the request or items conce... |  yes  |
| [Decision](../classes/Decision.md) | A formal determination concerning a defined subject and scope |  yes  |
| [FundingDecision](../classes/FundingDecision.md) | A formal decision on whether financial support is awarded for the scope conce... |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:basedOnDecision |
| native | ramo:basedOnDecision |




## LinkML Source

<details>
```yaml
name: basedOnDecision
description: Earlier decision taken into account. No rule for combining outcomes is
  implied.
title: based on decision
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:basedOnDecision
alias: basedOnDecision
domain_of:
- Decision
- AccessDecision
- FundingDecision

```
</details>