

# Slot: scope (scope) 


_The resource or resources to which the subject applies._





URI: [ramo:scope](https://w3id.org/ramo/scope)
Alias: scope

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [CostComponent](../classes/CostComponent.md) | A separately identifiable charge with a stated purpose and scope |  yes  |
| [Decision](../classes/Decision.md) | A formal determination concerning a defined subject and scope |  yes  |
| [AccessDecision](../classes/AccessDecision.md) | A formal decision on whether access is granted for the request or items conce... |  yes  |
| [FundingDecision](../classes/FundingDecision.md) | A formal decision on whether financial support is awarded for the scope conce... |  yes  |
| [Role](../classes/Role.md) | A Role is a function of a UserAccount within a scope of a particular Forum, S... |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:scope |
| native | ramo:scope |




## LinkML Source

<details>
```yaml
name: scope
description: The resource or resources to which the subject applies.
title: scope
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:scope
alias: scope
domain_of:
- Role
- Decision
- AccessDecision
- FundingDecision
- CostComponent

```
</details>