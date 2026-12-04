

# Class: Role (Role) 


_What an account may do, within a stated scope._





URI: [sioc:Role](http://rdfs.org/sioc/ns#Role)






```mermaid
 classDiagram
    class Role
    click Role href "../Role"
      Role : permission
        
          
    
    
    Role --> "1..*" Permission : permission
    click Permission href "../Permission"

        
      Role : scope
        
          
    
    
    Role --> "1..*" Thing : scope
    click Thing href "../Thing"

        
      Role : title
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 1 <br/> [String](../types/String.md) | A name given to the resource | direct |
| [permission](../slots/permission.md) | 1..* <br/> [Permission](../classes/Permission.md) | Action type that this role may perform | direct |
| [scope](../slots/scope.md) | 1..* <br/> [Thing](../classes/Thing.md) | The resource or resources to which the subject applies | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [UserAccount](../classes/UserAccount.md) | [role](../slots/role.md) | range | [Role](../classes/Role.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | sioc:Role |
| native | ramo:Role |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Role
description: What an account may do, within a stated scope.
title: Role
from_schema: https://w3id.org/ramo/
slots:
- title
- permission
- scope
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  permission:
    name: permission
    range: Permission
    required: true
    multivalued: true
  scope:
    name: scope
    range: Thing
    required: true
    multivalued: true
class_uri: sioc:Role

```
</details>

### Induced

<details>
```yaml
name: Role
description: What an account may do, within a stated scope.
title: Role
from_schema: https://w3id.org/ramo/
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  permission:
    name: permission
    range: Permission
    required: true
    multivalued: true
  scope:
    name: scope
    range: Thing
    required: true
    multivalued: true
attributes:
  title:
    name: title
    description: A name given to the resource.
    title: title
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: dct:title
    alias: title
    owner: Role
    domain_of:
    - ProjectContext
    - Role
    - EvaluationPanel
    - Output
    range: string
    required: true
    multivalued: false
  permission:
    name: permission
    description: Action type that this role may perform.
    title: permission
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: sioca:has_permission
    alias: permission
    owner: Role
    domain_of:
    - Role
    range: Permission
    required: true
    multivalued: true
  scope:
    name: scope
    description: The resource or resources to which the subject applies.
    title: scope
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:scope
    alias: scope
    owner: Role
    domain_of:
    - Role
    - Decision
    - AccessDecision
    - FundingDecision
    - CostComponent
    range: Thing
    required: true
    multivalued: true
class_uri: sioc:Role

```
</details>