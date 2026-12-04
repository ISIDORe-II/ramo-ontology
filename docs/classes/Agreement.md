

# Class: Agreement (Agreement) 


_An agreement between parties concerning one or more specified objects or activities._





URI: [ramo:Agreement](https://w3id.org/ramo/Agreement)






```mermaid
 classDiagram
    class Agreement
    click Agreement href "../Agreement"
      Thing <|-- Agreement
        click Thing href "../Thing"
      
      Agreement : agreementDocument
        
          
    
    
    Agreement --> "*" File : agreementDocument
    click File href "../File"

        
      Agreement : agreementPeriod
        
          
    
    
    Agreement --> "0..1" Interval : agreementPeriod
    click Interval href "../Interval"

        
      Agreement : agreementType
        
          
    
    
    Agreement --> "0..1" Concept : agreementType
    click Concept href "../Concept"

        
      Agreement : contactPerson
        
          
    
    
    Agreement --> "*" Person : contactPerson
    click Person href "../Person"

        
      Agreement : coveredRecord
        
          
    
    
    Agreement --> "*" Thing : coveredRecord
    click Thing href "../Thing"

        
      Agreement : effectiveDate
        
      Agreement : otherCoveredObject
        
      Agreement : qualificationDocument
        
          
    
    
    Agreement --> "*" File : qualificationDocument
    click File href "../File"

        
      Agreement : receivingParty
        
          
    
    
    Agreement --> "0..1" Agent : receivingParty
    click Agent href "../Agent"

        
      Agreement : revisionHistory
        
          
    
    
    Agreement --> "*" Revision : revisionHistory
    click Revision href "../Revision"

        
      Agreement : status
        
          
    
    
    Agreement --> "0..1" Concept : status
    click Concept href "../Concept"

        
      Agreement : supplyingParty
        
          
    
    
    Agreement --> "0..1" Agent : supplyingParty
    click Agent href "../Agent"

        
      Agreement : templateUsed
        
          
    
    
    Agreement --> "0..1" File : templateUsed
    click File href "../File"

        
      Agreement : version
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **Agreement**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [agreementType](../slots/agreementType.md) | 0..1 <br/> [Concept](../classes/Concept.md) | Kind of agreement, such as a service agreement or material transfer agreement | direct |
| [agreementDocument](../slots/agreementDocument.md) | * <br/> [File](../classes/File.md) | A file containing the agreement | direct |
| [supplyingParty](../slots/supplyingParty.md) | 0..1 <br/> [Agent](../classes/Agent.md) | Contracting party supplying what the agreement covers | direct |
| [receivingParty](../slots/receivingParty.md) | 0..1 <br/> [Agent](../classes/Agent.md) | Contracting party receiving what the agreement covers | direct |
| [contactPerson](../slots/contactPerson.md) | * <br/> [Person](../classes/Person.md) | Person to contact about the matter described | direct |
| [coveredRecord](../slots/coveredRecord.md) | * <br/> [Thing](../classes/Thing.md) | Link the items or provisions actually covered, or the whole request if it all... | direct |
| [otherCoveredObject](../slots/otherCoveredObject.md) | * <br/> [String](../types/String.md) | Name, description or external reference for an object covered by the agreemen... | direct |
| [qualificationDocument](../slots/qualificationDocument.md) | * <br/> [File](../classes/File.md) | Reusable file documenting qualification or authorisation | direct |
| [templateUsed](../slots/templateUsed.md) | 0..1 <br/> [File](../classes/File.md) | The exact version used to generate the document | direct |
| [status](../slots/status.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The current operational or administrative state of the resource | direct |
| [effectiveDate](../slots/effectiveDate.md) | 0..1 <br/> [Date](../types/Date.md) | Date on which the resource takes effect | direct |
| [agreementPeriod](../slots/agreementPeriod.md) | 0..1 <br/> [Interval](../classes/Interval.md) | Interval during which the agreement applies, if known | direct |
| [version](../slots/version.md) | 0..1 <br/> [String](../types/String.md) | The version indicator (name or identifier) of a resource | direct |
| [revisionHistory](../slots/revisionHistory.md) | * <br/> [Revision](../classes/Revision.md) | A recorded revision from which an earlier state of the resource can be retrie... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [agreement](../slots/agreement.md) | range | [Agreement](../classes/Agreement.md) |
| [RequestedItem](../classes/RequestedItem.md) | [agreement](../slots/agreement.md) | range | [Agreement](../classes/Agreement.md) |
| [AccessProvision](../classes/AccessProvision.md) | [agreement](../slots/agreement.md) | range | [Agreement](../classes/Agreement.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:Agreement |
| native | ramo:Agreement |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Agreement
description: An agreement between parties concerning one or more specified objects
  or activities.
title: Agreement
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- agreementType
- agreementDocument
- supplyingParty
- receivingParty
- contactPerson
- coveredRecord
- otherCoveredObject
- qualificationDocument
- templateUsed
- status
- effectiveDate
- agreementPeriod
- version
- revisionHistory
slot_usage:
  agreementType:
    name: agreementType
    range: Concept
    required: false
    multivalued: false
  agreementDocument:
    name: agreementDocument
    range: File
    required: false
    multivalued: true
  supplyingParty:
    name: supplyingParty
    range: Agent
    required: false
    multivalued: false
  receivingParty:
    name: receivingParty
    range: Agent
    required: false
    multivalued: false
  contactPerson:
    name: contactPerson
    range: Person
    required: false
    multivalued: true
  coveredRecord:
    name: coveredRecord
    range: Thing
    required: false
    multivalued: true
  otherCoveredObject:
    name: otherCoveredObject
    range: string
    required: false
    multivalued: true
  qualificationDocument:
    name: qualificationDocument
    range: File
    required: false
    multivalued: true
  templateUsed:
    name: templateUsed
    range: File
    required: false
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  effectiveDate:
    name: effectiveDate
    range: date
    required: false
    multivalued: false
  agreementPeriod:
    name: agreementPeriod
    range: Interval
    required: false
    multivalued: false
  version:
    name: version
    range: string
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
class_uri: ramo:Agreement

```
</details>

### Induced

<details>
```yaml
name: Agreement
description: An agreement between parties concerning one or more specified objects
  or activities.
title: Agreement
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  agreementType:
    name: agreementType
    range: Concept
    required: false
    multivalued: false
  agreementDocument:
    name: agreementDocument
    range: File
    required: false
    multivalued: true
  supplyingParty:
    name: supplyingParty
    range: Agent
    required: false
    multivalued: false
  receivingParty:
    name: receivingParty
    range: Agent
    required: false
    multivalued: false
  contactPerson:
    name: contactPerson
    range: Person
    required: false
    multivalued: true
  coveredRecord:
    name: coveredRecord
    range: Thing
    required: false
    multivalued: true
  otherCoveredObject:
    name: otherCoveredObject
    range: string
    required: false
    multivalued: true
  qualificationDocument:
    name: qualificationDocument
    range: File
    required: false
    multivalued: true
  templateUsed:
    name: templateUsed
    range: File
    required: false
    multivalued: false
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  effectiveDate:
    name: effectiveDate
    range: date
    required: false
    multivalued: false
  agreementPeriod:
    name: agreementPeriod
    range: Interval
    required: false
    multivalued: false
  version:
    name: version
    range: string
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
attributes:
  agreementType:
    name: agreementType
    description: Kind of agreement, such as a service agreement or material transfer
      agreement.
    title: agreement type
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:agreementType
    alias: agreementType
    owner: Agreement
    domain_of:
    - Agreement
    range: Concept
    required: false
    multivalued: false
  agreementDocument:
    name: agreementDocument
    description: A file containing the agreement.
    title: document
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:agreementDocument
    alias: agreementDocument
    owner: Agreement
    domain_of:
    - Agreement
    range: File
    required: false
    multivalued: true
  supplyingParty:
    name: supplyingParty
    description: Contracting party supplying what the agreement covers. This can be
      the user rather than the catalogue provider.
    title: supplying party
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:supplyingParty
    alias: supplyingParty
    owner: Agreement
    domain_of:
    - Agreement
    range: Agent
    required: false
    multivalued: false
  receivingParty:
    name: receivingParty
    description: Contracting party receiving what the agreement covers.
    title: receiving party
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:receivingParty
    alias: receivingParty
    owner: Agreement
    domain_of:
    - Agreement
    range: Agent
    required: false
    multivalued: false
  contactPerson:
    name: contactPerson
    description: Person to contact about the matter described.
    title: contact person
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:contactPerson
    alias: contactPerson
    owner: Agreement
    domain_of:
    - Agreement
    range: Person
    required: false
    multivalued: true
  coveredRecord:
    name: coveredRecord
    description: Link the items or provisions actually covered, or the whole request
      if it all applies. Items and provisions can show that link in reverse; it need
      not be entered twice.
    title: covered records
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:coveredRecord
    alias: coveredRecord
    owner: Agreement
    domain_of:
    - Agreement
    range: Thing
    required: false
    multivalued: true
  otherCoveredObject:
    name: otherCoveredObject
    description: Name, description or external reference for an object covered by
      the agreement but not linked as a record.
    title: other covered object
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:otherCoveredObject
    alias: otherCoveredObject
    owner: Agreement
    domain_of:
    - Agreement
    range: string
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
    owner: Agreement
    domain_of:
    - AccessRequest
    - UserProfile
    - Agreement
    range: File
    required: false
    multivalued: true
  templateUsed:
    name: templateUsed
    description: The exact version used to generate the document. A local default
      can be changed. The template is not the agreement file.
    title: template used
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:templateUsed
    alias: templateUsed
    owner: Agreement
    domain_of:
    - Agreement
    range: File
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
    owner: Agreement
    domain_of:
    - AccessRequest
    - RequestedItem
    - UserAccount
    - Agreement
    - AccessProvision
    range: Concept
    required: false
    multivalued: false
  effectiveDate:
    name: effectiveDate
    description: Date on which the resource takes effect.
    title: effective date
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:effectiveDate
    alias: effectiveDate
    owner: Agreement
    domain_of:
    - Agreement
    range: date
    required: false
    multivalued: false
  agreementPeriod:
    name: agreementPeriod
    description: Interval during which the agreement applies, if known.
    title: agreement period
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:agreementPeriod
    alias: agreementPeriod
    owner: Agreement
    domain_of:
    - Agreement
    range: Interval
    required: false
    multivalued: false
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
    owner: Agreement
    domain_of:
    - Revision
    - Quotation
    - Agreement
    range: string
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
    owner: Agreement
    domain_of:
    - AccessRequest
    - Quotation
    - Agreement
    range: Revision
    required: false
    multivalued: true
class_uri: ramo:Agreement

```
</details>