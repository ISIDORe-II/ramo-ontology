

# Class: Interval (Interval) 


_A temporal entity with an extent or duration_





URI: [time:Interval](http://www.w3.org/2006/time#Interval)






```mermaid
 classDiagram
    class Interval
    click Interval href "../Interval"
      Interval : hasBeginning
        
          
    
    
    Interval --> "0..1" Instant : hasBeginning
    click Instant href "../Instant"

        
      Interval : hasEnd
        
          
    
    
    Interval --> "0..1" Instant : hasEnd
    click Instant href "../Instant"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [hasBeginning](../slots/hasBeginning.md) | 0..1 <br/> [Instant](../classes/Instant.md) | Beginning of a temporal entity | direct |
| [hasEnd](../slots/hasEnd.md) | 0..1 <br/> [Instant](../classes/Instant.md) | End of a temporal entity | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [preferredPeriod](../slots/preferredPeriod.md) | range | [Interval](../classes/Interval.md) |
| [ProjectContext](../classes/ProjectContext.md) | [projectPeriod](../slots/projectPeriod.md) | range | [Interval](../classes/Interval.md) |
| [Quotation](../classes/Quotation.md) | [validityPeriod](../slots/validityPeriod.md) | range | [Interval](../classes/Interval.md) |
| [Agreement](../classes/Agreement.md) | [agreementPeriod](../slots/agreementPeriod.md) | range | [Interval](../classes/Interval.md) |
| [AccessProvision](../classes/AccessProvision.md) | [actualPeriod](../slots/actualPeriod.md) | range | [Interval](../classes/Interval.md) |






## See Also

* [https://www.w3.org/2006/time.ttl](https://www.w3.org/2006/time.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | time:Interval |
| native | ramo:Interval |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Interval
description: A temporal entity with an extent or duration
title: Interval
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2006/time.ttl
slots:
- hasBeginning
- hasEnd
slot_usage:
  hasBeginning:
    name: hasBeginning
    range: Instant
    required: false
    multivalued: false
  hasEnd:
    name: hasEnd
    range: Instant
    required: false
    multivalued: false
class_uri: time:Interval

```
</details>

### Induced

<details>
```yaml
name: Interval
description: A temporal entity with an extent or duration
title: Interval
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2006/time.ttl
slot_usage:
  hasBeginning:
    name: hasBeginning
    range: Instant
    required: false
    multivalued: false
  hasEnd:
    name: hasEnd
    range: Instant
    required: false
    multivalued: false
attributes:
  hasBeginning:
    name: hasBeginning
    description: Beginning of a temporal entity.
    title: has beginning
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/2006/time.ttl
    rank: 1000
    slot_uri: time:hasBeginning
    alias: hasBeginning
    owner: Interval
    domain_of:
    - Interval
    range: Instant
    required: false
    multivalued: false
  hasEnd:
    name: hasEnd
    description: End of a temporal entity.
    title: has end
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/2006/time.ttl
    rank: 1000
    slot_uri: time:hasEnd
    alias: hasEnd
    owner: Interval
    domain_of:
    - Interval
    range: Instant
    required: false
    multivalued: false
class_uri: time:Interval

```
</details>