

# Slot: proof of delivery (proofOfDelivery) 


_A file documenting delivery of the resource or performance of the activity._





URI: [ramo:proofOfDelivery](https://w3id.org/ramo/proofOfDelivery)
Alias: proofOfDelivery

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AccessProvision](../classes/AccessProvision.md) | The delivery or performance of access to one or more requested resources |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:proofOfDelivery |
| native | ramo:proofOfDelivery |




## LinkML Source

<details>
```yaml
name: proofOfDelivery
description: A file documenting delivery of the resource or performance of the activity.
title: proof of delivery
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:proofOfDelivery
alias: proofOfDelivery
domain_of:
- AccessRequest
- RequestedItem
- AccessProvision

```
</details>