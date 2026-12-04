

# Slot: title (title) 


_A name given to the resource._





URI: [dct:title](http://purl.org/dc/terms/title)
Alias: title

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Output](../classes/Output.md) | A result produced or supplied in the course of an activity |  yes  |
| [ProjectContext](../classes/ProjectContext.md) | Information about a project that explains the purpose of a request |  yes  |
| [FundingSource](../classes/FundingSource.md) | A program, grant, or project providing financial support for the access or us... |  yes  |
| [EvaluationPanel](../classes/EvaluationPanel.md) | An identified group of people that assesses a matter collectively |  yes  |
| [Role](../classes/Role.md) | A Role is a function of a UserAccount within a scope of a particular Forum, S... |  yes  |
| [AlternateName](../classes/AlternateName.md) | List of other names for things |  yes  |
| [Doi](../classes/Doi.md) | A unique string identifier assigned to a digital object, providing a permanen... |  yes  |







## Properties

* Range: NONE





## See Also

* [https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl)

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
see_also:
- https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
rank: 1000
slot_uri: dct:title
alias: title
domain_of:
- ProjectContext
- Role
- EvaluationPanel
- FundingSource
- Output
- Doi
- AlternateName

```
</details>