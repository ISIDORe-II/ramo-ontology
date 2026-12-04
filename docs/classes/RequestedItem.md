

# Class: Requested item (RequestedItem) 


_A line in an access request identifying one requested resource._





URI: [ramo:RequestedItem](https://w3id.org/ramo/RequestedItem)






```mermaid
 classDiagram
    class RequestedItem
    click RequestedItem href "../RequestedItem"
      Thing <|-- RequestedItem
        click Thing href "../Thing"
      
      RequestedItem : agreement
        
          
    
    
    RequestedItem --> "*" Agreement : agreement
    click Agreement href "../Agreement"

        
      RequestedItem : amountPayable
        
      RequestedItem : assignedFundingSource
        
          
    
    
    RequestedItem --> "*" FundingSource : assignedFundingSource
    click FundingSource href "../FundingSource"

        
      RequestedItem : assignedProvider
        
          
    
    
    RequestedItem --> "*" Provider : assignedProvider
    click Provider href "../Provider"

        
      RequestedItem : costComponent
        
          
    
    
    RequestedItem --> "*" CostComponent : costComponent
    click CostComponent href "../CostComponent"

        
      RequestedItem : currency
        
      RequestedItem : estimatedCost
        
      RequestedItem : finalCost
        
      RequestedItem : fundedAmount
        
      RequestedItem : fundingFallback
        
          
    
    
    RequestedItem --> "0..1" Concept : fundingFallback
    click Concept href "../Concept"

        
      RequestedItem : fundingRequested
        
      RequestedItem : offerDescriptionAtSubmission
        
      RequestedItem : offerVersionAtSubmission
        
      RequestedItem : preferredFundingSource
        
          
    
    
    RequestedItem --> "*" FundingSource : preferredFundingSource
    click FundingSource href "../FundingSource"

        
      RequestedItem : proofOfDelivery
        
          
    
    
    RequestedItem --> "*" File : proofOfDelivery
    click File href "../File"

        
      RequestedItem : quantity
        
      RequestedItem : requestedResource
        
      RequestedItem : requestSpecificRequirement
        
          
    
    
    RequestedItem --> "*" InformationRequirement : requestSpecificRequirement
    click InformationRequirement href "../InformationRequirement"

        
      RequestedItem : specificNeed
        
      RequestedItem : status
        
          
    
    
    RequestedItem --> "*" Concept : status
    click Concept href "../Concept"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **RequestedItem**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [requestedResource](../slots/requestedResource.md) | 1 <br/> [ExternalIri](../types/ExternalIri.md) | IRI of the resource requested | direct |
| [preferredFundingSource](../slots/preferredFundingSource.md) | * <br/> [FundingSource](../classes/FundingSource.md) | A source of financial support preferred by the applicant | direct |
| [assignedProvider](../slots/assignedProvider.md) | * <br/> [Provider](../classes/Provider.md) | Provider assigned to deliver this requested item | direct |
| [status](../slots/status.md) | * <br/> [Concept](../classes/Concept.md) | The current operational or administrative state of the resource | direct |
| [estimatedCost](../slots/estimatedCost.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Estimated cost of the whole requested line, including quantity, before fundin... | direct |
| [finalCost](../slots/finalCost.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Agreed cost of the whole requested line before applying any funding | direct |
| [quantity](../slots/quantity.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Number of units requested, using the unit defined for the offer | direct |
| [offerVersionAtSubmission](../slots/offerVersionAtSubmission.md) | 0..1 <br/> [ExternalIri](../types/ExternalIri.md) | Immutable reference to the complete offer description that applied when the r... | direct |
| [fundingRequested](../slots/fundingRequested.md) | 0..1 <br/> [Boolean](../types/Boolean.md) | Whether financial support is requested | direct |
| [assignedFundingSource](../slots/assignedFundingSource.md) | * <br/> [FundingSource](../classes/FundingSource.md) | Funding source selected for consideration by the receiving infrastructure, no... | direct |
| [agreement](../slots/agreement.md) | * <br/> [Agreement](../classes/Agreement.md) | Agreement associated with this record; the agreement identifies its coverage | direct |
| [proofOfDelivery](../slots/proofOfDelivery.md) | * <br/> [File](../classes/File.md) | A file documenting delivery of the resource or performance of the activity | direct |
| [fundingFallback](../slots/fundingFallback.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The applicant's stated preference if funding is refused; it does not itself t... | direct |
| [costComponent](../slots/costComponent.md) | * <br/> [CostComponent](../classes/CostComponent.md) | A separately identified charge associated with the resource or activity | direct |
| [fundedAmount](../slots/fundedAmount.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Amount of agreed funding applied to the whole line, in the same currency as t... | direct |
| [amountPayable](../slots/amountPayable.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Amount the user is expected to pay for the line after funding, where recorded | direct |
| [currency](../slots/currency.md) | 0..1 <br/> [String](../types/String.md) | The three-letter currency code used to identify a currency, as defined by ISO... | direct |
| [specificNeed](../slots/specificNeed.md) | * <br/> [String](../types/String.md) | A need or adaptation expressed for the resource or activity concerned | direct |
| [requestSpecificRequirement](../slots/requestSpecificRequirement.md) | * <br/> [InformationRequirement](../classes/InformationRequirement.md) | A structured information requirement for this requested item | direct |
| [offerDescriptionAtSubmission](../slots/offerDescriptionAtSubmission.md) | 0..1 <br/> [String](../types/String.md) | Complete description of the offer as submitted, held with the request | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [requestedItem](../slots/requestedItem.md) | range | [RequestedItem](../classes/RequestedItem.md) |
| [Quotation](../classes/Quotation.md) | [requestedItem](../slots/requestedItem.md) | range | [RequestedItem](../classes/RequestedItem.md) |
| [AccessProvision](../classes/AccessProvision.md) | [fulfilledItem](../slots/fulfilledItem.md) | range | [RequestedItem](../classes/RequestedItem.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:RequestedItem |
| native | ramo:RequestedItem |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: RequestedItem
description: A line in an access request identifying one requested resource.
title: Requested item
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- requestedResource
- preferredFundingSource
- assignedProvider
- status
- estimatedCost
- finalCost
- quantity
- offerVersionAtSubmission
- fundingRequested
- assignedFundingSource
- agreement
- proofOfDelivery
- fundingFallback
- costComponent
- fundedAmount
- amountPayable
- currency
- specificNeed
- requestSpecificRequirement
- offerDescriptionAtSubmission
slot_usage:
  requestedResource:
    name: requestedResource
    range: externalIri
    required: true
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    range: FundingSource
    required: false
    multivalued: true
  assignedProvider:
    name: assignedProvider
    range: Provider
    required: false
    multivalued: true
  status:
    name: status
    range: Concept
    required: false
    multivalued: true
  estimatedCost:
    name: estimatedCost
    range: decimal
    required: false
    multivalued: false
  finalCost:
    name: finalCost
    range: decimal
    required: false
    multivalued: false
  quantity:
    name: quantity
    range: decimal
    required: false
    multivalued: false
  offerVersionAtSubmission:
    name: offerVersionAtSubmission
    range: externalIri
    required: false
    multivalued: false
  fundingRequested:
    name: fundingRequested
    range: boolean
    required: false
    multivalued: false
  assignedFundingSource:
    name: assignedFundingSource
    range: FundingSource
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
  fundingFallback:
    name: fundingFallback
    range: Concept
    required: false
    multivalued: false
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  fundedAmount:
    name: fundedAmount
    range: decimal
    required: false
    multivalued: false
  amountPayable:
    name: amountPayable
    range: decimal
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  specificNeed:
    name: specificNeed
    range: string
    required: false
    multivalued: true
  requestSpecificRequirement:
    name: requestSpecificRequirement
    range: InformationRequirement
    required: false
    multivalued: true
  offerDescriptionAtSubmission:
    name: offerDescriptionAtSubmission
    range: string
    required: false
    multivalued: false
class_uri: ramo:RequestedItem

```
</details>

### Induced

<details>
```yaml
name: RequestedItem
description: A line in an access request identifying one requested resource.
title: Requested item
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  requestedResource:
    name: requestedResource
    range: externalIri
    required: true
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    range: FundingSource
    required: false
    multivalued: true
  assignedProvider:
    name: assignedProvider
    range: Provider
    required: false
    multivalued: true
  status:
    name: status
    range: Concept
    required: false
    multivalued: true
  estimatedCost:
    name: estimatedCost
    range: decimal
    required: false
    multivalued: false
  finalCost:
    name: finalCost
    range: decimal
    required: false
    multivalued: false
  quantity:
    name: quantity
    range: decimal
    required: false
    multivalued: false
  offerVersionAtSubmission:
    name: offerVersionAtSubmission
    range: externalIri
    required: false
    multivalued: false
  fundingRequested:
    name: fundingRequested
    range: boolean
    required: false
    multivalued: false
  assignedFundingSource:
    name: assignedFundingSource
    range: FundingSource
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
  fundingFallback:
    name: fundingFallback
    range: Concept
    required: false
    multivalued: false
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  fundedAmount:
    name: fundedAmount
    range: decimal
    required: false
    multivalued: false
  amountPayable:
    name: amountPayable
    range: decimal
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  specificNeed:
    name: specificNeed
    range: string
    required: false
    multivalued: true
  requestSpecificRequirement:
    name: requestSpecificRequirement
    range: InformationRequirement
    required: false
    multivalued: true
  offerDescriptionAtSubmission:
    name: offerDescriptionAtSubmission
    range: string
    required: false
    multivalued: false
attributes:
  requestedResource:
    name: requestedResource
    description: IRI of the resource requested.
    title: Requested resource IRI
    from_schema: https://w3id.org/ramo/
    broad_mappings:
    - dct:references
    rank: 1000
    slot_uri: ramo:requestedResource
    alias: requestedResource
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: externalIri
    required: true
    multivalued: false
  preferredFundingSource:
    name: preferredFundingSource
    description: A source of financial support preferred by the applicant.
    title: preferred funding source
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:preferredFundingSource
    alias: preferredFundingSource
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    range: FundingSource
    required: false
    multivalued: true
  assignedProvider:
    name: assignedProvider
    description: Provider assigned to deliver this requested item.
    title: assigned provider
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:assignedProvider
    alias: assignedProvider
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: Provider
    required: false
    multivalued: true
  status:
    name: status
    description: The current operational or administrative state of the resource.
    title: status
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:status
    alias: status
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    - UserAccount
    - Agreement
    - AccessProvision
    range: Concept
    required: false
    multivalued: true
  estimatedCost:
    name: estimatedCost
    description: Estimated cost of the whole requested line, including quantity, before
      funding is applied.
    title: estimated cost
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:estimatedCost
    alias: estimatedCost
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: decimal
    required: false
    multivalued: false
  finalCost:
    name: finalCost
    description: Agreed cost of the whole requested line before applying any funding.
      Not the amount already paid.
    title: final cost
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:finalCost
    alias: finalCost
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: decimal
    required: false
    multivalued: false
  quantity:
    name: quantity
    description: Number of units requested, using the unit defined for the offer.
    title: quantity
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:quantity
    alias: quantity
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: decimal
    required: false
    multivalued: false
  offerVersionAtSubmission:
    name: offerVersionAtSubmission
    description: Immutable reference to the complete offer description that applied
      when the request was submitted.
    title: offer version at submission
    from_schema: https://w3id.org/ramo/
    broad_mappings:
    - dct:references
    rank: 1000
    slot_uri: ramo:offerVersionAtSubmission
    alias: offerVersionAtSubmission
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: externalIri
    required: false
    multivalued: false
  fundingRequested:
    name: fundingRequested
    description: Whether financial support is requested.
    title: funding requested
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundingRequested
    alias: fundingRequested
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    range: boolean
    required: false
    multivalued: false
  assignedFundingSource:
    name: assignedFundingSource
    description: Funding source selected for consideration by the receiving infrastructure,
      not an award.
    title: assigned funding source
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:assignedFundingSource
    alias: assignedFundingSource
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    range: FundingSource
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
    owner: RequestedItem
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
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: File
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
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    range: Concept
    required: false
    multivalued: false
  costComponent:
    name: costComponent
    description: A separately identified charge associated with the resource or activity.
    title: cost component
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:costComponent
    alias: costComponent
    owner: RequestedItem
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: CostComponent
    required: false
    multivalued: true
  fundedAmount:
    name: fundedAmount
    description: Amount of agreed funding applied to the whole line, in the same currency
      as the final cost.
    title: funded amount
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fundedAmount
    alias: fundedAmount
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: decimal
    required: false
    multivalued: false
  amountPayable:
    name: amountPayable
    description: Amount the user is expected to pay for the line after funding, where
      recorded. Not the amount already paid.
    title: amount payable
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:amountPayable
    alias: amountPayable
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: decimal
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
    owner: RequestedItem
    domain_of:
    - RequestedItem
    - FundingDecision
    - Quotation
    - CostComponent
    - Invoice
    range: string
    required: false
    multivalued: false
  specificNeed:
    name: specificNeed
    description: A need or adaptation expressed for the resource or activity concerned.
    title: specific need
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:specificNeed
    alias: specificNeed
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: string
    required: false
    multivalued: true
  requestSpecificRequirement:
    name: requestSpecificRequirement
    description: A structured information requirement for this requested item.
    title: request-specific requirement
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:requestSpecificRequirement
    alias: requestSpecificRequirement
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: InformationRequirement
    required: false
    multivalued: true
  offerDescriptionAtSubmission:
    name: offerDescriptionAtSubmission
    description: Complete description of the offer as submitted, held with the request.
    title: offer description at submission
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:offerDescriptionAtSubmission
    alias: offerDescriptionAtSubmission
    owner: RequestedItem
    domain_of:
    - RequestedItem
    range: string
    required: false
    multivalued: false
class_uri: ramo:RequestedItem

```
</details>