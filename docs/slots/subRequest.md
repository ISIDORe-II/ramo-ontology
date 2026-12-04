

# Slot: subrequest (subRequest) 


_A subsidiary request forming part of this request._





URI: [ramo:subRequest](https://w3id.org/ramo/subRequest)
Alias: subRequest

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:subRequest |
| native | ramo:subRequest |
| broad | dct:hasPart |




## LinkML Source

<details>
```yaml
name: subRequest
description: A subsidiary request forming part of this request.
title: subrequest
from_schema: https://w3id.org/ramo/
broad_mappings:
- dct:hasPart
rank: 1000
slot_uri: ramo:subRequest
alias: subRequest
domain_of:
- AccessRequest
inverse: parentRequest

```
</details>