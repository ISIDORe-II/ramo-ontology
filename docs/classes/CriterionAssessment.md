

# Class: Criterion assessment (CriterionAssessment) 


_The result of assessing a subject against one stated criterion._





URI: [ramo:CriterionAssessment](https://w3id.org/ramo/CriterionAssessment)






```mermaid
 classDiagram
    class CriterionAssessment
    click CriterionAssessment href "../CriterionAssessment"
      Thing <|-- CriterionAssessment
        click Thing href "../Thing"
      
      CriterionAssessment : booleanResult
        
      CriterionAssessment : criterion
        
          
    
    
    CriterionAssessment --> "1" Criterion : criterion
    click Criterion href "../Criterion"

        
      CriterionAssessment : numericResult
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **CriterionAssessment**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [criterion](../slots/criterion.md) | 1 <br/> [Criterion](../classes/Criterion.md) | See the official CAV definition at the source linked below | direct |
| [booleanResult](../slots/booleanResult.md) | 0..1 <br/> [Boolean](../types/Boolean.md) | True or false as defined by the criterion | direct |
| [numericResult](../slots/numericResult.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Number on the scale defined for the criterion | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [criterionAssessment](../slots/criterionAssessment.md) | range | [CriterionAssessment](../classes/CriterionAssessment.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:CriterionAssessment |
| native | ramo:CriterionAssessment |
| close | cav:Score |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: CriterionAssessment
description: The result of assessing a subject against one stated criterion.
title: Criterion assessment
from_schema: https://w3id.org/ramo/
close_mappings:
- cav:Score
is_a: Thing
slots:
- criterion
- booleanResult
- numericResult
slot_usage:
  criterion:
    name: criterion
    range: Criterion
    required: true
    multivalued: false
  booleanResult:
    name: booleanResult
    range: boolean
    required: false
    multivalued: false
  numericResult:
    name: numericResult
    range: decimal
    required: false
    multivalued: false
class_uri: ramo:CriterionAssessment

```
</details>

### Induced

<details>
```yaml
name: CriterionAssessment
description: The result of assessing a subject against one stated criterion.
title: Criterion assessment
from_schema: https://w3id.org/ramo/
close_mappings:
- cav:Score
is_a: Thing
slot_usage:
  criterion:
    name: criterion
    range: Criterion
    required: true
    multivalued: false
  booleanResult:
    name: booleanResult
    range: boolean
    required: false
    multivalued: false
  numericResult:
    name: numericResult
    range: decimal
    required: false
    multivalued: false
attributes:
  criterion:
    name: criterion
    description: See the official CAV definition at the source linked below.
    title: criterion
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/isa-camss/CAV/blob/2e7b05d3f64342800fe79938202dff5d92dd4f67/cav_tbox.ttl#L59-L65
    rank: 1000
    slot_uri: cav:assignedTo
    alias: criterion
    owner: CriterionAssessment
    domain_of:
    - CriterionAssessment
    range: Criterion
    required: true
    multivalued: false
  booleanResult:
    name: booleanResult
    description: True or false as defined by the criterion.
    title: Boolean result
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:booleanResult
    alias: booleanResult
    owner: CriterionAssessment
    domain_of:
    - CriterionAssessment
    range: boolean
    required: false
    multivalued: false
  numericResult:
    name: numericResult
    description: Number on the scale defined for the criterion.
    title: numeric result
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:numericResult
    alias: numericResult
    owner: CriterionAssessment
    domain_of:
    - CriterionAssessment
    range: decimal
    required: false
    multivalued: false
class_uri: ramo:CriterionAssessment

```
</details>