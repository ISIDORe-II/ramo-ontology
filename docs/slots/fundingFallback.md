

# Slot: funding fallback (fundingFallback) 


_The applicant's stated preference if funding is refused; it does not itself trigger a workflow._





URI: [ramo:fundingFallback](https://w3id.org/ramo/fundingFallback)
Alias: fundingFallback

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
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
| self | ramo:fundingFallback |
| native | ramo:fundingFallback |




## LinkML Source

<details>
```yaml
name: fundingFallback
description: The applicant's stated preference if funding is refused; it does not
  itself trigger a workflow.
title: funding fallback
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:fundingFallback
alias: fundingFallback
domain_of:
- AccessRequest
- RequestedItem

```
</details>