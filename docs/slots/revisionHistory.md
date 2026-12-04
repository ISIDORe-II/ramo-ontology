

# Slot: revision history (revisionHistory) 


_A recorded revision from which an earlier state of the resource can be retrieved or reconstructed._





URI: [ramo:revisionHistory](https://w3id.org/ramo/revisionHistory)
Alias: revisionHistory

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Agreement](../classes/Agreement.md) | An agreement between parties concerning one or more specified objects or acti... |  yes  |
| [Quotation](../classes/Quotation.md) | A formal statement of promise (usually provided in response to a request for ... |  yes  |
| [AccessRequest](../classes/AccessRequest.md) | A request for access to one or more resources |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:revisionHistory |
| native | ramo:revisionHistory |




## LinkML Source

<details>
```yaml
name: revisionHistory
description: A recorded revision from which an earlier state of the resource can be
  retrieved or reconstructed.
title: revision history
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: ramo:revisionHistory
alias: revisionHistory
domain_of:
- AccessRequest
- Quotation
- Agreement

```
</details>