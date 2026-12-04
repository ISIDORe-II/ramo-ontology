

# Slot: title (title) 


_A name given to the resource._





URI: [dct:title](http://purl.org/dc/terms/title)
Alias: title

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Role](../classes/Role.md) | What an account may do, within a stated scope |  yes  |
| [ProjectContext](../classes/ProjectContext.md) | Information about a project that explains the purpose of a request |  yes  |
| [Output](../classes/Output.md) | A result produced or supplied in the course of an activity |  yes  |
| [EvaluationPanel](../classes/EvaluationPanel.md) | An identified group of people that assesses a matter collectively |  yes  |







## Properties

* Range: NONE





## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | dct:title |
| native | ramo:title |




## LinkML Source

<details>
```yaml
name: title
description: A name given to the resource.
title: title
from_schema: https://w3id.org/ramo/
rank: 1000
slot_uri: dct:title
alias: title
domain_of:
- ProjectContext
- Role
- EvaluationPanel
- Output

```
</details>