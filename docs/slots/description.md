

# Slot: description (description) 


_An account of the nature or content of the resource._





URI: [dct:description](http://purl.org/dc/terms/description)
Alias: description

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [ProjectContext](../classes/ProjectContext.md) | Information about a project that explains the purpose of a request |  yes  |
| [Output](../classes/Output.md) | A result produced or supplied in the course of an activity |  yes  |
| [Permission](../classes/Permission.md) | An action allowed by a Role, such as read, submit or update |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dct:description |
| native | ramo:description |




## LinkML Source

<details>
```yaml
name: description
description: An account of the nature or content of the resource.
title: description
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: dct:description
alias: description
domain_of:
- ProjectContext
- Permission
- Output

```
</details>