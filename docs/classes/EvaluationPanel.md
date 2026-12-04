

# Class: Evaluation panel (EvaluationPanel) 


_An identified group of people that assesses a matter collectively._





URI: [ramo:EvaluationPanel](https://w3id.org/ramo/EvaluationPanel)






```mermaid
 classDiagram
    class EvaluationPanel
    click EvaluationPanel href "../EvaluationPanel"
      Thing <|-- EvaluationPanel
        click Thing href "../Thing"
      
      EvaluationPanel : identifier
        
      EvaluationPanel : member
        
          
    
    
    EvaluationPanel --> "1..*" UserAccount : member
    click UserAccount href "../UserAccount"

        
      EvaluationPanel : title
        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **EvaluationPanel**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [title](../slots/title.md) | 1 <br/> [String](../types/String.md) | A name given to the resource | direct |
| [member](../slots/member.md) | 1..* <br/> [UserAccount](../classes/UserAccount.md) | Account of a member of the evaluation panel | direct |
| [identifier](../slots/identifier.md) | 0..1 <br/> [String](../types/String.md) | An unambiguous reference to the resource within a given context | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [evaluationPanel](../slots/evaluationPanel.md) | range | [EvaluationPanel](../classes/EvaluationPanel.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:EvaluationPanel |
| native | ramo:EvaluationPanel |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: EvaluationPanel
description: An identified group of people that assesses a matter collectively.
title: Evaluation panel
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- title
- member
- identifier
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  member:
    name: member
    range: UserAccount
    required: true
    multivalued: true
  identifier:
    name: identifier
    range: string
    required: false
    multivalued: false
class_uri: ramo:EvaluationPanel

```
</details>

### Induced

<details>
```yaml
name: EvaluationPanel
description: An identified group of people that assesses a matter collectively.
title: Evaluation panel
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  title:
    name: title
    range: string
    required: true
    multivalued: false
  member:
    name: member
    range: UserAccount
    required: true
    multivalued: true
  identifier:
    name: identifier
    range: string
    required: false
    multivalued: false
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
    owner: EvaluationPanel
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
  member:
    name: member
    description: Account of a member of the evaluation panel.
    title: member
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:member
    alias: member
    owner: EvaluationPanel
    domain_of:
    - EvaluationPanel
    range: UserAccount
    required: true
    multivalued: true
  identifier:
    name: identifier
    description: An unambiguous reference to the resource within a given context.
    title: identifier
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:identifier
    alias: identifier
    owner: EvaluationPanel
    domain_of:
    - AccessRequest
    - EvaluationPanel
    - Quotation
    - Invoice
    range: string
    required: false
    multivalued: false
class_uri: ramo:EvaluationPanel

```
</details>