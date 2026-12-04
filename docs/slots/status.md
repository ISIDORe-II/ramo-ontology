

# Slot: status (status) 


_The current operational or administrative state of the resource._





URI: [ramo:status](https://w3id.org/ramo/status)
Alias: status

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Agreement](../classes/Agreement.md) | An agreement between parties concerning one or more specified objects or acti... |  yes  |
| [UserAccount](../classes/UserAccount.md) | A user account in an online community site |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |
| [AccessProvision](../classes/AccessProvision.md) | The delivery or performance of access to one or more requested resources |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:status |
| native | ramo:status |




## LinkML Source

<details>
```yaml
name: status
description: The current operational or administrative state of the resource.
title: status
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:status
alias: status
domain_of:
- AccessRequest
- RequestedItem
- UserAccount
- Agreement
- AccessProvision

```
</details>