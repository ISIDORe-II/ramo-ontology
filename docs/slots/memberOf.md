

# Slot: member of / affiliated with (memberOf) 


_Indicates that a person is a member of the Organization with no indication of the nature of that membership or the role played. Note that the choice of property name is not meant to limit the property to only formal membership arrangements, it is also indended to cover related concepts such as affilliation or other involvement in the organization. Extensions can specialize this relationship to indicate particular roles within the organization or more nuanced relationships to the organization. Has an optional inverse, `org:hasmember`._





URI: [org:memberOf](http://www.w3.org/ns/org#memberOf)
Alias: memberOf

<!-- no inheritance hierarchy -->





## Applicable Classes

| Name | Description | Modifies Slot |
| --- | --- | --- |
| [Person](../classes/Person.md) | A person |  yes  |







## Properties

* Range: NONE





## See Also

* [https://www.w3.org/ns/org.ttl](https://www.w3.org/ns/org.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | org:memberOf |
| native | ramo:memberOf |




## LinkML Source

<details>
```yaml
name: memberOf
description: Indicates that a person is a member of the Organization with no indication
  of the nature of that membership or the role played. Note that the choice of property
  name is not meant to limit the property to only formal membership arrangements,
  it is also indended to cover related concepts such as affilliation or other involvement
  in the organization. Extensions can specialize this relationship to indicate particular
  roles within the organization or more nuanced relationships to the organization.
  Has an optional inverse, `org:hasmember`.
title: member of / affiliated with
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/ns/org.ttl
rank: 1000
slot_uri: org:memberOf
alias: memberOf
domain_of:
- Person

```
</details>