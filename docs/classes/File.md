

# Class: File (File) 


_Digital document or record stored in a specific format that contains data or information._





URI: [evorao:File](https://w3id.org/evorao/File)






```mermaid
 classDiagram
    class File
    click File href "../File"
      File : contentUrl
        
      File : description
        
      File : format
        
      File : name
        
      File : qualificationHolder
        
          
    
    
    File --> "*" Agent : qualificationHolder
    click Agent href "../Agent"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [qualificationHolder](../slots/qualificationHolder.md) | * <br/> [Agent](../classes/Agent.md) | Person or organisation whose qualification or authorisation the file document... | direct |
| [name](../slots/name.md) | 1 <br/> [String](../types/String.md) | A name for some thing | direct |
| [description](../slots/description.md) | 0..1 _recommended_ <br/> [String](../types/String.md) | An account of the resource | direct |
| [contentUrl](../slots/contentUrl.md) | 1 <br/> [Uri](../types/Uri.md) | The web address or location where the file content is stored and can be acces... | direct |
| [format](../slots/format.md) | 1 <br/> [String](../types/String.md) | The file type or format that indicates how the data within the file is struct... | direct |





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






## See Also

* [https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml](https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml)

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
description: Digital document or record stored in a specific format that contains
  data or information.
title: File
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slots:
- qualificationHolder
- name
- description
- contentUrl
- format
slot_usage:
  qualificationHolder:
    name: qualificationHolder
    range: Agent
    required: false
    multivalued: true
  name:
    name: name
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: false
    recommended: true
    multivalued: false
  contentUrl:
    name: contentUrl
    range: uri
    required: true
    multivalued: false
  format:
    name: format
    range: string
    required: true
    multivalued: false
class_uri: evorao:File

```
</details>

### Induced

<details>
```yaml
name: File
description: Digital document or record stored in a specific format that contains
  data or information.
title: File
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slot_usage:
  qualificationHolder:
    name: qualificationHolder
    range: Agent
    required: false
    multivalued: true
  name:
    name: name
    range: string
    required: true
    multivalued: false
  description:
    name: description
    range: string
    required: false
    recommended: true
    multivalued: false
  contentUrl:
    name: contentUrl
    range: uri
    required: true
    multivalued: false
  format:
    name: format
    range: string
    required: true
    multivalued: false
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
  name:
    name: name
    description: A name for some thing.
    title: name
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://xmlns.com/foaf/spec/index.rdf
    rank: 1000
    slot_uri: foaf:name
    alias: name
    owner: File
    domain_of:
    - File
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
    owner: File
    domain_of:
    - ProjectContext
    - Permission
    - FundingSource
    - File
    - Output
    range: string
    required: false
    recommended: true
    multivalued: false
  contentUrl:
    name: contentUrl
    description: The web address or location where the file content is stored and
      can be accessed or downloaded.
    title: content URL
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:contentUrl
    alias: contentUrl
    owner: File
    domain_of:
    - File
    range: uri
    required: true
    multivalued: false
  format:
    name: format
    description: The file type or format that indicates how the data within the file
      is structured.
    title: format
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:format
    alias: format
    owner: File
    domain_of:
    - File
    range: string
    required: true
    multivalued: false
class_uri: evorao:File

```
</details>