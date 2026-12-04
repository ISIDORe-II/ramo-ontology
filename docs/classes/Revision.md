

# Class: Revision (Revision) 


_An identifiable state of a resource, preserved so that its content can be retrieved or reconstructed._





URI: [ramo:Revision](https://w3id.org/ramo/Revision)






```mermaid
 classDiagram
    class Revision
    click Revision href "../Revision"
      Thing <|-- Revision
        click Thing href "../Thing"
      
      Revision : changeSummary
        
      Revision : modified
        
      Revision : modifiedBy
        
          
    
    
    Revision --> "0..1" UserAccount : modifiedBy
    click UserAccount href "../UserAccount"

        
      Revision : preservedState
        
          
    
    
    Revision --> "1" Thing : preservedState
    click Thing href "../Thing"

        
      Revision : previousVersion
        
          
    
    
    Revision --> "0..1" Revision : previousVersion
    click Revision href "../Revision"

        
      Revision : version
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **Revision**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [version](../slots/version.md) | 1 <br/> [String](../types/String.md) | The version indicator (name or identifier) of a resource | direct |
| [previousVersion](../slots/previousVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The previous version of a resource in a lineage [PAV] | direct |
| [modified](../slots/modified.md) | 1 <br/> [Datetime](../types/Datetime.md) | Date on which the resource was changed | direct |
| [modifiedBy](../slots/modifiedBy.md) | 0..1 <br/> [UserAccount](../classes/UserAccount.md) | Account responsible for the recorded modification | direct |
| [changeSummary](../slots/changeSummary.md) | 0..1 <br/> [String](../types/String.md) | A brief description of what changed and, if known, why | direct |
| [preservedState](../slots/preservedState.md) | 1 <br/> [Thing](../classes/Thing.md) | Content captured at a particular revision, or the information needed to recon... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [revisionHistory](../slots/revisionHistory.md) | range | [Revision](../classes/Revision.md) |
| [Revision](../classes/Revision.md) | [previousVersion](../slots/previousVersion.md) | range | [Revision](../classes/Revision.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [consideredVersion](../slots/consideredVersion.md) | range | [Revision](../classes/Revision.md) |
| [Decision](../classes/Decision.md) | [consideredVersion](../slots/consideredVersion.md) | range | [Revision](../classes/Revision.md) |
| [AccessDecision](../classes/AccessDecision.md) | [consideredVersion](../slots/consideredVersion.md) | range | [Revision](../classes/Revision.md) |
| [FundingDecision](../classes/FundingDecision.md) | [consideredVersion](../slots/consideredVersion.md) | range | [Revision](../classes/Revision.md) |
| [Quotation](../classes/Quotation.md) | [consideredVersion](../slots/consideredVersion.md) | range | [Revision](../classes/Revision.md) |
| [Quotation](../classes/Quotation.md) | [revisionHistory](../slots/revisionHistory.md) | range | [Revision](../classes/Revision.md) |
| [Agreement](../classes/Agreement.md) | [revisionHistory](../slots/revisionHistory.md) | range | [Revision](../classes/Revision.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:Revision |
| native | ramo:Revision |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Revision
description: An identifiable state of a resource, preserved so that its content can
  be retrieved or reconstructed.
title: Revision
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- version
- previousVersion
- modified
- modifiedBy
- changeSummary
- preservedState
slot_usage:
  version:
    name: version
    range: string
    required: true
    multivalued: false
  previousVersion:
    name: previousVersion
    range: Revision
    required: false
    multivalued: false
  modified:
    name: modified
    range: datetime
    required: true
    multivalued: false
  modifiedBy:
    name: modifiedBy
    range: UserAccount
    required: false
    multivalued: false
  changeSummary:
    name: changeSummary
    range: string
    required: false
    multivalued: false
  preservedState:
    name: preservedState
    range: Thing
    required: true
    multivalued: false
class_uri: ramo:Revision

```
</details>

### Induced

<details>
```yaml
name: Revision
description: An identifiable state of a resource, preserved so that its content can
  be retrieved or reconstructed.
title: Revision
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  version:
    name: version
    range: string
    required: true
    multivalued: false
  previousVersion:
    name: previousVersion
    range: Revision
    required: false
    multivalued: false
  modified:
    name: modified
    range: datetime
    required: true
    multivalued: false
  modifiedBy:
    name: modifiedBy
    range: UserAccount
    required: false
    multivalued: false
  changeSummary:
    name: changeSummary
    range: string
    required: false
    multivalued: false
  preservedState:
    name: preservedState
    range: Thing
    required: true
    multivalued: false
attributes:
  version:
    name: version
    description: The version indicator (name or identifier) of a resource.
    title: version
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/ns/dcat3.ttl
    rank: 1000
    slot_uri: dcat:version
    alias: version
    owner: Revision
    domain_of:
    - Revision
    - Quotation
    - Agreement
    range: string
    required: true
    multivalued: false
  previousVersion:
    name: previousVersion
    description: The previous version of a resource in a lineage [PAV].
    title: previous version
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/ns/dcat3.ttl
    rank: 1000
    slot_uri: dcat:previousVersion
    alias: previousVersion
    owner: Revision
    domain_of:
    - Revision
    range: Revision
    required: false
    multivalued: false
  modified:
    name: modified
    description: Date on which the resource was changed.
    title: modified
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:modified
    alias: modified
    owner: Revision
    domain_of:
    - AccessRequest
    - Revision
    range: datetime
    required: true
    multivalued: false
  modifiedBy:
    name: modifiedBy
    description: Account responsible for the recorded modification.
    title: modified by
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:modifiedBy
    alias: modifiedBy
    owner: Revision
    domain_of:
    - AccessRequest
    - Revision
    range: UserAccount
    required: false
    multivalued: false
  changeSummary:
    name: changeSummary
    description: A brief description of what changed and, if known, why.
    title: change summary
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:changeSummary
    alias: changeSummary
    owner: Revision
    domain_of:
    - Revision
    range: string
    required: false
    multivalued: false
  preservedState:
    name: preservedState
    description: Content captured at a particular revision, or the information needed
      to reconstruct that content.
    title: preserved state
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:preservedState
    alias: preservedState
    owner: Revision
    domain_of:
    - Revision
    range: Thing
    required: true
    multivalued: false
class_uri: ramo:Revision

```
</details>