

# Slot: parent request (parentRequest) 


_The request of which this request forms a part._





URI: [ramo:parentRequest](https://w3id.org/ramo/parentRequest)
Alias: parentRequest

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
| self | ramo:parentRequest |
| native | ramo:parentRequest |
| broad | dct:isPartOf |




## LinkML Source

<details>
```yaml
name: parentRequest
description: The request of which this request forms a part.
title: parent request
from_schema: https://w3id.org/ramo/
broad_mappings:
- dct:isPartOf
rank: 1000
slot_uri: ramo:parentRequest
alias: parentRequest
domain_of:
- AccessRequest
inverse: subRequest

```
</details>