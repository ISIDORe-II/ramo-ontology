

# Class: Access channel (AccessChannel) 


_A means of submitting a request for access to a resource._





URI: [ramo:AccessChannel](https://w3id.org/ramo/AccessChannel)






```mermaid
 classDiagram
    class AccessChannel
    click AccessChannel href "../AccessChannel"
      Thing <|-- AccessChannel
        click Thing href "../Thing"
      
      AccessChannel : channelType
        
          
    
    
    AccessChannel --> "1" Concept : channelType
    click Concept href "../Concept"

        
      AccessChannel : endpointURL
        
      AccessChannel : exchangeProfile
        
      AccessChannel : interfaceDescription
        
      AccessChannel : operatedBy
        
          
    
    
    AccessChannel --> "1" Agent : operatedBy
    click Agent href "../Agent"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **AccessChannel**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [channelType](../slots/channelType.md) | 1 <br/> [Concept](../classes/Concept.md) | How a request can be made | direct |
| [endpointURL](../slots/endpointURL.md) | 1 <br/> [ExternalIri](../types/ExternalIri.md) | The URL used to reach the channel | direct |
| [operatedBy](../slots/operatedBy.md) | 1 <br/> [Agent](../classes/Agent.md) | The agent responsible for operating the resource | direct |
| [interfaceDescription](../slots/interfaceDescription.md) | 0..1 <br/> [ExternalIri](../types/ExternalIri.md) | Where a compatible system can read the ordering API contract | direct |
| [exchangeProfile](../slots/exchangeProfile.md) | * <br/> [ExternalIri](../types/ExternalIri.md) | Versioned description of the exchange rules supported by the channel | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [accessChannel](../slots/accessChannel.md) | range | [AccessChannel](../classes/AccessChannel.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:AccessChannel |
| native | ramo:AccessChannel |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: AccessChannel
description: A means of submitting a request for access to a resource.
title: Access channel
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- channelType
- endpointURL
- operatedBy
- interfaceDescription
- exchangeProfile
slot_usage:
  channelType:
    name: channelType
    range: Concept
    required: true
    multivalued: false
  endpointURL:
    name: endpointURL
    range: externalIri
    required: true
    multivalued: false
  operatedBy:
    name: operatedBy
    range: Agent
    required: true
    multivalued: false
  interfaceDescription:
    name: interfaceDescription
    range: externalIri
    required: false
    multivalued: false
  exchangeProfile:
    name: exchangeProfile
    range: externalIri
    required: false
    multivalued: true
class_uri: ramo:AccessChannel

```
</details>

### Induced

<details>
```yaml
name: AccessChannel
description: A means of submitting a request for access to a resource.
title: Access channel
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  channelType:
    name: channelType
    range: Concept
    required: true
    multivalued: false
  endpointURL:
    name: endpointURL
    range: externalIri
    required: true
    multivalued: false
  operatedBy:
    name: operatedBy
    range: Agent
    required: true
    multivalued: false
  interfaceDescription:
    name: interfaceDescription
    range: externalIri
    required: false
    multivalued: false
  exchangeProfile:
    name: exchangeProfile
    range: externalIri
    required: false
    multivalued: true
attributes:
  channelType:
    name: channelType
    description: How a request can be made. An ordering API is a machine-to-machine
      channel, not the access page for a person.
    title: channel type
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:channelType
    alias: channelType
    owner: AccessChannel
    domain_of:
    - AccessChannel
    range: Concept
    required: true
    multivalued: false
  endpointURL:
    name: endpointURL
    description: The URL used to reach the channel. For an API, this is distinct from
      the interface description and the human-facing catalogue page.
    title: endpoint URL
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:endpointURL
    alias: endpointURL
    owner: AccessChannel
    domain_of:
    - AccessChannel
    range: externalIri
    required: true
    multivalued: false
  operatedBy:
    name: operatedBy
    description: The agent responsible for operating the resource.
    title: operated by
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:operatedBy
    alias: operatedBy
    owner: AccessChannel
    domain_of:
    - AccessChannel
    range: Agent
    required: true
    multivalued: false
  interfaceDescription:
    name: interfaceDescription
    description: Where a compatible system can read the ordering API contract. This
      is distinct from the endpoint that receives requests.
    title: interface description
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:interfaceDescription
    alias: interfaceDescription
    owner: AccessChannel
    domain_of:
    - AccessChannel
    range: externalIri
    required: false
    multivalued: false
  exchangeProfile:
    name: exchangeProfile
    description: Versioned description of the exchange rules supported by the channel.
    title: exchange profile
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:exchangeProfile
    alias: exchangeProfile
    owner: AccessChannel
    domain_of:
    - AccessChannel
    range: externalIri
    required: false
    multivalued: true
class_uri: ramo:AccessChannel

```
</details>