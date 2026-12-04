

# Class: File (File) 


_A file referenced in an access case or profile._





URI: [evorao:File](https://w3id.org/evorao/File)






```mermaid
 classDiagram
    class File
    click File href "../File"
      File : qualificationHolder
        
          
    
    
    File --> "*" Agent : qualificationHolder
    click Agent href "../Agent"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [qualificationHolder](../slots/qualificationHolder.md) | * <br/> [Agent](../classes/Agent.md) | Person or organisation whose qualification or authorisation the file document... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [attachment](../slots/attachment.md) | range | [File](../classes/File.md) |
| [AccessRequest](../classes/AccessRequest.md) | [qualificationDocument](../slots/qualificationDocument.md) | range | [File](../classes/File.md) |
| [AccessRequest](../classes/AccessRequest.md) | [proofOfDelivery](../slots/proofOfDelivery.md) | range | [File](../classes/File.md) |
| [RequestedItem](../classes/RequestedItem.md) | [proofOfDelivery](../slots/proofOfDelivery.md) | range | [File](../classes/File.md) |
| [UserProfile](../classes/UserProfile.md) | [attachment](../slots/attachment.md) | range | [File](../classes/File.md) |
| [UserProfile](../classes/UserProfile.md) | [qualificationDocument](../slots/qualificationDocument.md) | range | [File](../classes/File.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [attachment](../slots/attachment.md) | range | [File](../classes/File.md) |
| [Agreement](../classes/Agreement.md) | [agreementDocument](../slots/agreementDocument.md) | range | [File](../classes/File.md) |
| [Agreement](../classes/Agreement.md) | [qualificationDocument](../slots/qualificationDocument.md) | range | [File](../classes/File.md) |
| [Agreement](../classes/Agreement.md) | [templateUsed](../slots/templateUsed.md) | range | [File](../classes/File.md) |
| [Message](../classes/Message.md) | [attachment](../slots/attachment.md) | range | [File](../classes/File.md) |
| [AccessProvision](../classes/AccessProvision.md) | [proofOfDelivery](../slots/proofOfDelivery.md) | range | [File](../classes/File.md) |
| [Output](../classes/Output.md) | [file](../slots/file.md) | range | [File](../classes/File.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:File |
| native | ramo:File |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: File
description: A file referenced in an access case or profile.
title: File
from_schema: https://w3id.org/ramo/
slots:
- qualificationHolder
slot_usage:
  qualificationHolder:
    name: qualificationHolder
    range: Agent
    required: false
    multivalued: true
class_uri: evorao:File

```
</details>

### Induced

<details>
```yaml
name: File
description: A file referenced in an access case or profile.
title: File
from_schema: https://w3id.org/ramo/
slot_usage:
  qualificationHolder:
    name: qualificationHolder
    range: Agent
    required: false
    multivalued: true
attributes:
  qualificationHolder:
    name: qualificationHolder
    description: Person or organisation whose qualification or authorisation the file
      documents.
    title: qualification holder
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:qualificationHolder
    alias: qualificationHolder
    owner: File
    domain_of:
    - File
    range: Agent
    required: false
    multivalued: true
class_uri: evorao:File

```
</details>