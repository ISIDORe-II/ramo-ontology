

# Class: User account (UserAccount) 


_A user account in an online community site._





URI: [sioc:UserAccount](http://rdfs.org/sioc/ns#UserAccount)






```mermaid
 classDiagram
    class UserAccount
    click UserAccount href "../UserAccount"
      UserAccount : accountHolder
        
          
    
    
    UserAccount --> "1" Person : accountHolder
    click Person href "../Person"

        
      UserAccount : email
        
      UserAccount : role
        
          
    
    
    UserAccount --> "*" Role : role
    click Role href "../Role"

        
      UserAccount : status
        
          
    
    
    UserAccount --> "0..1" Concept : status
    click Concept href "../Concept"

        
      UserAccount : userProfile
        
          
    
    
    UserAccount --> "0..1" UserProfile : userProfile
    click UserProfile href "../UserProfile"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [accountHolder](../slots/accountHolder.md) | 1 <br/> [Person](../classes/Person.md) | Refers to the foaf:Agent or foaf:Person who owns this sioc:UserAccount | direct |
| [role](../slots/role.md) | * <br/> [Role](../classes/Role.md) | A Role that this UserAccount has | direct |
| [status](../slots/status.md) | 0..1 <br/> [Concept](../classes/Concept.md) | The current operational or administrative state of the resource | direct |
| [userProfile](../slots/userProfile.md) | 0..1 <br/> [UserProfile](../classes/UserProfile.md) | Profile containing supplementary information associated with the account | direct |
| [email](../slots/email.md) | 0..1 <br/> [String](../types/String.md) | The email address | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [userAccount](../slots/userAccount.md) | range | [UserAccount](../classes/UserAccount.md) |
| [AccessRequest](../classes/AccessRequest.md) | [modifiedBy](../slots/modifiedBy.md) | range | [UserAccount](../classes/UserAccount.md) |
| [Revision](../classes/Revision.md) | [modifiedBy](../slots/modifiedBy.md) | range | [UserAccount](../classes/UserAccount.md) |
| [EvaluationPanel](../classes/EvaluationPanel.md) | [member](../slots/member.md) | range | [UserAccount](../classes/UserAccount.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [issuedBy](../slots/issuedBy.md) | range | [UserAccount](../classes/UserAccount.md) |
| [Message](../classes/Message.md) | [sender](../slots/sender.md) | range | [UserAccount](../classes/UserAccount.md) |
| [Message](../classes/Message.md) | [recipient](../slots/recipient.md) | range | [UserAccount](../classes/UserAccount.md) |
| [UserFeedback](../classes/UserFeedback.md) | [reviewAuthor](../slots/reviewAuthor.md) | range | [UserAccount](../classes/UserAccount.md) |
| [ProviderFeedback](../classes/ProviderFeedback.md) | [reviewAuthor](../slots/reviewAuthor.md) | range | [UserAccount](../classes/UserAccount.md) |






## See Also

* [https://rdfs.org/sioc/ns](https://rdfs.org/sioc/ns)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | sioc:UserAccount |
| native | ramo:UserAccount |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: UserAccount
description: A user account in an online community site.
title: User account
from_schema: https://w3id.org/ramo/
see_also:
- https://rdfs.org/sioc/ns
slots:
- accountHolder
- role
- status
- userProfile
- email
slot_usage:
  accountHolder:
    name: accountHolder
    range: Person
    required: true
    multivalued: false
  role:
    name: role
    range: Role
    required: false
    multivalued: true
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  userProfile:
    name: userProfile
    range: UserProfile
    required: false
    multivalued: false
  email:
    name: email
    range: string
    required: false
    multivalued: false
class_uri: sioc:UserAccount

```
</details>

### Induced

<details>
```yaml
name: UserAccount
description: A user account in an online community site.
title: User account
from_schema: https://w3id.org/ramo/
see_also:
- https://rdfs.org/sioc/ns
slot_usage:
  accountHolder:
    name: accountHolder
    range: Person
    required: true
    multivalued: false
  role:
    name: role
    range: Role
    required: false
    multivalued: true
  status:
    name: status
    range: Concept
    required: false
    multivalued: false
  userProfile:
    name: userProfile
    range: UserProfile
    required: false
    multivalued: false
  email:
    name: email
    range: string
    required: false
    multivalued: false
attributes:
  accountHolder:
    name: accountHolder
    description: Refers to the foaf:Agent or foaf:Person who owns this sioc:UserAccount.
    title: account holder
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://rdfs.org/sioc/ns
    rank: 1000
    slot_uri: sioc:account_of
    alias: accountHolder
    owner: UserAccount
    domain_of:
    - UserAccount
    range: Person
    required: true
    multivalued: false
  role:
    name: role
    description: A Role that this UserAccount has.
    title: role
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://rdfs.org/sioc/ns
    rank: 1000
    slot_uri: sioc:has_function
    alias: role
    owner: UserAccount
    domain_of:
    - UserAccount
    range: Role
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
    owner: UserAccount
    domain_of:
    - AccessRequest
    - RequestedItem
    - UserAccount
    - Agreement
    - AccessProvision
    range: Concept
    required: false
    multivalued: false
  userProfile:
    name: userProfile
    description: Profile containing supplementary information associated with the
      account.
    title: user profile
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:userProfile
    alias: userProfile
    owner: UserAccount
    domain_of:
    - UserAccount
    range: UserProfile
    required: false
    multivalued: false
  email:
    name: email
    description: The email address.
    title: email
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:email
    alias: email
    owner: UserAccount
    domain_of:
    - UserAccount
    range: string
    required: false
    multivalued: false
class_uri: sioc:UserAccount

```
</details>