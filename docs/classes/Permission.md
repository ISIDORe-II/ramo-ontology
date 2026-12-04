

# Class: Permission (Permission) 


_A Permission describes a type of action that can be performed on an object that is within the scope of a Role, e.g. a Site, Forum, etc._





URI: [sioca:Permission](http://rdfs.org/sioc/access#Permission)






```mermaid
 classDiagram
    class Permission
    click Permission href "../Permission"
      Permission : description
        
      Permission : label
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [label](../slots/label.md) | 1 <br/> [String](../types/String.md) | A human-readable name for the subject | direct |
| [description](../slots/description.md) | 1 <br/> [String](../types/String.md) | An account of the resource | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Role](../classes/Role.md) | [permission](../slots/permission.md) | range | [Permission](../classes/Permission.md) |






## See Also

* [https://rdfs.org/sioc/access](https://rdfs.org/sioc/access)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | sioca:Permission |
| native | ramo:Permission |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Permission
description: A Permission describes a type of action that can be performed on an object
  that is within the scope of a Role, e.g. a Site, Forum, etc.
title: Permission
from_schema: https://w3id.org/ramo/
see_also:
- https://rdfs.org/sioc/access
slots:
- label
- description
slot_usage:
  label:
    name: label
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: true
    multivalued: false
class_uri: sioca:Permission

```
</details>

### Induced

<details>
```yaml
name: Permission
description: A Permission describes a type of action that can be performed on an object
  that is within the scope of a Role, e.g. a Site, Forum, etc.
title: Permission
from_schema: https://w3id.org/ramo/
see_also:
- https://rdfs.org/sioc/access
slot_usage:
  label:
    name: label
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: true
    multivalued: false
attributes:
  label:
    name: label
    description: A human-readable name for the subject.
    title: label
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/2000/01/rdf-schema.ttl
    rank: 1000
    slot_uri: rdfs:label
    alias: label
    owner: Permission
    domain_of:
    - Permission
    range: string
    required: true
    multivalued: false
  description:
    name: description
    description: An account of the resource.
    title: description
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:description
    alias: description
    owner: Permission
    domain_of:
    - ProjectContext
    - Permission
    - FundingSource
    - File
    - Output
    range: string
    required: true
    multivalued: false
class_uri: sioca:Permission

```
</details>