

# Slot: cost component (costComponent) 


_A separately identified charge associated with the resource or activity._





URI: [ramo:costComponent](https://w3id.org/ramo/costComponent)
Alias: costComponent

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |
| [AccessProvision](../classes/AccessProvision.md) | The delivery or performance of access to one or more requested resources |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:costComponent |
| native | ramo:costComponent |




## LinkML Source

<details>
```yaml
name: costComponent
description: A separately identified charge associated with the resource or activity.
title: cost component
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:costComponent
alias: costComponent
domain_of:
- AccessRequest
- RequestedItem
- AccessProvision

```
</details>