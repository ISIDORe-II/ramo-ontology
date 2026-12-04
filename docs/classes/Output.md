

# Class: Output (Output) 


_A result produced or supplied in the course of an activity._





URI: [ramo:Output](https://w3id.org/ramo/Output)






```mermaid
 classDiagram
    class Output
    click Output href "../Output"
      Thing <|-- Output
        click Thing href "../Thing"
      
      Output : content
        
      Output : description
        
      Output : externalReferenceIRI
        
      Output : externalReferenceRecord
        
          
    
    
    Output --> "*" ExternalRelatedReference : externalReferenceRecord
    click ExternalRelatedReference href "../ExternalRelatedReference"

        
      Output : file
        
          
    
    
    Output --> "*" File : file
    click File href "../File"

        
      Output : title
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **Output**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 0..1 <br/> [String](../types/String.md) | A name given to the resource | direct |
| [description](../slots/description.md) | 0..1 <br/> [String](../types/String.md) | An account of the resource | direct |
| [content](../slots/content.md) | 0..1 <br/> [String](../types/String.md) | Content of the result when it can be supplied directly as text | direct |
| [file](../slots/file.md) | * <br/> [File](../classes/File.md) | File containing or carrying the content described | direct |
| [externalReferenceIRI](../slots/externalReferenceIRI.md) | * <br/> [ExternalIri](../types/ExternalIri.md) | IRI identifying a delivered result kept elsewhere | direct |
| [externalReferenceRecord](../slots/externalReferenceRecord.md) | * <br/> [ExternalRelatedReference](../classes/ExternalRelatedReference.md) | Structured reference to a result held elsewhere | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessProvision](../classes/AccessProvision.md) | [deliveredOutput](../slots/deliveredOutput.md) | range | [Output](../classes/Output.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:Output |
| native | ramo:Output |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Output
description: A result produced or supplied in the course of an activity.
title: Output
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- title
- description
- content
- file
- externalReferenceIRI
- externalReferenceRecord
slot_usage:
  title:
    name: title
    range: string
    required: false
    multivalued: false
  description:
    name: description
    range: string
    required: false
    multivalued: false
  content:
    name: content
    range: string
    required: false
    multivalued: false
  file:
    name: file
    range: File
    required: false
    multivalued: true
  externalReferenceIRI:
    name: externalReferenceIRI
    range: externalIri
    required: false
    multivalued: true
  externalReferenceRecord:
    name: externalReferenceRecord
    range: ExternalRelatedReference
    required: false
    multivalued: true
class_uri: ramo:Output

```
</details>

### Induced

<details>
```yaml
name: Output
description: A result produced or supplied in the course of an activity.
title: Output
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  title:
    name: title
    range: string
    required: false
    multivalued: false
  description:
    name: description
    range: string
    required: false
    multivalued: false
  content:
    name: content
    range: string
    required: false
    multivalued: false
  file:
    name: file
    range: File
    required: false
    multivalued: true
  externalReferenceIRI:
    name: externalReferenceIRI
    range: externalIri
    required: false
    multivalued: true
  externalReferenceRecord:
    name: externalReferenceRecord
    range: ExternalRelatedReference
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
    owner: Output
    domain_of:
    - ProjectContext
    - Role
    - EvaluationPanel
    - FundingSource
    - Output
    - Doi
    - AlternateName
    range: string
    required: false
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
    owner: Output
    domain_of:
    - ProjectContext
    - Permission
    - FundingSource
    - File
    - Output
    range: string
    required: false
    multivalued: false
  content:
    name: content
    description: Content of the result when it can be supplied directly as text.
    title: content
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:content
    alias: content
    owner: Output
    domain_of:
    - Output
    range: string
    required: false
    multivalued: false
  file:
    name: file
    description: File containing or carrying the content described.
    title: file
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:file
    alias: file
    owner: Output
    domain_of:
    - Output
    range: File
    required: false
    multivalued: true
  externalReferenceIRI:
    name: externalReferenceIRI
    description: IRI identifying a delivered result kept elsewhere.
    title: external reference
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:externalReferenceIRI
    alias: externalReferenceIRI
    owner: Output
    domain_of:
    - Output
    range: externalIri
    required: false
    multivalued: true
  externalReferenceRecord:
    name: externalReferenceRecord
    description: Structured reference to a result held elsewhere.
    title: external reference record
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:externalReferenceRecord
    alias: externalReferenceRecord
    owner: Output
    domain_of:
    - Output
    range: ExternalRelatedReference
    required: false
    multivalued: true
class_uri: ramo:Output

```
</details>