

# Class: FundingSource (FundingSource) 


_A program, grant, or project providing financial support for the access or use of a product or service, either fully or partially._





URI: [evorao:FundingSource](https://w3id.org/evorao/FundingSource)






```mermaid
 classDiagram
    class FundingSource
    click FundingSource href "../FundingSource"
      FundingSource : description
        
      FundingSource : eligibilityCriteria
        
      FundingSource : funder
        
          
    
    
    FundingSource --> "0..1" Organization : funder
    click Organization href "../Organization"

        
      FundingSource : grantNumber
        
      FundingSource : title
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 1 <br/> [String](../types/String.md) | A name given to the resource | direct |
| [description](../slots/description.md) | 0..1 _recommended_ <br/> [String](../types/String.md) | An account of the resource | direct |
| [grantNumber](../slots/grantNumber.md) | 0..1 <br/> [String](../types/String.md) | A formal reference or agreement number assigned by the funding body | direct |
| [funder](../slots/funder.md) | 0..1 <br/> [Organization](../classes/Organization.md) | The organization providing the financial support | direct |
| [eligibilityCriteria](../slots/eligibilityCriteria.md) | 0..1 <br/> [String](../types/String.md) | Conditions under which individuals or organisations may benefit from the fina... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [preferredFundingSource](../slots/preferredFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [AccessRequest](../classes/AccessRequest.md) | [assignedFundingSource](../slots/assignedFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [RequestedItem](../classes/RequestedItem.md) | [preferredFundingSource](../slots/preferredFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [RequestedItem](../classes/RequestedItem.md) | [assignedFundingSource](../slots/assignedFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [ProjectContext](../classes/ProjectContext.md) | [projectFunding](../slots/projectFunding.md) | range | [FundingSource](../classes/FundingSource.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [fundingSourceUnderReview](../slots/fundingSourceUnderReview.md) | range | [FundingSource](../classes/FundingSource.md) |
| [FundingDecision](../classes/FundingDecision.md) | [fundingSource](../slots/fundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |






## See Also

* [https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml](https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:FundingSource |
| native | ramo:FundingSource |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FundingSource
description: A program, grant, or project providing financial support for the access
  or use of a product or service, either fully or partially.
title: FundingSource
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slots:
- title
- description
- grantNumber
- funder
- eligibilityCriteria
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: false
    recommended: true
    multivalued: false
  grantNumber:
    name: grantNumber
    range: string
    required: false
    multivalued: false
  funder:
    name: funder
    range: Organization
    required: false
    multivalued: false
  eligibilityCriteria:
    name: eligibilityCriteria
    range: string
    required: false
    multivalued: false
class_uri: evorao:FundingSource

```
</details>

### Induced

<details>
```yaml
name: FundingSource
description: A program, grant, or project providing financial support for the access
  or use of a product or service, either fully or partially.
title: FundingSource
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: false
    recommended: true
    multivalued: false
  grantNumber:
    name: grantNumber
    range: string
    required: false
    multivalued: false
  funder:
    name: funder
    range: Organization
    required: false
    multivalued: false
  eligibilityCriteria:
    name: eligibilityCriteria
    range: string
    required: false
    multivalued: false
attributes:
  title:
    name: title
    description: A name given to the resource.
    title: title
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:title
    alias: title
    owner: FundingSource
    domain_of:
    - ProjectContext
    - Role
    - EvaluationPanel
    - FundingSource
    - Output
    - Doi
    - AlternateName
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
    owner: FundingSource
    domain_of:
    - ProjectContext
    - Permission
    - FundingSource
    - File
    - Output
    range: string
    required: false
    recommended: true
    multivalued: false
  grantNumber:
    name: grantNumber
    description: A formal reference or agreement number assigned by the funding body.
    title: grant number
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:grantNumber
    alias: grantNumber
    owner: FundingSource
    domain_of:
    - FundingSource
    range: string
    required: false
    multivalued: false
  funder:
    name: funder
    description: The organization providing the financial support.
    title: funder
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:funder
    alias: funder
    owner: FundingSource
    domain_of:
    - FundingSource
    range: Organization
    required: false
    multivalued: false
  eligibilityCriteria:
    name: eligibilityCriteria
    description: Conditions under which individuals or organisations may benefit from
      the financial mechanism, including access rules, eligibility requirements, or
      geographical/institutional restrictions. May be expressed as text or as a link
      to a formal eligibility statement.
    title: eligibility criteria
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:eligibilityCriteria
    alias: eligibilityCriteria
    owner: FundingSource
    domain_of:
    - FundingSource
    range: string
    required: false
    multivalued: false
class_uri: evorao:FundingSource

```
</details>