

# Class: External related reference (ExternalRelatedReference) 


_A reference that permits to retrieve an item from an external provider._





URI: [evorao:ExternalRelatedReference](https://w3id.org/evorao/ExternalRelatedReference)






```mermaid
 classDiagram
    class ExternalRelatedReference
    click ExternalRelatedReference href "../ExternalRelatedReference"
      ExternalRelatedReference : reference
        
      ExternalRelatedReference : referenceLabel
        
      ExternalRelatedReference : referenceProviderName
        
      ExternalRelatedReference : referenceProviderPrefix
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [reference](../slots/reference.md) | 1 <br/> [String](../types/String.md) | The identifier reference of the connected external item | direct |
| [referenceLabel](../slots/referenceLabel.md) | 1 <br/> [String](../types/String.md) | Human-readable label informing what this reference is about | direct |
| [referenceProviderPrefix](../slots/referenceProviderPrefix.md) | 1 <br/> [String](../types/String.md) | The url prefix that once completed with the reference will lead to the linked... | direct |
| [referenceProviderName](../slots/referenceProviderName.md) | 1 <br/> [String](../types/String.md) | The name for the reference provider | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Output](../classes/Output.md) | [externalReferenceRecord](../slots/externalReferenceRecord.md) | range | [ExternalRelatedReference](../classes/ExternalRelatedReference.md) |






## See Also

* [https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml](https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:ExternalRelatedReference |
| native | ramo:ExternalRelatedReference |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: ExternalRelatedReference
description: A reference that permits to retrieve an item from an external provider.
title: External related reference
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slots:
- reference
- referenceLabel
- referenceProviderPrefix
- referenceProviderName
slot_usage:
  reference:
    name: reference
    range: string
    required: true
    multivalued: false
  referenceLabel:
    name: referenceLabel
    range: string
    required: true
    multivalued: false
  referenceProviderPrefix:
    name: referenceProviderPrefix
    range: string
    required: true
    multivalued: false
  referenceProviderName:
    name: referenceProviderName
    range: string
    required: true
    multivalued: false
class_uri: evorao:ExternalRelatedReference

```
</details>

### Induced

<details>
```yaml
name: ExternalRelatedReference
description: A reference that permits to retrieve an item from an external provider.
title: External related reference
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
slot_usage:
  reference:
    name: reference
    range: string
    required: true
    multivalued: false
  referenceLabel:
    name: referenceLabel
    range: string
    required: true
    multivalued: false
  referenceProviderPrefix:
    name: referenceProviderPrefix
    range: string
    required: true
    multivalued: false
  referenceProviderName:
    name: referenceProviderName
    range: string
    required: true
    multivalued: false
attributes:
  reference:
    name: reference
    description: The identifier reference of the connected external item.
    title: reference
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:reference
    alias: reference
    owner: ExternalRelatedReference
    domain_of:
    - ExternalRelatedReference
    range: string
    required: true
    multivalued: false
  referenceLabel:
    name: referenceLabel
    description: Human-readable label informing what this reference is about.
    title: reference label
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:referenceLabel
    alias: referenceLabel
    owner: ExternalRelatedReference
    domain_of:
    - ExternalRelatedReference
    range: string
    required: true
    multivalued: false
  referenceProviderPrefix:
    name: referenceProviderPrefix
    description: The url prefix that once completed with the reference will lead to
      the linked external resource.
    title: reference provider prefix
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:referenceProviderPrefix
    alias: referenceProviderPrefix
    owner: ExternalRelatedReference
    domain_of:
    - ExternalRelatedReference
    range: string
    required: true
    multivalued: false
  referenceProviderName:
    name: referenceProviderName
    description: The name for the reference provider.
    title: reference provider name
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
    rank: 1000
    slot_uri: evorao:referenceProviderName
    alias: referenceProviderName
    owner: ExternalRelatedReference
    domain_of:
    - ExternalRelatedReference
    range: string
    required: true
    multivalued: false
class_uri: evorao:ExternalRelatedReference

```
</details>