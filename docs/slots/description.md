

# Slot: description (description) 


_An account of the resource._





URI: [dct:description](http://purl.org/dc/terms/description)
Alias: description

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Output](../classes/Output.md) | A result produced or supplied in the course of an activity |  yes  |
| [ProjectContext](../classes/ProjectContext.md) | Information about a project that explains the purpose of a request |  yes  |
| [FundingSource](../classes/FundingSource.md) | A program, grant, or project providing financial support for the access or us... |  yes  |
| [File](../classes/File.md) | Digital document or record stored in a specific format that contains data or ... |  yes  |
| [Permission](../classes/Permission.md) | A Permission describes a type of action that can be performed on an object th... |  yes  |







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
| self | dct:description |
| native | ramo:description |




## LinkML Source

<details>
```yaml
name: description
description: An account of the resource.
title: description
from_schema: https://w3id.org/ramo/
see_also:
- https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
rank: 1000
slot_uri: dct:description
alias: description
domain_of:
- ProjectContext
- Permission
- FundingSource
- File
- Output

```
</details>