

# Class: Access provision (AccessProvision) 


_The delivery or performance of access to one or more requested resources._





URI: [ramo:AccessProvision](https://w3id.org/ramo/AccessProvision)






```mermaid
 classDiagram
    class AccessProvision
    click AccessProvision href "../AccessProvision"
      Thing <|-- AccessProvision
        click Thing href "../Thing"
      
      AccessProvision : accessRequest
        
          
    
    
    AccessProvision --> "1" AccessRequest : accessRequest
    click AccessRequest href "../AccessRequest"

        
      AccessProvision : actualCostLine
        
          
    
    
    AccessProvision --> "*" CostComponent : actualCostLine
    click CostComponent href "../CostComponent"

        
      AccessProvision : actualPeriod
        
          
    
    
    AccessProvision --> "0..1" Interval : actualPeriod
    click Interval href "../Interval"

        
      AccessProvision : agreement
        
          
    
    
    AccessProvision --> "*" Agreement : agreement
    click Agreement href "../Agreement"

        
      AccessProvision : costComponent
        
          
    
    
    AccessProvision --> "*" CostComponent : costComponent
    click CostComponent href "../CostComponent"

        
      AccessProvision : deliveredOutput
        
          
    
    
    AccessProvision --> "*" Output : deliveredOutput
    click Output href "../Output"

        
      AccessProvision : fulfilledItem
        
          
    
    
    AccessProvision --> "1..*" RequestedItem : fulfilledItem
    click RequestedItem href "../RequestedItem"

        
      AccessProvision : materialConcerned
        
          
    
    
    AccessProvision --> "*" Thing : materialConcerned
    click Thing href "../Thing"

        
      AccessProvision : materialDescription
        
      AccessProvision : proofOfDelivery
        
          
    
    
    AccessProvision --> "*" File : proofOfDelivery
    click File href "../File"

        
      AccessProvision : provider
        
          
    
    
    AccessProvision --> "1" Provider : provider
    click Provider href "../Provider"

        
      AccessProvision : providerFeedback
        
          
    
    
    AccessProvision --> "*" ProviderFeedback : providerFeedback
    click ProviderFeedback href "../ProviderFeedback"

        
      AccessProvision : resultingPublication
        
          
    
    
    AccessProvision --> "*" Doi : resultingPublication
    click Doi href "../Doi"

        
      AccessProvision : status
        
          
    
    
    AccessProvision --> "*" Concept : status
    click Concept href "../Concept"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **AccessProvision**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [accessRequest](../slots/accessRequest.md) | 1 <br/> [AccessRequest](../classes/AccessRequest.md) | Request for which the access is provided | direct |
| [fulfilledItem](../slots/fulfilledItem.md) | 1..* <br/> [RequestedItem](../classes/RequestedItem.md) | Requested item whose fulfilment is documented by this Provision record | direct |
| [provider](../slots/provider.md) | 1 <br/> [Provider](../classes/Provider.md) | An organisation providing the resource or access concerned | direct |
| [status](../slots/status.md) | * <br/> [Concept](../classes/Concept.md) | The current operational or administrative state of the resource | direct |
| [actualPeriod](../slots/actualPeriod.md) | 0..1 <br/> [Interval](../classes/Interval.md) | The interval during which the activity took place | direct |
| [deliveredOutput](../slots/deliveredOutput.md) | * <br/> [Output](../classes/Output.md) | A result actually delivered through this access, such as a report or data fil... | direct |
| [actualCostLine](../slots/actualCostLine.md) | * <br/> [CostComponent](../classes/CostComponent.md) | Final cost line for an item or Service, shipping, travel, or another stated c... | direct |
| [agreement](../slots/agreement.md) | * <br/> [Agreement](../classes/Agreement.md) | Agreement associated with this record; the agreement identifies its coverage | direct |
| [proofOfDelivery](../slots/proofOfDelivery.md) | * <br/> [File](../classes/File.md) | A file documenting delivery of the resource or performance of the activity | direct |
| [resultingPublication](../slots/resultingPublication.md) | * <br/> [Doi](../classes/Doi.md) | A DOI reference for a publication arising from the access, distinct from a pu... | direct |
| [providerFeedback](../slots/providerFeedback.md) | * <br/> [ProviderFeedback](../classes/ProviderFeedback.md) | Feedback from the provider about this provision, distinct from the requester'... | direct |
| [materialConcerned](../slots/materialConcerned.md) | * <br/> [Thing](../classes/Thing.md) | Item used, received, analysed or supplied in this particular provision where ... | direct |
| [costComponent](../slots/costComponent.md) | * <br/> [CostComponent](../classes/CostComponent.md) | A separately identified charge associated with the resource or activity | direct |
| [materialDescription](../slots/materialDescription.md) | * <br/> [String](../types/String.md) | Local name, description or reference for material used, received, analysed or... | direct |









## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:AccessProvision |
| native | ramo:AccessProvision |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AccessProvision
description: The delivery or performance of access to one or more requested resources.
title: Access provision
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- accessRequest
- fulfilledItem
- provider
- status
- actualPeriod
- deliveredOutput
- actualCostLine
- agreement
- proofOfDelivery
- resultingPublication
- providerFeedback
- materialConcerned
- costComponent
- materialDescription
slot_usage:
  accessRequest:
    name: accessRequest
    range: AccessRequest
    required: true
    multivalued: false
  fulfilledItem:
    name: fulfilledItem
    range: RequestedItem
    required: true
    multivalued: true
  provider:
    name: provider
    range: Provider
    required: true
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: true
  actualPeriod:
    name: actualPeriod
    range: Interval
    required: false
    multivalued: false
  deliveredOutput:
    name: deliveredOutput
    range: Output
    required: false
    multivalued: true
  actualCostLine:
    name: actualCostLine
    range: CostComponent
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
  resultingPublication:
    name: resultingPublication
    range: Doi
    required: false
    multivalued: true
  providerFeedback:
    name: providerFeedback
    range: ProviderFeedback
    required: false
    multivalued: true
  materialConcerned:
    name: materialConcerned
    range: Thing
    required: false
    multivalued: true
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  materialDescription:
    name: materialDescription
    range: string
    required: false
    multivalued: true
class_uri: ramo:AccessProvision

```
</details>

### Induced

<details>
```yaml
name: AccessProvision
description: The delivery or performance of access to one or more requested resources.
title: Access provision
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  accessRequest:
    name: accessRequest
    range: AccessRequest
    required: true
    multivalued: false
  fulfilledItem:
    name: fulfilledItem
    range: RequestedItem
    required: true
    multivalued: true
  provider:
    name: provider
    range: Provider
    required: true
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: true
  actualPeriod:
    name: actualPeriod
    range: Interval
    required: false
    multivalued: false
  deliveredOutput:
    name: deliveredOutput
    range: Output
    required: false
    multivalued: true
  actualCostLine:
    name: actualCostLine
    range: CostComponent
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
  resultingPublication:
    name: resultingPublication
    range: Doi
    required: false
    multivalued: true
  providerFeedback:
    name: providerFeedback
    range: ProviderFeedback
    required: false
    multivalued: true
  materialConcerned:
    name: materialConcerned
    range: Thing
    required: false
    multivalued: true
  costComponent:
    name: costComponent
    range: CostComponent
    required: false
    multivalued: true
  materialDescription:
    name: materialDescription
    range: string
    required: false
    multivalued: true
attributes:
  accessRequest:
    name: accessRequest
    description: Request for which the access is provided.
    title: access request
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:accessRequest
    alias: accessRequest
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: AccessRequest
    required: true
    multivalued: false
  fulfilledItem:
    name: fulfilledItem
    description: Requested item whose fulfilment is documented by this Provision record.
    title: fulfilled item
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:fulfilledItem
    alias: fulfilledItem
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: RequestedItem
    required: true
    multivalued: true
  provider:
    name: provider
    description: An organisation providing the resource or access concerned.
    title: provider
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:provider
    alias: provider
    owner: AccessProvision
    domain_of:
    - AccessRequest
    - AccessProvision
    range: Provider
    required: true
    multivalued: false
  status:
    name: status
    description: The current operational or administrative state of the resource.
    title: status
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:status
    alias: status
    owner: AccessProvision
    domain_of:
    - AccessRequest
    - RequestedItem
    - UserAccount
    - Agreement
    - AccessProvision
    range: Concept
    required: false
    multivalued: true
  actualPeriod:
    name: actualPeriod
    description: The interval during which the activity took place.
    title: actual period
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:actualPeriod
    alias: actualPeriod
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: Interval
    required: false
    multivalued: false
  deliveredOutput:
    name: deliveredOutput
    description: A result actually delivered through this access, such as a report
      or data file, rather than a result merely expected from the offer.
    title: delivered output
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:deliveredOutput
    alias: deliveredOutput
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: Output
    required: false
    multivalued: true
  actualCostLine:
    name: actualCostLine
    description: Final cost line for an item or Service, shipping, travel, or another
      stated component.
    title: actual cost line
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:actualCostLine
    alias: actualCostLine
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: CostComponent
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
    owner: AccessProvision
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
    owner: AccessProvision
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: File
    required: false
    multivalued: true
  resultingPublication:
    name: resultingPublication
    description: A DOI reference for a publication arising from the access, distinct
      from a publication cited as background.
    title: resulting publication
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:resultingPublication
    alias: resultingPublication
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: Doi
    required: false
    multivalued: true
  providerFeedback:
    name: providerFeedback
    description: Feedback from the provider about this provision, distinct from the
      requester's feedback.
    title: provider feedback
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:providerFeedback
    alias: providerFeedback
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: ProviderFeedback
    required: false
    multivalued: true
  materialConcerned:
    name: materialConcerned
    description: Item used, received, analysed or supplied in this particular provision
      where the generic offer could not specify it. A catalogue link is not required
      for external material.
    title: material concerned
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:materialConcerned
    alias: materialConcerned
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: Thing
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
    owner: AccessProvision
    domain_of:
    - AccessRequest
    - RequestedItem
    - AccessProvision
    range: CostComponent
    required: false
    multivalued: true
  materialDescription:
    name: materialDescription
    description: Local name, description or reference for material used, received,
      analysed or supplied during this particular provision.
    title: material description
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:materialDescription
    alias: materialDescription
    owner: AccessProvision
    domain_of:
    - AccessProvision
    range: string
    required: false
    multivalued: true
class_uri: ramo:AccessProvision

```
</details>