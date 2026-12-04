

# Class: User feedback (UserFeedback) 


_Feedback supplied by a user about access they received._





URI: [ramo:UserFeedback](https://w3id.org/ramo/UserFeedback)






```mermaid
 classDiagram
    class UserFeedback
    click UserFeedback href "../UserFeedback"
      Thing <|-- UserFeedback
        click Thing href "../Thing"
      
      UserFeedback : body
        
      UserFeedback : feedbackTarget
        
          
    
    
    UserFeedback --> "1..*" Thing : feedbackTarget
    click Thing href "../Thing"

        
      UserFeedback : reviewAuthor
        
          
    
    
    UserFeedback --> "1" UserAccount : reviewAuthor
    click UserAccount href "../UserAccount"

        
      UserFeedback : reviewDate
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **UserFeedback**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [feedbackTarget](../slots/feedbackTarget.md) | 1..* <br/> [Thing](../classes/Thing.md) | The Access request, one or more Requested items, a Provision record, or the c... | direct |
| [reviewAuthor](../slots/reviewAuthor.md) | 1 <br/> [UserAccount](../classes/UserAccount.md) | Account that provided the feedback | direct |
| [reviewDate](../slots/reviewDate.md) | 1 <br/> [DateOrDatetime](../types/DateOrDatetime.md) | Date or date-time when the review was created | direct |
| [body](../slots/body.md) | 0..1 <br/> [String](../types/String.md) | Textual content of the communication or feedback | direct |









## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:UserFeedback |
| native | ramo:UserFeedback |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: UserFeedback
description: Feedback supplied by a user about access they received.
title: User feedback
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- feedbackTarget
- reviewAuthor
- reviewDate
- body
slot_usage:
  feedbackTarget:
    name: feedbackTarget
    range: Thing
    required: true
    multivalued: true
  reviewAuthor:
    name: reviewAuthor
    range: UserAccount
    required: true
    multivalued: false
  reviewDate:
    name: reviewDate
    range: date_or_datetime
    required: true
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
class_uri: ramo:UserFeedback

```
</details>

### Induced

<details>
```yaml
name: UserFeedback
description: Feedback supplied by a user about access they received.
title: User feedback
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  feedbackTarget:
    name: feedbackTarget
    range: Thing
    required: true
    multivalued: true
  reviewAuthor:
    name: reviewAuthor
    range: UserAccount
    required: true
    multivalued: false
  reviewDate:
    name: reviewDate
    range: date_or_datetime
    required: true
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
attributes:
  feedbackTarget:
    name: feedbackTarget
    description: The Access request, one or more Requested items, a Provision record,
      or the catalogue Product or Service that the end user reviews.
    title: feedback target
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:feedbackTarget
    alias: feedbackTarget
    owner: UserFeedback
    domain_of:
    - UserFeedback
    range: Thing
    required: true
    multivalued: true
  reviewAuthor:
    name: reviewAuthor
    description: Account that provided the feedback.
    title: review author
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:reviewAuthor
    alias: reviewAuthor
    owner: UserFeedback
    domain_of:
    - UserFeedback
    - ProviderFeedback
    range: UserAccount
    required: true
    multivalued: false
  reviewDate:
    name: reviewDate
    description: Date or date-time when the review was created.
    title: review date
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:reviewDate
    alias: reviewDate
    owner: UserFeedback
    domain_of:
    - UserFeedback
    range: date_or_datetime
    required: true
    multivalued: false
  body:
    name: body
    description: Textual content of the communication or feedback.
    title: body
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:body
    alias: body
    owner: UserFeedback
    domain_of:
    - Message
    - UserFeedback
    - ProviderFeedback
    range: string
    required: false
    multivalued: false
class_uri: ramo:UserFeedback

```
</details>