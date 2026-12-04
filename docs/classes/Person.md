

# Class: Person (Person) 


_A person._





URI: [foaf:Person](http://xmlns.com/foaf/0.1/Person)






```mermaid
 classDiagram
    class Person
    click Person href "../Person"
      Person : firstName
        
      Person : lastName
        
      Person : memberOf
        
          
    
    
    Person --> "*" Organization : memberOf
    click Organization href "../Organization"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [firstName](../slots/firstName.md) | 0..1 <br/> [String](../types/String.md) | The first name of a person | direct |
| [lastName](../slots/lastName.md) | 0..1 <br/> [String](../types/String.md) | The last name of a person | direct |
| [memberOf](../slots/memberOf.md) | * <br/> [Organization](../classes/Organization.md) | Indicates that a person is a member of the Organization with no indication of... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [ProjectContext](../classes/ProjectContext.md) | [projectLead](../slots/projectLead.md) | range | [Person](../classes/Person.md) |
| [UserAccount](../classes/UserAccount.md) | [accountHolder](../slots/accountHolder.md) | range | [Person](../classes/Person.md) |
| [Agreement](../classes/Agreement.md) | [contactPerson](../slots/contactPerson.md) | range | [Person](../classes/Person.md) |






## See Also

* [https://xmlns.com/foaf/spec/index.rdf](https://xmlns.com/foaf/spec/index.rdf)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | foaf:Person |
| native | ramo:Person |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Person
description: A person.
title: Person
from_schema: https://w3id.org/ramo/
see_also:
- https://xmlns.com/foaf/spec/index.rdf
slots:
- firstName
- lastName
- memberOf
slot_usage:
  firstName:
    name: firstName
    range: string
    required: false
    multivalued: false
  lastName:
    name: lastName
    range: string
    required: false
    multivalued: false
  memberOf:
    name: memberOf
    range: Organization
    required: false
    multivalued: true
class_uri: foaf:Person

```
</details>

### Induced

<details>
```yaml
name: Person
description: A person.
title: Person
from_schema: https://w3id.org/ramo/
see_also:
- https://xmlns.com/foaf/spec/index.rdf
slot_usage:
  firstName:
    name: firstName
    range: string
    required: false
    multivalued: false
  lastName:
    name: lastName
    range: string
    required: false
    multivalued: false
  memberOf:
    name: memberOf
    range: Organization
    required: false
    multivalued: true
attributes:
  firstName:
    name: firstName
    description: The first name of a person.
    title: first name
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://xmlns.com/foaf/spec/index.rdf
    rank: 1000
    slot_uri: foaf:firstName
    alias: firstName
    owner: Person
    domain_of:
    - Person
    range: string
    required: false
    multivalued: false
  lastName:
    name: lastName
    description: The last name of a person.
    title: last name
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://xmlns.com/foaf/spec/index.rdf
    rank: 1000
    slot_uri: foaf:lastName
    alias: lastName
    owner: Person
    domain_of:
    - Person
    range: string
    required: false
    multivalued: false
  memberOf:
    name: memberOf
    description: Indicates that a person is a member of the Organization with no indication
      of the nature of that membership or the role played. Note that the choice of
      property name is not meant to limit the property to only formal membership arrangements,
      it is also indended to cover related concepts such as affilliation or other
      involvement in the organization. Extensions can specialize this relationship
      to indicate particular roles within the organization or more nuanced relationships
      to the organization. Has an optional inverse, `org:hasmember`.
    title: member of / affiliated with
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/ns/org.ttl
    rank: 1000
    slot_uri: org:memberOf
    alias: memberOf
    owner: Person
    domain_of:
    - Person
    range: Organization
    required: false
    multivalued: true
class_uri: foaf:Person

```
</details>