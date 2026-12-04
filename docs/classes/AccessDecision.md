

# Class: Access decision (AccessDecision) 


_A formal decision on whether access is granted for the request or items concerned._





URI: [ramo:AccessDecision](https://w3id.org/ramo/AccessDecision)






```mermaid
 classDiagram
    class AccessDecision
    click AccessDecision href "../AccessDecision"
      Decision <|-- AccessDecision
        click Decision href "../Decision"
      
      AccessDecision : basedOnDecision
        
          
    
    
    AccessDecision --> "*" Decision : basedOnDecision
    click Decision href "../Decision"

        
      AccessDecision : consideredVersion
        
          
    
    
    AccessDecision --> "0..1" Revision : consideredVersion
    click Revision href "../Revision"

        
      AccessDecision : decisionCondition
        
          
    
    
    AccessDecision --> "*" Thing : decisionCondition
    click Thing href "../Thing"

        
      AccessDecision : informedByEvaluation
        
          
    
    
    AccessDecision --> "*" AccessEvaluation : informedByEvaluation
    click AccessEvaluation href "../AccessEvaluation"

        
      AccessDecision : outcome
        
          
    
    
    AccessDecision --> "1" Concept : outcome
    click Concept href "../Concept"

        
      AccessDecision : rationale
        
      AccessDecision : recordedAt
        
      AccessDecision : responsibleAgent
        
          
    
    
    AccessDecision --> "1..*" Agent : responsibleAgent
    click Agent href "../Agent"

        
      AccessDecision : scope
        
          
    
    
    AccessDecision --> "1..*" Thing : scope
    click Thing href "../Thing"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * [Decision](../classes/Decision.md)
        * **AccessDecision**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [scope](../slots/scope.md) | 1..* <br/> [Thing](../classes/Thing.md) | The resource or resources to which the subject applies | direct |
| [outcome](../slots/outcome.md) | 1 <br/> [Concept](../classes/Concept.md) | The formal result recorded for the matter decided | direct |
| [informedByEvaluation](../slots/informedByEvaluation.md) | * <br/> [AccessEvaluation](../classes/AccessEvaluation.md) | Evaluation taken into account in reaching this decision | direct |
| [responsibleAgent](../slots/responsibleAgent.md) | 1..* <br/> [Agent](../classes/Agent.md) | Person, organisation or panel responsible in the decision-maker role | direct |
| [recordedAt](../slots/recordedAt.md) | 1 <br/> [Datetime](../types/Datetime.md) | Date and time at which the information was recorded | direct |
| [rationale](../slots/rationale.md) | 0..1 <br/> [String](../types/String.md) | The reason given for a recorded conclusion or decision | direct |
| [decisionCondition](../slots/decisionCondition.md) | * <br/> [Thing](../classes/Thing.md) | Condition attached to approval or provision | direct |
| [consideredVersion](../slots/consideredVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The specific revision taken into account when preparing this record | direct |
| [basedOnDecision](../slots/basedOnDecision.md) | * <br/> [Decision](../classes/Decision.md) | Earlier decision taken into account | direct |









## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:AccessDecision |
| native | ramo:AccessDecision |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AccessDecision
description: A formal decision on whether access is granted for the request or items
  concerned.
title: Access decision
from_schema: https://w3id.org/ramo/
is_a: Decision
slots:
- scope
- outcome
- informedByEvaluation
- responsibleAgent
- recordedAt
- rationale
- decisionCondition
- consideredVersion
- basedOnDecision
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
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  responsibleAgent:
    name: responsibleAgent
    range: Agent
    required: true
    multivalued: true
  recordedAt:
    name: recordedAt
    range: datetime
    required: true
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  decisionCondition:
    name: decisionCondition
    range: Thing
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  basedOnDecision:
    name: basedOnDecision
    range: Decision
    required: false
    multivalued: true
class_uri: ramo:AccessDecision

```
</details>

### Induced

<details>
```yaml
name: AccessDecision
description: A formal decision on whether access is granted for the request or items
  concerned.
title: Access decision
from_schema: https://w3id.org/ramo/
is_a: Decision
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
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  responsibleAgent:
    name: responsibleAgent
    range: Agent
    required: true
    multivalued: true
  recordedAt:
    name: recordedAt
    range: datetime
    required: true
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  decisionCondition:
    name: decisionCondition
    range: Thing
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  basedOnDecision:
    name: basedOnDecision
    range: Decision
    required: false
    multivalued: true
attributes:
  scope:
    name: scope
    description: The resource or resources to which the subject applies.
    title: scope
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:scope
    alias: scope
    owner: AccessDecision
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
    owner: AccessDecision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: Concept
    required: true
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    description: Evaluation taken into account in reaching this decision.
    title: informed by evaluation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:informedByEvaluation
    alias: informedByEvaluation
    owner: AccessDecision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: AccessEvaluation
    required: false
    multivalued: true
  responsibleAgent:
    name: responsibleAgent
    description: Person, organisation or panel responsible in the decision-maker role.
    title: responsible Agent
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:responsibleAgent
    alias: responsibleAgent
    owner: AccessDecision
    domain_of:
    - AccessDecision
    range: Agent
    required: true
    multivalued: true
  recordedAt:
    name: recordedAt
    description: Date and time at which the information was recorded.
    title: recorded at
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:recordedAt
    alias: recordedAt
    owner: AccessDecision
    domain_of:
    - AccessDecision
    - ProviderFeedback
    range: datetime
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
    owner: AccessDecision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    range: string
    required: false
    multivalued: false
  decisionCondition:
    name: decisionCondition
    description: Condition attached to approval or provision.
    title: condition
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:decisionCondition
    alias: decisionCondition
    owner: AccessDecision
    domain_of:
    - AccessDecision
    range: Thing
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
    owner: AccessDecision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    - Quotation
    range: Revision
    required: false
    multivalued: false
  basedOnDecision:
    name: basedOnDecision
    description: Earlier decision taken into account. No rule for combining outcomes
      is implied.
    title: based on decision
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:basedOnDecision
    alias: basedOnDecision
    owner: AccessDecision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: Decision
    required: false
    multivalued: true
class_uri: ramo:AccessDecision

```
</details>