

# Class: Provider (Provider) 


_A provider of products or services, as a specific organization._





URI: [evorao:Provider](https://w3id.org/evorao/Provider)






```mermaid
 classDiagram
    class Provider
    click Provider href "../Provider"
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [provider](../slots/provider.md) | range | [Provider](../classes/Provider.md) |
| [RequestedItem](../classes/RequestedItem.md) | [assignedProvider](../slots/assignedProvider.md) | range | [Provider](../classes/Provider.md) |
| [AccessProvision](../classes/AccessProvision.md) | [provider](../slots/provider.md) | range | [Provider](../classes/Provider.md) |






## See Also

* [https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml](https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:Provider |
| native | ramo:Provider |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Provider
description: A provider of products or services, as a specific organization.
title: Provider
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
class_uri: evorao:Provider

```
</details>

### Induced

<details>
```yaml
name: Provider
description: A provider of products or services, as a specific organization.
title: Provider
from_schema: https://w3id.org/ramo/
see_also:
- https://github.com/EVORA-project/evora-ontology/blob/5a1c6f4a0700581d9d539a29ab3576bed6cd504e/models/evora_schema.yaml
class_uri: evorao:Provider

```
</details>