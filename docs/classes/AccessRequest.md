

# Class: Access request (AccessRequest) 


_A request for access to one or more resources._





URI: [ramo:AccessRequest](https://w3id.org/ramo/AccessRequest)






```mermaid
 classDiagram
    class AccessRequest
    click AccessRequest href "../AccessRequest"
      Thing <|-- AccessRequest
        click Thing href "../Thing"
      
      AccessRequest : accessChannel
        
          
    
    
    AccessRequest --> "0..1" AccessChannel : accessChannel
    click AccessChannel href "../AccessChannel"

        
      AccessRequest : agreement
        
          
    
    
    AccessRequest --> "*" Agreement : agreement
    click Agreement href "../Agreement"

        
      AccessRequest : applicationMotivation
        
      AccessRequest : assignedFundingSource
        
          
    
    
    AccessRequest --> "*" FundingSource : assignedFundingSource
    click FundingSource href "../FundingSource"

        
      AccessRequest : attachment
        
          
    
    
    AccessRequest --> "*" File : attachment
    click File href "../File"

        
      AccessRequest : costComponent
        
          
    
    
    AccessRequest --> "*" CostComponent : costComponent
    click CostComponent href "../CostComponent"

        
      AccessRequest : createdAt
        
      AccessRequest : fundingFallback
        
          
    
    
    AccessRequest --> "0..1" Concept : fundingFallback
    click Concept href "../Concept"

        
      AccessRequest : fundingRequested
        
      AccessRequest : identifier
        
      AccessRequest : invoice
        
          
    
    
    AccessRequest --> "*" Invoice : invoice
    click Invoice href "../Invoice"

        
      AccessRequest : message
        
          
    
    
    AccessRequest --> "*" Message : message
    click Message href "../Message"

        
      AccessRequest : modified
        
      AccessRequest : modifiedBy
        
          
    
    
    AccessRequest --> "0..1" UserAccount : modifiedBy
    click UserAccount href "../UserAccount"

        
      AccessRequest : parentRequest
        
          
    
    
    AccessRequest --> "0..1" AccessRequest : parentRequest
    click AccessRequest href "../AccessRequest"

        
      AccessRequest : preferredFundingSource
        
          
    
    
    AccessRequest --> "*" FundingSource : preferredFundingSource
    click FundingSource href "../FundingSource"

        
      AccessRequest : preferredPeriod
        
          
    
    
    AccessRequest --> "0..1" Interval : preferredPeriod
    click Interval href "../Interval"

        
      AccessRequest : projectContext
        
          
    
    
    AccessRequest --> "1" ProjectContext : projectContext
    click ProjectContext href "../ProjectContext"

        
      AccessRequest : proofOfDelivery
        
          
    
    
    AccessRequest --> "*" File : proofOfDelivery
    click File href "../File"

        
      AccessRequest : provider
        
          
    
    
    AccessRequest --> "1..*" Provider : provider
    click Provider href "../Provider"

        
      AccessRequest : qualificationDocument
        
          
    
    
    AccessRequest --> "*" File : qualificationDocument
    click File href "../File"

        
      AccessRequest : quotation
        
          
    
    
    AccessRequest --> "*" Quotation : quotation
    click Quotation href "../Quotation"

        
      AccessRequest : requestedItem
        
          
    
    
    AccessRequest --> "1..*" RequestedItem : requestedItem
    click RequestedItem href "../RequestedItem"

        
      AccessRequest : revisionHistory
        
          
    
    
    AccessRequest --> "*" Revision : revisionHistory
    click Revision href "../Revision"

        
      AccessRequest : status
        
          
    
    
    AccessRequest --> "0..1" Concept : status
    click Concept href "../Concept"

        
      AccessRequest : submittedAt
        
      AccessRequest : subRequest
        
          
    
    
    AccessRequest --> "*" AccessRequest : subRequest
    click AccessRequest href "../AccessRequest"

        
      AccessRequest : userAccount
        
          
    
    
    AccessRequest --> "1" UserAccount : userAccount
    click UserAccount href "../UserAccount"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **AccessRequest**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [identifier](../slots/identifier.md) | 1 <br/> [String](../types/String.md) | An unambiguous reference to the resource within a given context | direct |
| [userAccount](../slots/userAccount.md) | 1 <br/> [UserAccount](../classes/UserAccount.md) | Account under which the submission was made | direct |
| [requestedItem](../slots/requestedItem.md) | 1..* <br/> [RequestedItem](../classes/RequestedItem.md) | A requested line item included in or covered by the record | direct |
| [projectContext](../slots/projectContext.md) | 1 <br/> [ProjectContext](../classes/ProjectContext.md) | Project information that explains the purpose of the request | direct |
| [submittedAt](../slots/submittedAt.md) | 1 <br/> [Datetime](../types/Datetime.md) | Date of submission of the resource | direct |
| [preferredPeriod](../slots/preferredPeriod.md) | 0..1 <br/> [Interval](../classes/Interval.md) | The time interval preferred for a planned activity | direct |
| [applicationMotivation](../slots/applicationMotivation.md) | 0..1 <br/> [String](../types/String.md) | Why the requested services support this project; distinct from the general pr... | direct |
| [status](../slots/status.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The current operational or administrative state of the resource | direct |
| [parentRequest](../slots/parentRequest.md) | 0..1 <br/> [AccessRequest](../classes/AccessRequest.md) | The request of which this request forms a part | direct |
| [subRequest](../slots/subRequest.md) | * <br/> [AccessRequest](../classes/AccessRequest.md) | A subsidiary request forming part of this request | direct |
| [provider](../slots/provider.md) | 1..* <br/> [Provider](../classes/Provider.md) | An organisation providing the resource or access concerned | direct |
| [createdAt](../slots/createdAt.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | Date of creation of the resource | direct |
| [modified](../slots/modified.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | Date on which the resource was changed | direct |
| [modifiedBy](../slots/modifiedBy.md) | 0..1 <br/> [UserAccount](../classes/UserAccount.md) | Account responsible for the recorded modification | direct |
| [revisionHistory](../slots/revisionHistory.md) | * <br/> [Revision](../classes/Revision.md) | A recorded revision from which an earlier state of the resource can be retrie... | direct |
| [message](../slots/message.md) | * <br/> [Message](../classes/Message.md) | Message linked to this record | direct |
| [attachment](../slots/attachment.md) | * <br/> [File](../classes/File.md) | File attached to this record | direct |
| [qualificationDocument](../slots/qualificationDocument.md) | * <br/> [File](../classes/File.md) | Reusable file documenting qualification or authorisation | direct |
| [agreement](../slots/agreement.md) | * <br/> [Agreement](../classes/Agreement.md) | Agreement associated with this record; the agreement identifies its coverage | direct |
| [proofOfDelivery](../slots/proofOfDelivery.md) | * <br/> [File](../classes/File.md) | A file documenting delivery of the resource or performance of the activity | direct |
| [costComponent](../slots/costComponent.md) | * <br/> [CostComponent](../classes/CostComponent.md) | A separately identified charge associated with the resource or activity | direct |
| [fundingRequested](../slots/fundingRequested.md) | 0..1 <br/> [Boolean](../types/Boolean.md) | Whether financial support is requested | direct |
| [preferredFundingSource](../slots/preferredFundingSource.md) | * <br/> [FundingSource](../classes/FundingSource.md) | A source of financial support preferred by the applicant | direct |
| [assignedFundingSource](../slots/assignedFundingSource.md) | * <br/> [FundingSource](../classes/FundingSource.md) | Funding source selected for consideration by the receiving infrastructure, no... | direct |
| [fundingFallback](../slots/fundingFallback.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The applicant's stated preference if funding is refused; it does not itself t... | direct |
| [accessChannel](../slots/accessChannel.md) | 0..1 <br/> [AccessChannel](../classes/AccessChannel.md) | Channel via which the request was received | direct |
| [quotation](../slots/quotation.md) | * <br/> [Quotation](../classes/Quotation.md) | A quotation setting out the proposed terms or price | direct |
| [invoice](../slots/invoice.md) | * <br/> [Invoice](../classes/Invoice.md) | An invoice associated with the resource or transaction | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [parentRequest](../slots/parentRequest.md) | range | [AccessRequest](../classes/AccessRequest.md) |
| [AccessRequest](../classes/AccessRequest.md) | [subRequest](../slots/subRequest.md) | range | [AccessRequest](../classes/AccessRequest.md) |
| [AccessProvision](../classes/AccessProvision.md) | [accessRequest](../slots/accessRequest.md) | range | [AccessRequest](../classes/AccessRequest.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:AccessRequest |
| native | ramo:AccessRequest |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AccessRequest
description: A request for access to one or more resources.
title: Access request
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- identifier
- userAccount
- requestedItem
- projectContext
- submittedAt
- preferredPeriod
- applicationMotivation
- status
- parentRequest
- subRequest
- provider
- createdAt
- modified
- modifiedBy
- revisionHistory
- message
- attachment
- qualificationDocument
- agreement
- proofOfDelivery
- costComponent
- fundingRequested
- preferredFundingSource
- assignedFundingSource
- fundingFallback
- accessChannel
- quotation
- invoice
slot_usage:
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  userAccount:
    name: userAccount
    range: UserAccount
    required: true
    multivalued: false
  requestedItem:
    name: requestedItem
    range: RequestedItem
    required: true
    multivalued: true
  projectContext:
    name: projectContext
    range: ProjectContext
    required: true
    multivalued: false
  submittedAt:
    name: submittedAt
    range: datetime
    required: true
    multivalued: false
  preferredPeriod:
    name: preferredPeriod
    range: Interval
    required: false
    multivalued: false
  applicationMotivation:
    name: applicationMotivation
    range: string
    required: false
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  parentRequest:
    name: parentRequest
    range: AccessRequest
    required: false
    multivalued: false
  subRequest:
    name: subRequest
    range: AccessRequest
    required: false
    multivalued: true
  provider:
    name: provider
    range: Provider
    required: true
    multivalued: true
  createdAt:
    name: createdAt
    range: datetime
    required: false
    multivalued: false
  modified:
    name: modified
    range: datetime
    required: false
    multivalued: false
  modifiedBy:
    name: modifiedBy
    range: UserAccount
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
  message:
    name: message
    range: Message
    required: false
    multivalued: true
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
  qualificationDocument:
    name: qualificationDocument
    range: File
    required: false
    multivalued: true
  agreement:
    name: agreement
    range: Agreement
    required: false
    multivalued: true
  proofOfDelivery:
    name: proofOfDelivery
    range: File
    required: false
    multivalued: true
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  fundingRequested:
    name: fundingRequested
    range: boolean
    required: false
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    range: FundingSource
    required: false
    multivalued: true
  assignedFundingSource:
    name: assignedFundingSource
    range: FundingSource
    required: false
    multivalued: true
  fundingFallback:
    name: fundingFallback
    range: Concept
    required: false
    multivalued: false
  accessChannel:
    name: accessChannel
    range: AccessChannel
    required: false
    multivalued: false
  quotation:
    name: quotation
    range: Quotation
    required: false
    multivalued: true
  invoice:
    name: invoice
    range: Invoice
    required: false
    multivalued: true
class_uri: ramo:AccessRequest

```
</details>

### Induced

<details>
```yaml
name: AccessRequest
description: A request for access to one or more resources.
title: Access request
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  userAccount:
    name: userAccount
    range: UserAccount
    required: true
    multivalued: false
  requestedItem:
    name: requestedItem
    range: RequestedItem
    required: true
    multivalued: true
  projectContext:
    name: projectContext
    range: ProjectContext
    required: true
    multivalued: false
  submittedAt:
    name: submittedAt
    range: datetime
    required: true
    multivalued: false
  preferredPeriod:
    name: preferredPeriod
    range: Interval
    required: false
    multivalued: false
  applicationMotivation:
    name: applicationMotivation
    range: string
    required: false
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  parentRequest:
    name: parentRequest
    range: AccessRequest
    required: false
    multivalued: false
  subRequest:
    name: subRequest
    range: AccessRequest
    required: false
    multivalued: true
  provider:
    name: provider
    range: Provider
    required: true
    multivalued: true
  createdAt:
    name: createdAt
    range: datetime
    required: false
    multivalued: false
  modified:
    name: modified
    range: datetime
    required: false
    multivalued: false
  modifiedBy:
    name: modifiedBy
    range: UserAccount
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
  message:
    name: message
    range: Message
    required: false
    multivalued: true
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
  qualificationDocument:
    name: qualificationDocument
    range: File
    required: false
    multivalued: true
  agreement:
    name: agreement
    range: Agreement
    required: false
    multivalued: true
  proofOfDelivery:
    name: proofOfDelivery
    range: File
    required: false
    multivalued: true
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  fundingRequested:
    name: fundingRequested
    range: boolean
    required: false
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    range: FundingSource
    required: false
    multivalued: true
  assignedFundingSource:
    name: assignedFundingSource
    range: FundingSource
    required: false
    multivalued: true
  fundingFallback:
    name: fundingFallback
    range: Concept
    required: false
    multivalued: false
  accessChannel:
    name: accessChannel
    range: AccessChannel
    required: false
    multivalued: false
  quotation:
    name: quotation
    range: Quotation
    required: false
    multivalued: true
  invoice:
    name: invoice
    range: Invoice
    required: false
    multivalued: true
attributes:
  identifier:
    name: identifier
    description: An unambiguous reference to the resource within a given context.
    title: identifier
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:identifier
    alias: identifier
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - EvaluationPanel
    - Quotation
    - Invoice
    range: string
    required: true
    multivalued: false
  userAccount:
    name: userAccount
    description: Account under which the submission was made.
    title: user account
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:userAccount
    alias: userAccount
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: UserAccount
    required: true
    multivalued: false
  requestedItem:
    name: requestedItem
    description: A requested line item included in or covered by the record.
    title: requested item
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:requestedItem
    alias: requestedItem
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - Quotation
    range: RequestedItem
    required: true
    multivalued: true
  projectContext:
    name: projectContext
    description: Project information that explains the purpose of the request.
    title: project context
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:projectContext
    alias: projectContext
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: ProjectContext
    required: true
    multivalued: false
  submittedAt:
    name: submittedAt
    description: Date of submission of the resource.
    title: submitted at
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:dateSubmitted
    alias: submittedAt
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: datetime
    required: true
    multivalued: false
  preferredPeriod:
    name: preferredPeriod
    description: The time interval preferred for a planned activity.
    title: preferred period
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:preferredPeriod
    alias: preferredPeriod
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: Interval
    required: false
    multivalued: false
  applicationMotivation:
    name: applicationMotivation
    description: Why the requested services support this project; distinct from the
      general project summary.
    title: application motivation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:applicationMotivation
    alias: applicationMotivation
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: string
    required: false
    multivalued: false
  status:
    name: status
    description: The current operational or administrative state of the resource.
    title: status
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:status
    alias: status
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    - UserAccount
    - Agreement
    - AccessProvision
    range: Concept
    required: false
    multivalued: false
  parentRequest:
    name: parentRequest
    description: The request of which this request forms a part.
    title: parent request
    from_schema: https://w3id.org/ramo/
    broad_mappings:
    - dct:isPartOf
    rank: 1000
    slot_uri: ramo:parentRequest
    alias: parentRequest
    owner: AccessRequest
    domain_of:
    - AccessRequest
    inverse: subRequest
    range: AccessRequest
    required: false
    multivalued: false
  subRequest:
    name: subRequest
    description: A subsidiary request forming part of this request.
    title: subrequest
    from_schema: https://w3id.org/ramo/
    broad_mappings:
    - dct:hasPart
    rank: 1000
    slot_uri: ramo:subRequest
    alias: subRequest
    owner: AccessRequest
    domain_of:
    - AccessRequest
    inverse: parentRequest
    range: AccessRequest
    required: false
    multivalued: true
  provider:
    name: provider
    description: An organisation providing the resource or access concerned.
    title: provider
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:provider
    alias: provider
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - AccessProvision
    range: Provider
    required: true
    multivalued: true
  createdAt:
    name: createdAt
    description: Date of creation of the resource.
    title: created at
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:created
    alias: createdAt
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: datetime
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
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - Revision
    range: datetime
    required: false
    multivalued: false
  modifiedBy:
    name: modifiedBy
    description: Account responsible for the recorded modification.
    title: modified by
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:modifiedBy
    alias: modifiedBy
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - Revision
    range: UserAccount
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    description: A recorded revision from which an earlier state of the resource can
      be retrieved or reconstructed.
    title: revision history
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:revisionHistory
    alias: revisionHistory
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - Quotation
    - Agreement
    range: Revision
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
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - AccessEvaluation
    range: Message
    required: false
    multivalued: true
  attachment:
    name: attachment
    description: File attached to this record.
    title: attachment
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:attachment
    alias: attachment
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - UserProfile
    - AccessEvaluation
    - Message
    range: File
    required: false
    multivalued: true
  qualificationDocument:
    name: qualificationDocument
    description: Reusable file documenting qualification or authorisation.
    title: qualification document
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:qualificationDocument
    alias: qualificationDocument
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - UserProfile
    - Agreement
    range: File
    required: false
    multivalued: true
  agreement:
    name: agreement
    description: Agreement associated with this record; the agreement identifies its
      coverage.
    title: agreement
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:agreement
    alias: agreement
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: Agreement
    required: false
    multivalued: true
  proofOfDelivery:
    name: proofOfDelivery
    description: A file documenting delivery of the resource or performance of the
      activity.
    title: proof of delivery
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:proofOfDelivery
    alias: proofOfDelivery
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: File
    required: false
    multivalued: true
  costComponent:
    name: costComponent
    description: A separately identified charge associated with the resource or activity.
    title: cost component
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:costComponent
    alias: costComponent
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: CostComponent
    required: false
    multivalued: true
  fundingRequested:
    name: fundingRequested
    description: Whether financial support is requested.
    title: funding requested
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundingRequested
    alias: fundingRequested
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    range: boolean
    required: false
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    description: A source of financial support preferred by the applicant.
    title: preferred funding source
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:preferredFundingSource
    alias: preferredFundingSource
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    range: FundingSource
    required: false
    multivalued: true
  assignedFundingSource:
    name: assignedFundingSource
    description: Funding source selected for consideration by the receiving infrastructure,
      not an award.
    title: assigned funding source
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:assignedFundingSource
    alias: assignedFundingSource
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    range: FundingSource
    required: false
    multivalued: true
  fundingFallback:
    name: fundingFallback
    description: The applicant's stated preference if funding is refused; it does
      not itself trigger a workflow.
    title: funding fallback
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundingFallback
    alias: fundingFallback
    owner: AccessRequest
    domain_of:
    - AccessRequest
    - RequestedItem
    range: Concept
    required: false
    multivalued: false
  accessChannel:
    name: accessChannel
    description: Channel via which the request was received.
    title: accessChannel
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:accessChannel
    alias: accessChannel
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: AccessChannel
    required: false
    multivalued: false
  quotation:
    name: quotation
    description: A quotation setting out the proposed terms or price.
    title: quotation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:quotation
    alias: quotation
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: Quotation
    required: false
    multivalued: true
  invoice:
    name: invoice
    description: An invoice associated with the resource or transaction.
    title: invoice
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:invoice
    alias: invoice
    owner: AccessRequest
    domain_of:
    - AccessRequest
    range: Invoice
    required: false
    multivalued: true
class_uri: ramo:AccessRequest

```
</details>