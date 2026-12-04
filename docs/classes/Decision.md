

# Class: Decision (Decision) 


_A formal determination concerning a defined subject and scope._




* __NOTE__: this is an abstract class and should not be instantiated directly


URI: [ramo:Decision](https://w3id.org/ramo/Decision)






```mermaid
 classDiagram
    class Decision
    click Decision href "../Decision"
      Thing <|-- Decision
        click Thing href "../Thing"
      

      Decision <|-- AccessDecision
        click AccessDecision href "../AccessDecision"
      Decision <|-- FundingDecision
        click FundingDecision href "../FundingDecision"
      
      
      Decision : basedOnDecision
        
          
    
    
    Decision --> "*" Decision : basedOnDecision
    click Decision href "../Decision"

        
      Decision : consideredVersion
        
          
    
    
    Decision --> "0..1" Revision : consideredVersion
    click Revision href "../Revision"

        
      Decision : informedByEvaluation
        
          
    
    
    Decision --> "*" AccessEvaluation : informedByEvaluation
    click AccessEvaluation href "../AccessEvaluation"

        
      Decision : outcome
        
          
    
    
    Decision --> "1" Concept : outcome
    click Concept href "../Concept"

        
      Decision : rationale
        
      Decision : scope
        
          
    
    
    Decision --> "1..*" Thing : scope
    click Thing href "../Thing"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **Decision**
        * [AccessDecision](../classes/AccessDecision.md)
        * [FundingDecision](../classes/FundingDecision.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [scope](../slots/scope.md) | 1..* <br/> [Thing](../classes/Thing.md) | The resource or resources to which the subject applies | direct |
| [outcome](../slots/outcome.md) | 1 <br/> [Concept](../classes/Concept.md) | The formal result recorded for the matter decided | direct |
| [rationale](../slots/rationale.md) | 0..1 <br/> [String](../types/String.md) | The reason given for a recorded conclusion or decision | direct |
| [informedByEvaluation](../slots/informedByEvaluation.md) | * <br/> [AccessEvaluation](../classes/AccessEvaluation.md) | Evaluation taken into account in reaching this decision | direct |
| [basedOnDecision](../slots/basedOnDecision.md) | * <br/> [Decision](../classes/Decision.md) | Earlier decision taken into account | direct |
| [consideredVersion](../slots/consideredVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The specific revision taken into account when preparing this record | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Decision](../classes/Decision.md) | [basedOnDecision](../slots/basedOnDecision.md) | range | [Decision](../classes/Decision.md) |
| [AccessDecision](../classes/AccessDecision.md) | [basedOnDecision](../slots/basedOnDecision.md) | range | [Decision](../classes/Decision.md) |
| [FundingDecision](../classes/FundingDecision.md) | [basedOnDecision](../slots/basedOnDecision.md) | range | [Decision](../classes/Decision.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:Decision |
| native | ramo:Decision |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Decision
description: A formal determination concerning a defined subject and scope.
title: Decision
from_schema: https://w3id.org/ramo/
is_a: Thing
abstract: true
slots:
- scope
- outcome
- rationale
- informedByEvaluation
- basedOnDecision
- consideredVersion
slot_usage:
  scope:
    name: scope
    range: Thing
    required: true
    multivalued: true
  outcome:
    name: outcome
    range: Concept
    required: true
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  basedOnDecision:
    name: basedOnDecision
    range: Decision
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
class_uri: ramo:Decision

```
</details>

### Induced

<details>
```yaml
name: Decision
description: A formal determination concerning a defined subject and scope.
title: Decision
from_schema: https://w3id.org/ramo/
is_a: Thing
abstract: true
slot_usage:
  scope:
    name: scope
    range: Thing
    required: true
    multivalued: true
  outcome:
    name: outcome
    range: Concept
    required: true
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  basedOnDecision:
    name: basedOnDecision
    range: Decision
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
attributes:
  scope:
    name: scope
    description: The resource or resources to which the subject applies.
    title: scope
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:scope
    alias: scope
    owner: Decision
    domain_of:
    - Role
    - Decision
    - AccessDecision
    - FundingDecision
    - CostComponent
    range: Thing
    required: true
    multivalued: true
  outcome:
    name: outcome
    description: The formal result recorded for the matter decided.
    title: outcome
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:outcome
    alias: outcome
    owner: Decision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: Concept
    required: true
    multivalued: false
  rationale:
    name: rationale
    description: The reason given for a recorded conclusion or decision.
    title: rationale
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:rationale
    alias: rationale
    owner: Decision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    range: string
    required: false
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    description: Evaluation taken into account in reaching this decision.
    title: informed by evaluation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:informedByEvaluation
    alias: informedByEvaluation
    owner: Decision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: AccessEvaluation
    required: false
    multivalued: true
  basedOnDecision:
    name: basedOnDecision
    description: Earlier decision taken into account. No rule for combining outcomes
      is implied.
    title: based on decision
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:basedOnDecision
    alias: basedOnDecision
    owner: Decision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: Decision
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    description: The specific revision taken into account when preparing this record.
    title: considered version
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:consideredVersion
    alias: consideredVersion
    owner: Decision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    - Quotation
    range: Revision
    required: false
    multivalued: false
class_uri: ramo:Decision

```
</details>