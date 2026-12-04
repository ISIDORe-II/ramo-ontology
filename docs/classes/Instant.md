

# Class: Time instant (Instant) 


_A temporal entity with zero extent or duration._





URI: [time:Instant](http://www.w3.org/2006/time#Instant)






```mermaid
 classDiagram
    class Instant
    click Instant href "../Instant"
      Instant : inXSDDate
        
      Instant : inXSDDateTimeStamp
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [inXSDDate](../slots/inXSDDate.md) | 0..1 <br/> [Date](../types/Date.md) | Position of an instant expressed as a date | direct |
| [inXSDDateTimeStamp](../slots/inXSDDateTimeStamp.md) | 0..1 <br/> [TimestampWithOffset](../types/TimestampWithOffset.md) | Position of an instant expressed as a timestamp with a timezone | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Interval](../classes/Interval.md) | [hasBeginning](../slots/hasBeginning.md) | range | [Instant](../classes/Instant.md) |
| [Interval](../classes/Interval.md) | [hasEnd](../slots/hasEnd.md) | range | [Instant](../classes/Instant.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | time:Instant |
| native | ramo:Instant |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Instant
description: A temporal entity with zero extent or duration.
title: Time instant
from_schema: https://w3id.org/ramo/
slots:
- inXSDDate
- inXSDDateTimeStamp
slot_usage:
  inXSDDate:
    name: inXSDDate
    range: date
    required: false
    multivalued: false
  inXSDDateTimeStamp:
    name: inXSDDateTimeStamp
    range: timestampWithOffset
    required: false
    multivalued: false
class_uri: time:Instant

```
</details>

### Induced

<details>
```yaml
name: Instant
description: A temporal entity with zero extent or duration.
title: Time instant
from_schema: https://w3id.org/ramo/
slot_usage:
  inXSDDate:
    name: inXSDDate
    range: date
    required: false
    multivalued: false
  inXSDDateTimeStamp:
    name: inXSDDateTimeStamp
    range: timestampWithOffset
    required: false
    multivalued: false
attributes:
  inXSDDate:
    name: inXSDDate
    description: Position of an instant expressed as a date.
    title: in XSD date
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: time:inXSDDate
    alias: inXSDDate
    owner: Instant
    domain_of:
    - Instant
    range: date
    required: false
    multivalued: false
  inXSDDateTimeStamp:
    name: inXSDDateTimeStamp
    description: Position of an instant expressed as a timestamp with a timezone.
    title: in XSD date-time-stamp
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: time:inXSDDateTimeStamp
    alias: inXSDDateTimeStamp
    owner: Instant
    domain_of:
    - Instant
    range: timestampWithOffset
    required: false
    multivalued: false
class_uri: time:Instant

```
</details>