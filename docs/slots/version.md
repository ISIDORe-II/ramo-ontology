

# Slot: version (version) 


_The version indicator (name or identifier) of a resource._





URI: [dcat:version](http://www.w3.org/ns/dcat#version)
Alias: version

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Agreement](../classes/Agreement.md) | An agreement between parties concerning one or more specified objects or acti... |  yes  |
| [Revision](../classes/Revision.md) | An identifiable state of a resource, preserved so that its content can be ret... |  yes  |
| [Quotation](../classes/Quotation.md) | A formal statement of promise (usually provided in response to a request for ... |  yes  |







## Properties

* Range: NONE





## See Also

* [https://www.w3.org/ns/dcat3.ttl](https://www.w3.org/ns/dcat3.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dcat:version |
| native | ramo:version |




## LinkML Source

<details>
```yaml
name: version
description: The version indicator (name or identifier) of a resource.
title: version
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/ns/dcat3.ttl
rank: 1000
slot_uri: dcat:version
alias: version
domain_of:
- Revision
- Quotation
- Agreement

```
</details>