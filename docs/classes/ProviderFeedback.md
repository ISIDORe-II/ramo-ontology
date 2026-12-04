

# Class: Provider feedback (ProviderFeedback) 


_Feedback supplied by a provider about access it delivered._





URI: [ramo:ProviderFeedback](https://w3id.org/ramo/ProviderFeedback)






```mermaid
 classDiagram
    class ProviderFeedback
    click ProviderFeedback href "../ProviderFeedback"
      Thing <|-- ProviderFeedback
        click Thing href "../Thing"
      
      ProviderFeedback : body
        
      ProviderFeedback : recordedAt
        
      ProviderFeedback : reviewAuthor
        
          
    
    
    ProviderFeedback --> "0..1" UserAccount : reviewAuthor
    click UserAccount href "../UserAccount"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **ProviderFeedback**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [reviewAuthor](../slots/reviewAuthor.md) | 0..1 <br/> [UserAccount](../classes/UserAccount.md) | Account that provided the feedback | direct |
| [recordedAt](../slots/recordedAt.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | Date and time at which the information was recorded | direct |
| [body](../slots/body.md) | 0..1 <br/> [String](../types/String.md) | Textual content of the communication or feedback | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessProvision](../classes/AccessProvision.md) | [providerFeedback](../slots/providerFeedback.md) | range | [ProviderFeedback](../classes/ProviderFeedback.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:ProviderFeedback |
| native | ramo:ProviderFeedback |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ProviderFeedback
description: Feedback supplied by a provider about access it delivered.
title: Provider feedback
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- reviewAuthor
- recordedAt
- body
slot_usage:
  reviewAuthor:
    name: reviewAuthor
    range: UserAccount
    required: false
    multivalued: false
  recordedAt:
    name: recordedAt
    range: datetime
    required: false
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
class_uri: ramo:ProviderFeedback

```
</details>

### Induced

<details>
```yaml
name: ProviderFeedback
description: Feedback supplied by a provider about access it delivered.
title: Provider feedback
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  reviewAuthor:
    name: reviewAuthor
    range: UserAccount
    required: false
    multivalued: false
  recordedAt:
    name: recordedAt
    range: datetime
    required: false
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
attributes:
  reviewAuthor:
    name: reviewAuthor
    description: Account that provided the feedback.
    title: review author
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:reviewAuthor
    alias: reviewAuthor
    owner: ProviderFeedback
    domain_of:
    - UserFeedback
    - ProviderFeedback
    range: UserAccount
    required: false
    multivalued: false
  recordedAt:
    name: recordedAt
    description: Date and time at which the information was recorded.
    title: recorded at
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:recordedAt
    alias: recordedAt
    owner: ProviderFeedback
    domain_of:
    - AccessDecision
    - ProviderFeedback
    range: datetime
    required: false
    multivalued: false
  body:
    name: body
    description: Textual content of the communication or feedback.
    title: body
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:body
    alias: body
    owner: ProviderFeedback
    domain_of:
    - Message
    - UserFeedback
    - ProviderFeedback
    range: string
    required: false
    multivalued: false
class_uri: ramo:ProviderFeedback

```
</details>