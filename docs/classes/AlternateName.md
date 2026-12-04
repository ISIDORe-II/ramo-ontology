

# Class: AlternateName (AlternateName) 


_List of other names for things._





URI: [evorao:AlternateName](https://w3id.org/evorao/AlternateName)






```mermaid
 classDiagram
    class AlternateName
    click AlternateName href "../AlternateName"
      AlternateName : title
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 1 <br/> [String](../types/String.md) | A name given to the resource | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ProjectContext](../classes/ProjectContext.md) | [alternateName](../slots/alternateName.md) | range | [AlternateName](../classes/AlternateName.md) |






## See Also

* [https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml](https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:AlternateName |
| native | ramo:AlternateName |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AlternateName
description: List of other names for things.
title: AlternateName
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slots:
- title
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
class_uri: evorao:AlternateName

```
</details>

### Induced

<details>
```yaml
name: AlternateName
description: List of other names for things.
title: AlternateName
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
attributes:
  title:
    name: title
    description: A name given to the resource.
    title: title
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:title
    alias: title
    owner: AlternateName
    domain_of:
    - ProjectContext
    - Role
    - EvaluationPanel
    - FundingSource
    - Output
    - Doi
    - AlternateName
    range: string
    required: true
    multivalued: false
class_uri: evorao:AlternateName

```
</details>