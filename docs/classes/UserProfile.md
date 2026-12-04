

# Class: User profile (UserProfile) 


_Supplementary information associated with an account, distinct from the identity of its holder._





URI: [ramo:UserProfile](https://w3id.org/ramo/UserProfile)






```mermaid
 classDiagram
    class UserProfile
    click UserProfile href "../UserProfile"
      Thing <|-- UserProfile
        click Thing href "../Thing"
      
      UserProfile : attachment
        
          
    
    
    UserProfile --> "*" File : attachment
    click File href "../File"

        
      UserProfile : qualificationDocument
        
          
    
    
    UserProfile --> "*" File : qualificationDocument
    click File href "../File"

        
      UserProfile : researcherStatus
        
          
    
    
    UserProfile --> "0..1" Concept : researcherStatus
    click Concept href "../Concept"

        
      UserProfile : scientificBackground
        
          
    
    
    UserProfile --> "*" Concept : scientificBackground
    click Concept href "../Concept"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **UserProfile**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [attachment](../slots/attachment.md) | * <br/> [File](../classes/File.md) | File attached to this record | direct |
| [qualificationDocument](../slots/qualificationDocument.md) | * <br/> [File](../classes/File.md) | Reusable file documenting qualification or authorisation | direct |
| [researcherStatus](../slots/researcherStatus.md) | 0..1 <br/> [Concept](../classes/Concept.md) | Career or researcher category, when needed to assess or report access | direct |
| [scientificBackground](../slots/scientificBackground.md) | * <br/> [Concept](../classes/Concept.md) | Relevant areas of background or expertise where needed; does not duplicate ba... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [UserAccount](../classes/UserAccount.md) | [userProfile](../slots/userProfile.md) | range | [UserProfile](../classes/UserProfile.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:UserProfile |
| native | ramo:UserProfile |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: UserProfile
description: Supplementary information associated with an account, distinct from the
  identity of its holder.
title: User profile
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- attachment
- qualificationDocument
- researcherStatus
- scientificBackground
slot_usage:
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
  researcherStatus:
    name: researcherStatus
    range: Concept
    required: false
    multivalued: false
  scientificBackground:
    name: scientificBackground
    range: Concept
    required: false
    multivalued: true
class_uri: ramo:UserProfile

```
</details>

### Induced

<details>
```yaml
name: UserProfile
description: Supplementary information associated with an account, distinct from the
  identity of its holder.
title: User profile
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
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
  researcherStatus:
    name: researcherStatus
    range: Concept
    required: false
    multivalued: false
  scientificBackground:
    name: scientificBackground
    range: Concept
    required: false
    multivalued: true
attributes:
  attachment:
    name: attachment
    description: File attached to this record.
    title: attachment
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:attachment
    alias: attachment
    owner: UserProfile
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
    owner: UserProfile
    domain_of:
    - AccessRequest
    - UserProfile
    - Agreement
    range: File
    required: false
    multivalued: true
  researcherStatus:
    name: researcherStatus
    description: Career or researcher category, when needed to assess or report access.
    title: researcher status
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:researcherStatus
    alias: researcherStatus
    owner: UserProfile
    domain_of:
    - UserProfile
    range: Concept
    required: false
    multivalued: false
  scientificBackground:
    name: scientificBackground
    description: Relevant areas of background or expertise where needed; does not
      duplicate basic identity.
    title: scientific background
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:scientificBackground
    alias: scientificBackground
    owner: UserProfile
    domain_of:
    - UserProfile
    range: Concept
    required: false
    multivalued: true
class_uri: ramo:UserProfile

```
</details>