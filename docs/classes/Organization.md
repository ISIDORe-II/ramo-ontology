

# Class: Organization (Organization) 


_An organisation linked to the person or access case._





URI: [foaf:Organization](http://xmlns.com/foaf/0.1/Organization)






```mermaid
 classDiagram
    class Organization
    click Organization href "../Organization"
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ProjectContext](../classes/ProjectContext.md) | [participatingOrganisation](../slots/participatingOrganisation.md) | range | [Organization](../classes/Organization.md) |
| [Person](../classes/Person.md) | [memberOf](../slots/memberOf.md) | range | [Organization](../classes/Organization.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | foaf:Organization |
| native | ramo:Organization |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Organization
description: An organisation linked to the person or access case.
title: Organization
from_schema: https://w3id.org/ramo/
class_uri: foaf:Organization

```
</details>

### Induced

<details>
```yaml
name: Organization
description: An organisation linked to the person or access case.
title: Organization
from_schema: https://w3id.org/ramo/
class_uri: foaf:Organization

```
</details>