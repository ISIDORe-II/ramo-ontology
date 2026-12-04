

# Class: Funding decision (FundingDecision) 


_A formal decision on whether financial support is awarded for the scope concerned._





URI: [ramo:FundingDecision](https://w3id.org/ramo/FundingDecision)






```mermaid
 classDiagram
    class FundingDecision
    click FundingDecision href "../FundingDecision"
      Decision <|-- FundingDecision
        click Decision href "../Decision"
      
      FundingDecision : amountAwarded
        
      FundingDecision : basedOnDecision
        
          
    
    
    FundingDecision --> "*" Decision : basedOnDecision
    click Decision href "../Decision"

        
      FundingDecision : consideredVersion
        
          
    
    
    FundingDecision --> "0..1" Revision : consideredVersion
    click Revision href "../Revision"

        
      FundingDecision : currency
        
      FundingDecision : dateIssued
        
      FundingDecision : externalApprovalReference
        
      FundingDecision : fundingSource
        
          
    
    
    FundingDecision --> "0..1" FundingSource : fundingSource
    click FundingSource href "../FundingSource"

        
      FundingDecision : informedByEvaluation
        
          
    
    
    FundingDecision --> "*" AccessEvaluation : informedByEvaluation
    click AccessEvaluation href "../AccessEvaluation"

        
      FundingDecision : outcome
        
          
    
    
    FundingDecision --> "1" Concept : outcome
    click Concept href "../Concept"

        
      FundingDecision : rationale
        
      FundingDecision : referenceIssuer
        
          
    
    
    FundingDecision --> "0..1" Agent : referenceIssuer
    click Agent href "../Agent"

        
      FundingDecision : scope
        
          
    
    
    FundingDecision --> "1..*" Thing : scope
    click Thing href "../Thing"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * [Decision](../classes/Decision.md)
        * **FundingDecision**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [scope](../slots/scope.md) | 1..* <br/> [Thing](../classes/Thing.md) | The resource or resources to which the subject applies | direct |
| [outcome](../slots/outcome.md) | 1 <br/> [Concept](../classes/Concept.md) | The formal result recorded for the matter decided | direct |
| [fundingSource](../slots/fundingSource.md) | 0..1 <br/> [FundingSource](../classes/FundingSource.md) | Source to which the decision applies | direct |
| [amountAwarded](../slots/amountAwarded.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Amount awarded if known, distinct from the amount invoiced or paid | direct |
| [externalApprovalReference](../slots/externalApprovalReference.md) | 0..1 <br/> [String](../types/String.md) | Reference assigned by an external funder or decision issuer | direct |
| [referenceIssuer](../slots/referenceIssuer.md) | 0..1 <br/> [Agent](../classes/Agent.md) | Who issued the external approval reference; not necessarily the infrastructur... | direct |
| [dateIssued](../slots/dateIssued.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | Date of formal issuance of the resource | direct |
| [informedByEvaluation](../slots/informedByEvaluation.md) | * <br/> [AccessEvaluation](../classes/AccessEvaluation.md) | Evaluation taken into account in reaching this decision | direct |
| [rationale](../slots/rationale.md) | 0..1 <br/> [String](../types/String.md) | The reason given for a recorded conclusion or decision | direct |
| [basedOnDecision](../slots/basedOnDecision.md) | * <br/> [Decision](../classes/Decision.md) | Earlier decision taken into account | direct |
| [consideredVersion](../slots/consideredVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The specific revision taken into account when preparing this record | direct |
| [currency](../slots/currency.md) | 0..1 <br/> [String](../types/String.md) | The three-letter currency code used to identify a currency, as defined by ISO... | direct |









## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:FundingDecision |
| native | ramo:FundingDecision |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FundingDecision
description: A formal decision on whether financial support is awarded for the scope
  concerned.
title: Funding decision
from_schema: https://w3id.org/ramo/
is_a: Decision
slots:
- scope
- outcome
- fundingSource
- amountAwarded
- externalApprovalReference
- referenceIssuer
- dateIssued
- informedByEvaluation
- rationale
- basedOnDecision
- consideredVersion
- currency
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
  fundingSource:
    name: fundingSource
    range: FundingSource
    required: false
    multivalued: false
  amountAwarded:
    name: amountAwarded
    range: decimal
    required: false
    multivalued: false
  externalApprovalReference:
    name: externalApprovalReference
    range: string
    required: false
    multivalued: false
  referenceIssuer:
    name: referenceIssuer
    range: Agent
    required: false
    multivalued: false
  dateIssued:
    name: dateIssued
    range: datetime
    required: false
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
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
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
class_uri: ramo:FundingDecision

```
</details>

### Induced

<details>
```yaml
name: FundingDecision
description: A formal decision on whether financial support is awarded for the scope
  concerned.
title: Funding decision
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
  fundingSource:
    name: fundingSource
    range: FundingSource
    required: false
    multivalued: false
  amountAwarded:
    name: amountAwarded
    range: decimal
    required: false
    multivalued: false
  externalApprovalReference:
    name: externalApprovalReference
    range: string
    required: false
    multivalued: false
  referenceIssuer:
    name: referenceIssuer
    range: Agent
    required: false
    multivalued: false
  dateIssued:
    name: dateIssued
    range: datetime
    required: false
    multivalued: false
  informedByEvaluation:
    name: informedByEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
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
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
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
    owner: FundingDecision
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
    owner: FundingDecision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: Concept
    required: true
    multivalued: false
  fundingSource:
    name: fundingSource
    description: Source to which the decision applies.
    title: funding source
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundingSource
    alias: fundingSource
    owner: FundingDecision
    domain_of:
    - FundingDecision
    range: FundingSource
    required: false
    multivalued: false
  amountAwarded:
    name: amountAwarded
    description: Amount awarded if known, distinct from the amount invoiced or paid.
    title: amount awarded
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:amountAwarded
    alias: amountAwarded
    owner: FundingDecision
    domain_of:
    - FundingDecision
    range: decimal
    required: false
    multivalued: false
  externalApprovalReference:
    name: externalApprovalReference
    description: Reference assigned by an external funder or decision issuer.
    title: external approval reference
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:externalApprovalReference
    alias: externalApprovalReference
    owner: FundingDecision
    domain_of:
    - FundingDecision
    range: string
    required: false
    multivalued: false
  referenceIssuer:
    name: referenceIssuer
    description: Who issued the external approval reference; not necessarily the infrastructure
      handling the request.
    title: reference issuer
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:referenceIssuer
    alias: referenceIssuer
    owner: FundingDecision
    domain_of:
    - FundingDecision
    range: Agent
    required: false
    multivalued: false
  dateIssued:
    name: dateIssued
    description: Date of formal issuance of the resource.
    title: date issued
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:issued
    alias: dateIssued
    owner: FundingDecision
    domain_of:
    - AccessEvaluation
    - FundingDecision
    range: datetime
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
    owner: FundingDecision
    domain_of:
    - Decision
    - AccessDecision
    - FundingDecision
    range: AccessEvaluation
    required: false
    multivalued: true
  rationale:
    name: rationale
    description: The reason given for a recorded conclusion or decision.
    title: rationale
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:rationale
    alias: rationale
    owner: FundingDecision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    range: string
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
    owner: FundingDecision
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
    owner: FundingDecision
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    - Quotation
    range: Revision
    required: false
    multivalued: false
  currency:
    name: currency
    description: The three-letter currency code used to identify a currency, as defined
      by ISO 4217 (e.g. EUR or GBP).
    title: currency
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
    rank: 1000
    slot_uri: frapo:hasCurrencyCode
    ifabsent: string(EUR)
    alias: currency
    owner: FundingDecision
    domain_of:
    - RequestedItem
    - FundingDecision
    - Quotation
    - CostComponent
    - Invoice
    range: string
    required: false
    multivalued: false
class_uri: ramo:FundingDecision

```
</details>