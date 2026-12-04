

# Class: Permission (Permission) 


_An action allowed by a Role, such as read, submit or update._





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
| [label](../slots/label.md) | 1 <br/> [String](../types/String.md) | Human-readable label for the resource | direct |
| [description](../slots/description.md) | 1 <br/> [String](../types/String.md) | An account of the nature or content of the resource | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Role](../classes/Role.md) | [permission](../slots/permission.md) | range | [Permission](../classes/Permission.md) |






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
description: An action allowed by a Role, such as read, submit or update.
title: Permission
from_schema: https://w3id.org/ramo/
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
description: An action allowed by a Role, such as read, submit or update.
title: Permission
from_schema: https://w3id.org/ramo/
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
    description: Human-readable label for the resource.
    title: label
    from_schema: https://w3id.org/ramo/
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
    description: An account of the nature or content of the resource.
    title: description
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: dct:description
    alias: description
    owner: Permission
    domain_of:
    - ProjectContext
    - Permission
    - Output
    range: string
    required: true
    multivalued: false
class_uri: sioca:Permission

```
</details>