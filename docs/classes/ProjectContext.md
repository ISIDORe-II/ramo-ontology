

# Class: Project context (ProjectContext) 


_Information about a project that explains the purpose of a request._





URI: [ramo:ProjectContext](https://w3id.org/ramo/ProjectContext)






```mermaid
 classDiagram
    class ProjectContext
    click ProjectContext href "../ProjectContext"
      Thing <|-- ProjectContext
        click Thing href "../Thing"
      
      ProjectContext : alternateName
        
          
    
    
    ProjectContext --> "*" AlternateName : alternateName
    click AlternateName href "../AlternateName"

        
      ProjectContext : description
        
      ProjectContext : intendedUse
        
          
    
    
    ProjectContext --> "*" Concept : intendedUse
    click Concept href "../Concept"

        
      ProjectContext : intendedUseDetails
        
      ProjectContext : iri
        
      ProjectContext : participatingOrganisation
        
          
    
    
    ProjectContext --> "*" Organization : participatingOrganisation
    click Organization href "../Organization"

        
      ProjectContext : projectFunding
        
          
    
    
    ProjectContext --> "*" FundingSource : projectFunding
    click FundingSource href "../FundingSource"

        
      ProjectContext : projectLead
        
          
    
    
    ProjectContext --> "0..1" Person : projectLead
    click Person href "../Person"

        
      ProjectContext : projectPeriod
        
          
    
    
    ProjectContext --> "0..1" Interval : projectPeriod
    click Interval href "../Interval"

        
      ProjectContext : relatedPublication
        
          
    
    
    ProjectContext --> "*" Doi : relatedPublication
    click Doi href "../Doi"

        
      ProjectContext : title
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **ProjectContext**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 1 <br/> [String](../types/String.md) | A name given to the resource | direct |
| [description](../slots/description.md) | 1 <br/> [String](../types/String.md) | An account of the resource | direct |
| [participatingOrganisation](../slots/participatingOrganisation.md) | * <br/> [Organization](../classes/Organization.md) | Organisation responsible for, or participating in, the project | direct |
| [projectPeriod](../slots/projectPeriod.md) | 0..1 <br/> [Interval](../classes/Interval.md) | The planned or actual time interval of the project | direct |
| [projectFunding](../slots/projectFunding.md) | * <br/> [FundingSource](../classes/FundingSource.md) | A source funding the applicant's project, distinct from funding requested for... | direct |
| [relatedPublication](../slots/relatedPublication.md) | * <br/> [Doi](../classes/Doi.md) | Publication relevant to the project, referenced by DOI; not necessarily a res... | direct |
| [projectLead](../slots/projectLead.md) | 0..1 <br/> [Person](../classes/Person.md) | Person responsible for the project | direct |
| [intendedUse](../slots/intendedUse.md) | * <br/> [Concept](../classes/Concept.md) | The purpose for which access is requested, including the research or applicat... | direct |
| [intendedUseDetails](../slots/intendedUseDetails.md) | 0..1 <br/> [String](../types/String.md) | Detail to accompany a term or explain an intended use not yet in the vocabula... | direct |
| [alternateName](../slots/alternateName.md) | * <br/> [AlternateName](../classes/AlternateName.md) | Any other name under which the entity can be known | direct |
| [iri](../slots/iri.md) | * <br/> [Uri](../types/Uri.md) | International Resource Identifier (IRI) that uniquely identifies or refers to... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [projectContext](../slots/projectContext.md) | range | [ProjectContext](../classes/ProjectContext.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:ProjectContext |
| native | ramo:ProjectContext |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ProjectContext
description: Information about a project that explains the purpose of a request.
title: Project context
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- title
- description
- participatingOrganisation
- projectPeriod
- projectFunding
- relatedPublication
- projectLead
- intendedUse
- intendedUseDetails
- alternateName
- iri
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: true
    multivalued: false
  participatingOrganisation:
    name: participatingOrganisation
    range: Organization
    required: false
    multivalued: true
  projectPeriod:
    name: projectPeriod
    range: Interval
    required: false
    multivalued: false
  projectFunding:
    name: projectFunding
    range: FundingSource
    required: false
    multivalued: true
  relatedPublication:
    name: relatedPublication
    range: Doi
    required: false
    multivalued: true
  projectLead:
    name: projectLead
    range: Person
    required: false
    multivalued: false
  intendedUse:
    name: intendedUse
    range: Concept
    required: false
    multivalued: true
  intendedUseDetails:
    name: intendedUseDetails
    range: string
    required: false
    multivalued: false
  alternateName:
    name: alternateName
    range: AlternateName
    required: false
    multivalued: true
  iri:
    name: iri
    range: uri
    required: false
    multivalued: true
class_uri: ramo:ProjectContext

```
</details>

### Induced

<details>
```yaml
name: ProjectContext
description: Information about a project that explains the purpose of a request.
title: Project context
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: true
    multivalued: false
  participatingOrganisation:
    name: participatingOrganisation
    range: Organization
    required: false
    multivalued: true
  projectPeriod:
    name: projectPeriod
    range: Interval
    required: false
    multivalued: false
  projectFunding:
    name: projectFunding
    range: FundingSource
    required: false
    multivalued: true
  relatedPublication:
    name: relatedPublication
    range: Doi
    required: false
    multivalued: true
  projectLead:
    name: projectLead
    range: Person
    required: false
    multivalued: false
  intendedUse:
    name: intendedUse
    range: Concept
    required: false
    multivalued: true
  intendedUseDetails:
    name: intendedUseDetails
    range: string
    required: false
    multivalued: false
  alternateName:
    name: alternateName
    range: AlternateName
    required: false
    multivalued: true
  iri:
    name: iri
    range: uri
    required: false
    multivalued: true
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
    owner: ProjectContext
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
    owner: ProjectContext
    domain_of:
    - ProjectContext
    - Permission
    - FundingSource
    - File
    - Output
    range: string
    required: true
    multivalued: false
  participatingOrganisation:
    name: participatingOrganisation
    description: Organisation responsible for, or participating in, the project.
    title: participating organisation
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:participatingOrganisation
    alias: participatingOrganisation
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: Organization
    required: false
    multivalued: true
  projectPeriod:
    name: projectPeriod
    description: The planned or actual time interval of the project.
    title: period
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:projectPeriod
    alias: projectPeriod
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: Interval
    required: false
    multivalued: false
  projectFunding:
    name: projectFunding
    description: A source funding the applicant's project, distinct from funding requested
      for access.
    title: project funding
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:projectFunding
    alias: projectFunding
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: FundingSource
    required: false
    multivalued: true
  relatedPublication:
    name: relatedPublication
    description: Publication relevant to the project, referenced by DOI; not necessarily
      a result of this access.
    title: related publication
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:relatedPublication
    alias: relatedPublication
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: Doi
    required: false
    multivalued: true
  projectLead:
    name: projectLead
    description: Person responsible for the project.
    title: project lead
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:projectLead
    alias: projectLead
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: Person
    required: false
    multivalued: false
  intendedUse:
    name: intendedUse
    description: The purpose for which access is requested, including the research
      or application area concerned.
    title: intended use
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:intendedUse
    alias: intendedUse
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: Concept
    required: false
    multivalued: true
  intendedUseDetails:
    name: intendedUseDetails
    description: Detail to accompany a term or explain an intended use not yet in
      the vocabulary.
    title: intended-use details
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:intendedUseDetails
    alias: intendedUseDetails
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: string
    required: false
    multivalued: false
  alternateName:
    name: alternateName
    description: Any other name under which the entity can be known.
    title: alternate name
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:alternateName
    alias: alternateName
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: AlternateName
    required: false
    multivalued: true
  iri:
    name: iri
    description: International Resource Identifier (IRI) that uniquely identifies
      or refers to the resource. IRIs include URIs, and URIs include URLs.
    title: iri
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:iri
    alias: iri
    owner: ProjectContext
    domain_of:
    - ProjectContext
    range: uri
    required: false
    multivalued: true
class_uri: ramo:ProjectContext

```
</details>