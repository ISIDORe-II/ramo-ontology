

# Class: Message (Message) 


_A communication intended to convey information to a recipient._





URI: [ramo:Message](https://w3id.org/ramo/Message)






```mermaid
 classDiagram
    class Message
    click Message href "../Message"
      Thing <|-- Message
        click Thing href "../Thing"
      
      Message : attachment
        
          
    
    
    Message --> "*" File : attachment
    click File href "../File"

        
      Message : body
        
      Message : recipient
        
          
    
    
    Message --> "*" UserAccount : recipient
    click UserAccount href "../UserAccount"

        
      Message : sender
        
          
    
    
    Message --> "1" UserAccount : sender
    click UserAccount href "../UserAccount"

        
      Message : sentAt
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **Message**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [sender](../slots/sender.md) | 1 <br/> [UserAccount](../classes/UserAccount.md) | Account that sent the message | direct |
| [recipient](../slots/recipient.md) | * <br/> [UserAccount](../classes/UserAccount.md) | Account to which the message is addressed | direct |
| [sentAt](../slots/sentAt.md) | 0..1 <br/> [Datetime](../types/Datetime.md) | When the message was sent | direct |
| [body](../slots/body.md) | 0..1 <br/> [String](../types/String.md) | Textual content of the communication or feedback | direct |
| [attachment](../slots/attachment.md) | * <br/> [File](../classes/File.md) | File attached to this record | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [message](../slots/message.md) | range | [Message](../classes/Message.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [message](../slots/message.md) | range | [Message](../classes/Message.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:Message |
| native | ramo:Message |
| close | https://schema.org/Message |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Message
description: A communication intended to convey information to a recipient.
title: Message
from_schema: https://w3id.org/ramo/
close_mappings:
- https://schema.org/Message
is_a: Thing
slots:
- sender
- recipient
- sentAt
- body
- attachment
slot_usage:
  sender:
    name: sender
    range: UserAccount
    required: true
    multivalued: false
  recipient:
    name: recipient
    range: UserAccount
    required: false
    multivalued: true
  sentAt:
    name: sentAt
    range: datetime
    required: false
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
class_uri: ramo:Message

```
</details>

### Induced

<details>
```yaml
name: Message
description: A communication intended to convey information to a recipient.
title: Message
from_schema: https://w3id.org/ramo/
close_mappings:
- https://schema.org/Message
is_a: Thing
slot_usage:
  sender:
    name: sender
    range: UserAccount
    required: true
    multivalued: false
  recipient:
    name: recipient
    range: UserAccount
    required: false
    multivalued: true
  sentAt:
    name: sentAt
    range: datetime
    required: false
    multivalued: false
  body:
    name: body
    range: string
    required: false
    multivalued: false
  attachment:
    name: attachment
    range: File
    required: false
    multivalued: true
attributes:
  sender:
    name: sender
    description: Account that sent the message.
    title: sender
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:sender
    alias: sender
    owner: Message
    domain_of:
    - Message
    range: UserAccount
    required: true
    multivalued: false
  recipient:
    name: recipient
    description: Account to which the message is addressed.
    title: recipient
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:recipient
    alias: recipient
    owner: Message
    domain_of:
    - Message
    range: UserAccount
    required: false
    multivalued: true
  sentAt:
    name: sentAt
    description: When the message was sent.
    title: sent at
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:sentAt
    alias: sentAt
    owner: Message
    domain_of:
    - Message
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
    owner: Message
    domain_of:
    - Message
    - UserFeedback
    - ProviderFeedback
    range: string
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
    owner: Message
    domain_of:
    - AccessRequest
    - UserProfile
    - AccessEvaluation
    - Message
    range: File
    required: false
    multivalued: true
class_uri: ramo:Message

```
</details>