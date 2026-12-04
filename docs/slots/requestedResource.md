

# Slot: Requested resource IRI (requestedResource) 


_IRI of the resource requested._





URI: [ramo:requestedResource](https://w3id.org/ramo/requestedResource)
Alias: requestedResource

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [RequestedItem](../classes/RequestedItem.md) | A line in an access request identifying one requested resource |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:requestedResource |
| native | ramo:requestedResource |
| broad | dct:references |




## LinkML Source

<details>
```yaml
name: requestedResource
description: IRI of the resource requested.
title: Requested resource IRI
from_schema: https://w3id.org/ramo/
broad_mappings:
- dct:references
rank: 1000
slot_uri: ramo:requestedResource
alias: requestedResource
domain_of:
- RequestedItem

```
</details>