

# Class: Criterion (Criterion) 


_Condition for evaluation or assessment._





URI: [cv:Criterion](http://data.europa.eu/m8g/Criterion)






```mermaid
 classDiagram
    class Criterion
    click Criterion href "../Criterion"
      Criterion : criterionLabelAndDefinition
        
      Criterion : responseFormat
        
          
    
    
    Criterion --> "0..1" Concept : responseFormat
    click Concept href "../Concept"

        
      Criterion : responseGuidance
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [criterionLabelAndDefinition](../slots/criterionLabelAndDefinition.md) | 1 <br/> [String](../types/String.md) | What is assessed and how to interpret it | direct |
| [responseFormat](../slots/responseFormat.md) | 0..1 <br/> [Concept](../classes/Concept.md) | Form of response expected for the criterion, such as a Boolean answer or a nu... | direct |
| [responseGuidance](../slots/responseGuidance.md) | 0..1 <br/> [String](../types/String.md) | Meaning of true and false, or bounds and direction of the rating scale used f... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [considersCriterion](../slots/considersCriterion.md) | range | [Criterion](../classes/Criterion.md) |
| [CriterionAssessment](../classes/CriterionAssessment.md) | [criterion](../slots/criterion.md) | range | [Criterion](../classes/Criterion.md) |






## See Also

* [https://raw.githubusercontent.com/SEMICeu/CCCEV/5c89a40598f574e4e0c62b54c6c71b02c536de4f/releases/2.2.0/voc/cccev-ap.ttl](https://raw.githubusercontent.com/SEMICeu/CCCEV/5c89a40598f574e4e0c62b54c6c71b02c536de4f/releases/2.2.0/voc/cccev-ap.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | cv:Criterion |
| native | ramo:Criterion |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Criterion
description: Condition for evaluation or assessment.
title: Criterion
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SEMICeu/CCCEV/5c89a40598f574e4e0c62b54c6c71b02c536de4f/releases/2.2.0/voc/cccev-ap.ttl
slots:
- criterionLabelAndDefinition
- responseFormat
- responseGuidance
slot_usage:
  criterionLabelAndDefinition:
    name: criterionLabelAndDefinition
    range: string
    required: true
    multivalued: false
  responseFormat:
    name: responseFormat
    range: Concept
    required: false
    multivalued: false
  responseGuidance:
    name: responseGuidance
    range: string
    required: false
    multivalued: false
class_uri: cv:Criterion

```
</details>

### Induced

<details>
```yaml
name: Criterion
description: Condition for evaluation or assessment.
title: Criterion
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SEMICeu/CCCEV/5c89a40598f574e4e0c62b54c6c71b02c536de4f/releases/2.2.0/voc/cccev-ap.ttl
slot_usage:
  criterionLabelAndDefinition:
    name: criterionLabelAndDefinition
    range: string
    required: true
    multivalued: false
  responseFormat:
    name: responseFormat
    range: Concept
    required: false
    multivalued: false
  responseGuidance:
    name: responseGuidance
    range: string
    required: false
    multivalued: false
attributes:
  criterionLabelAndDefinition:
    name: criterionLabelAndDefinition
    description: What is assessed and how to interpret it.
    title: label and definition
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:criterionLabelAndDefinition
    alias: criterionLabelAndDefinition
    owner: Criterion
    domain_of:
    - Criterion
    range: string
    required: true
    multivalued: false
  responseFormat:
    name: responseFormat
    description: Form of response expected for the criterion, such as a Boolean answer
      or a numeric rating.
    title: response format
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:responseFormat
    alias: responseFormat
    owner: Criterion
    domain_of:
    - Criterion
    range: Concept
    required: false
    multivalued: false
  responseGuidance:
    name: responseGuidance
    description: Meaning of true and false, or bounds and direction of the rating
      scale used for this criterion in the stated method.
    title: response guidance
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:responseGuidance
    alias: responseGuidance
    owner: Criterion
    domain_of:
    - Criterion
    range: string
    required: false
    multivalued: false
class_uri: cv:Criterion

```
</details>