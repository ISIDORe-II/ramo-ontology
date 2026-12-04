

# Class: Access evaluation (AccessEvaluation) 


_An individual or collective assessment of the possibilities or conditions of access for a request or its items._





URI: [ramo:AccessEvaluation](https://w3id.org/ramo/AccessEvaluation)






```mermaid
 classDiagram
    class AccessEvaluation
    click AccessEvaluation href "../AccessEvaluation"
      Thing <|-- AccessEvaluation
        click Thing href "../Thing"
      
      AccessEvaluation : attachment
        
          
    
    
    AccessEvaluation --> "*" File : attachment
    click File href "../File"

        
      AccessEvaluation : basedOnEvaluation
        
          
    
    
    AccessEvaluation --> "*" AccessEvaluation : basedOnEvaluation
    click AccessEvaluation href "../AccessEvaluation"

        
      AccessEvaluation : conclusion
        
          
    
    
    AccessEvaluation --> "0..1" Concept : conclusion
    click Concept href "../Concept"

        
      AccessEvaluation : conclusionMethod
        
          
    
    
    AccessEvaluation --> "0..1" Concept : conclusionMethod
    click Concept href "../Concept"

        
      AccessEvaluation : conclusionMethodText
        
      AccessEvaluation : conclusionText
        
      AccessEvaluation : consideredVersion
        
          
    
    
    AccessEvaluation --> "0..1" Revision : consideredVersion
    click Revision href "../Revision"

        
      AccessEvaluation : considersCriterion
        
          
    
    
    AccessEvaluation --> "*" Criterion : considersCriterion
    click Criterion href "../Criterion"

        
      AccessEvaluation : criterionAssessment
        
          
    
    
    AccessEvaluation --> "*" CriterionAssessment : criterionAssessment
    click CriterionAssessment href "../CriterionAssessment"

        
      AccessEvaluation : dateIssued
        
      AccessEvaluation : evaluates
        
          
    
    
    AccessEvaluation --> "1..*" Thing : evaluates
    click Thing href "../Thing"

        
      AccessEvaluation : evaluationPanel
        
          
    
    
    AccessEvaluation --> "0..1" EvaluationPanel : evaluationPanel
    click EvaluationPanel href "../EvaluationPanel"

        
      AccessEvaluation : evidenceConsidered
        
          
    
    
    AccessEvaluation --> "*" Evidence : evidenceConsidered
    click Evidence href "../Evidence"

        
      AccessEvaluation : fundingSourceUnderReview
        
          
    
    
    AccessEvaluation --> "0..1" FundingSource : fundingSourceUnderReview
    click FundingSource href "../FundingSource"

        
      AccessEvaluation : issuedBy
        
          
    
    
    AccessEvaluation --> "0..1" UserAccount : issuedBy
    click UserAccount href "../UserAccount"

        
      AccessEvaluation : message
        
          
    
    
    AccessEvaluation --> "*" Message : message
    click Message href "../Message"

        
      AccessEvaluation : rationale
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **AccessEvaluation**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [evaluates](../slots/evaluates.md) | 1..* <br/> [Thing](../classes/Thing.md) | The whole request or selected requested items assessed in this record | direct |
| [issuedBy](../slots/issuedBy.md) | 0..1 <br/> [UserAccount](../classes/UserAccount.md) | Account that issues the evaluation | direct |
| [evaluationPanel](../slots/evaluationPanel.md) | 0..1 <br/> [EvaluationPanel](../classes/EvaluationPanel.md) | The panel involved in the assessment | direct |
| [considersCriterion](../slots/considersCriterion.md) | * <br/> [Criterion](../classes/Criterion.md) | A stated judgement rule considered in this evaluation | direct |
| [conclusion](../slots/conclusion.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The recommendation, such as eligible, ineligible or more information needed | direct |
| [rationale](../slots/rationale.md) | 0..1 <br/> [String](../types/String.md) | The reason given for a recorded conclusion or decision | direct |
| [basedOnEvaluation](../slots/basedOnEvaluation.md) | * <br/> [AccessEvaluation](../classes/AccessEvaluation.md) | Earlier, separately retained evaluations used to reach this conclusion | direct |
| [conclusionMethod](../slots/conclusionMethod.md) | 0..1 <br/> [Concept](../classes/Concept.md) | How a collective conclusion was reached, such as consensus, majority vote or ... | direct |
| [dateIssued](../slots/dateIssued.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | Date of formal issuance of the resource | direct |
| [criterionAssessment](../slots/criterionAssessment.md) | * <br/> [CriterionAssessment](../classes/CriterionAssessment.md) | A result recorded for one assessment criterion | direct |
| [consideredVersion](../slots/consideredVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The specific revision taken into account when preparing this record | direct |
| [attachment](../slots/attachment.md) | * <br/> [File](../classes/File.md) | File attached to this record | direct |
| [message](../slots/message.md) | * <br/> [Message](../classes/Message.md) | Message linked to this record | direct |
| [fundingSourceUnderReview](../slots/fundingSourceUnderReview.md) | 0..1 <br/> [FundingSource](../classes/FundingSource.md) | Source being considered when the evaluation concerns access funding | direct |
| [evidenceConsidered](../slots/evidenceConsidered.md) | * <br/> [Evidence](../classes/Evidence.md) | Evidence actually used in this assessment; an attachment is not automatically... | direct |
| [conclusionText](../slots/conclusionText.md) | 0..1 <br/> [String](../types/String.md) | Recommendation recorded in words rather than as a controlled term | direct |
| [conclusionMethodText](../slots/conclusionMethodText.md) | 0..1 <br/> [String](../types/String.md) | Description of how the conclusion was reached when no controlled term is used | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [basedOnEvaluation](../slots/basedOnEvaluation.md) | range | [AccessEvaluation](../classes/AccessEvaluation.md) |
| [Decision](../classes/Decision.md) | [informedByEvaluation](../slots/informedByEvaluation.md) | range | [AccessEvaluation](../classes/AccessEvaluation.md) |
| [AccessDecision](../classes/AccessDecision.md) | [informedByEvaluation](../slots/informedByEvaluation.md) | range | [AccessEvaluation](../classes/AccessEvaluation.md) |
| [FundingDecision](../classes/FundingDecision.md) | [informedByEvaluation](../slots/informedByEvaluation.md) | range | [AccessEvaluation](../classes/AccessEvaluation.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:AccessEvaluation |
| native | ramo:AccessEvaluation |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AccessEvaluation
description: An individual or collective assessment of the possibilities or conditions
  of access for a request or its items.
title: Access evaluation
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- evaluates
- issuedBy
- evaluationPanel
- considersCriterion
- conclusion
- rationale
- basedOnEvaluation
- conclusionMethod
- dateIssued
- criterionAssessment
- consideredVersion
- attachment
- message
- fundingSourceUnderReview
- evidenceConsidered
- conclusionText
- conclusionMethodText
slot_usage:
  evaluates:
    name: evaluates
    range: Thing
    required: true
    multivalued: true
  issuedBy:
    name: issuedBy
    range: UserAccount
    required: false
    multivalued: false
  evaluationPanel:
    name: evaluationPanel
    range: EvaluationPanel
    required: false
    multivalued: false
  considersCriterion:
    name: considersCriterion
    range: Criterion
    required: false
    multivalued: true
  conclusion:
    name: conclusion
    range: Concept
    required: false
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  basedOnEvaluation:
    name: basedOnEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  conclusionMethod:
    name: conclusionMethod
    range: Concept
    required: false
    multivalued: false
  dateIssued:
    name: dateIssued
    range: datetime
    required: false
    multivalued: false
  criterionAssessment:
    name: criterionAssessment
    range: CriterionAssessment
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
  message:
    name: message
    range: Message
    required: false
    multivalued: true
  fundingSourceUnderReview:
    name: fundingSourceUnderReview
    range: FundingSource
    required: false
    multivalued: false
  evidenceConsidered:
    name: evidenceConsidered
    range: Evidence
    required: false
    multivalued: true
  conclusionText:
    name: conclusionText
    range: string
    required: false
    multivalued: false
  conclusionMethodText:
    name: conclusionMethodText
    range: string
    required: false
    multivalued: false
class_uri: ramo:AccessEvaluation

```
</details>

### Induced

<details>
```yaml
name: AccessEvaluation
description: An individual or collective assessment of the possibilities or conditions
  of access for a request or its items.
title: Access evaluation
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  evaluates:
    name: evaluates
    range: Thing
    required: true
    multivalued: true
  issuedBy:
    name: issuedBy
    range: UserAccount
    required: false
    multivalued: false
  evaluationPanel:
    name: evaluationPanel
    range: EvaluationPanel
    required: false
    multivalued: false
  considersCriterion:
    name: considersCriterion
    range: Criterion
    required: false
    multivalued: true
  conclusion:
    name: conclusion
    range: Concept
    required: false
    multivalued: false
  rationale:
    name: rationale
    range: string
    required: false
    multivalued: false
  basedOnEvaluation:
    name: basedOnEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  conclusionMethod:
    name: conclusionMethod
    range: Concept
    required: false
    multivalued: false
  dateIssued:
    name: dateIssued
    range: datetime
    required: false
    multivalued: false
  criterionAssessment:
    name: criterionAssessment
    range: CriterionAssessment
    required: false
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
  message:
    name: message
    range: Message
    required: false
    multivalued: true
  fundingSourceUnderReview:
    name: fundingSourceUnderReview
    range: FundingSource
    required: false
    multivalued: false
  evidenceConsidered:
    name: evidenceConsidered
    range: Evidence
    required: false
    multivalued: true
  conclusionText:
    name: conclusionText
    range: string
    required: false
    multivalued: false
  conclusionMethodText:
    name: conclusionMethodText
    range: string
    required: false
    multivalued: false
attributes:
  evaluates:
    name: evaluates
    description: The whole request or selected requested items assessed in this record.
    title: evaluates
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:evaluates
    alias: evaluates
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: Thing
    required: true
    multivalued: true
  issuedBy:
    name: issuedBy
    description: Account that issues the evaluation.
    title: issued by
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:issuedBy
    alias: issuedBy
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: UserAccount
    required: false
    multivalued: false
  evaluationPanel:
    name: evaluationPanel
    description: The panel involved in the assessment.
    title: evaluation panel
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:evaluationPanel
    alias: evaluationPanel
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: EvaluationPanel
    required: false
    multivalued: false
  considersCriterion:
    name: considersCriterion
    description: A stated judgement rule considered in this evaluation.
    title: considers criterion
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:considersCriterion
    alias: considersCriterion
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: Criterion
    required: false
    multivalued: true
  conclusion:
    name: conclusion
    description: The recommendation, such as eligible, ineligible or more information
      needed.
    title: conclusion
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:conclusion
    alias: conclusion
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: Concept
    required: false
    multivalued: false
  rationale:
    name: rationale
    description: The reason given for a recorded conclusion or decision.
    title: rationale
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:rationale
    alias: rationale
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    range: string
    required: false
    multivalued: false
  basedOnEvaluation:
    name: basedOnEvaluation
    description: Earlier, separately retained evaluations used to reach this conclusion.
      A collective conclusion is another Access evaluation, not a replacement for
      its individual inputs.
    title: based on evaluation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:basedOnEvaluation
    alias: basedOnEvaluation
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: AccessEvaluation
    required: false
    multivalued: true
  conclusionMethod:
    name: conclusionMethod
    description: How a collective conclusion was reached, such as consensus, majority
      vote or arbitration.
    title: conclusion method
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:conclusionMethod
    alias: conclusionMethod
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: Concept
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
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    - FundingDecision
    range: datetime
    required: false
    multivalued: false
  criterionAssessment:
    name: criterionAssessment
    description: A result recorded for one assessment criterion.
    title: criterion assessment
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:criterionAssessment
    alias: criterionAssessment
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: CriterionAssessment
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
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    - Quotation
    range: Revision
    required: false
    multivalued: false
  attachment:
    name: attachment
    description: File attached to this record.
    title: attachment
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:attachment
    alias: attachment
    owner: AccessEvaluation
    domain_of:
    - AccessRequest
    - UserProfile
    - AccessEvaluation
    - Message
    range: File
    required: false
    multivalued: true
  message:
    name: message
    description: Message linked to this record.
    title: message
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:message
    alias: message
    owner: AccessEvaluation
    domain_of:
    - AccessRequest
    - AccessEvaluation
    range: Message
    required: false
    multivalued: true
  fundingSourceUnderReview:
    name: fundingSourceUnderReview
    description: Source being considered when the evaluation concerns access funding.
    title: funding source under review
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundingSourceUnderReview
    alias: fundingSourceUnderReview
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: FundingSource
    required: false
    multivalued: false
  evidenceConsidered:
    name: evidenceConsidered
    description: Evidence actually used in this assessment; an attachment is not automatically
      evidence.
    title: evidence considered
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:evidenceConsidered
    alias: evidenceConsidered
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: Evidence
    required: false
    multivalued: true
  conclusionText:
    name: conclusionText
    description: Recommendation recorded in words rather than as a controlled term.
    title: conclusion (text)
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:conclusionText
    alias: conclusionText
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: string
    required: false
    multivalued: false
  conclusionMethodText:
    name: conclusionMethodText
    description: Description of how the conclusion was reached when no controlled
      term is used.
    title: conclusion method (text)
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:conclusionMethodText
    alias: conclusionMethodText
    owner: AccessEvaluation
    domain_of:
    - AccessEvaluation
    range: string
    required: false
    multivalued: false
class_uri: ramo:AccessEvaluation

```
</details>