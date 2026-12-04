

# Class: Cost component (CostComponent) 


_A separately identifiable charge with a stated purpose and scope._





URI: [ramo:CostComponent](https://w3id.org/ramo/CostComponent)






```mermaid
 classDiagram
    class CostComponent
    click CostComponent href "../CostComponent"
      Thing <|-- CostComponent
        click Thing href "../Thing"
      
      CostComponent : amount
        
      CostComponent : costBasis
        
          
    
    
    CostComponent --> "0..1" Concept : costBasis
    click Concept href "../Concept"

        
      CostComponent : costType
        
          
    
    
    CostComponent --> "1" Concept : costType
    click Concept href "../Concept"

        
      CostComponent : currency
        
      CostComponent : scope
        
          
    
    
    CostComponent --> "*" Thing : scope
    click Thing href "../Thing"

        
      
```





## Inheritance
* [Thing](../classes/Thing.md)
    * **CostComponent**



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [costType](../slots/costType.md) | 1 <br/> [Concept](../classes/Concept.md) | What the cost is for, such as shipping, travel or accommodation | direct |
| [scope](../slots/scope.md) | * <br/> [Thing](../classes/Thing.md) | The resource or resources to which the subject applies | direct |
| [amount](../slots/amount.md) | 0..1 <br/> [Decimal](../types/Decimal.md) | Monetary amount for this cost component on the stated cost basis | direct |
| [costBasis](../slots/costBasis.md) | 0..1 <br/> [Concept](../classes/Concept.md) | For example estimated, quoted, invoiced, paid or borne by the provider; do no... | direct |
| [currency](../slots/currency.md) | 0..1 <br/> [String](../types/String.md) | The three-letter currency code used to identify a currency, as defined by ISO... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [costComponent](../slots/costComponent.md) | range | [CostComponent](../classes/CostComponent.md) |
| [RequestedItem](../classes/RequestedItem.md) | [costComponent](../slots/costComponent.md) | range | [CostComponent](../classes/CostComponent.md) |
| [Quotation](../classes/Quotation.md) | [estimatedCostLine](../slots/estimatedCostLine.md) | range | [CostComponent](../classes/CostComponent.md) |
| [Invoice](../classes/Invoice.md) | [finalCostLine](../slots/finalCostLine.md) | range | [CostComponent](../classes/CostComponent.md) |
| [AccessProvision](../classes/AccessProvision.md) | [actualCostLine](../slots/actualCostLine.md) | range | [CostComponent](../classes/CostComponent.md) |
| [AccessProvision](../classes/AccessProvision.md) | [costComponent](../slots/costComponent.md) | range | [CostComponent](../classes/CostComponent.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | ramo:CostComponent |
| native | ramo:CostComponent |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: CostComponent
description: A separately identifiable charge with a stated purpose and scope.
title: Cost component
from_schema: https://w3id.org/ramo/
is_a: Thing
slots:
- costType
- scope
- amount
- costBasis
- currency
slot_usage:
  costType:
    name: costType
    range: Concept
    required: true
    multivalued: false
  scope:
    name: scope
    range: Thing
    required: false
    multivalued: true
  amount:
    name: amount
    range: decimal
    required: false
    multivalued: false
  costBasis:
    name: costBasis
    range: Concept
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
class_uri: ramo:CostComponent

```
</details>

### Induced

<details>
```yaml
name: CostComponent
description: A separately identifiable charge with a stated purpose and scope.
title: Cost component
from_schema: https://w3id.org/ramo/
is_a: Thing
slot_usage:
  costType:
    name: costType
    range: Concept
    required: true
    multivalued: false
  scope:
    name: scope
    range: Thing
    required: false
    multivalued: true
  amount:
    name: amount
    range: decimal
    required: false
    multivalued: false
  costBasis:
    name: costBasis
    range: Concept
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
attributes:
  costType:
    name: costType
    description: What the cost is for, such as shipping, travel or accommodation.
    title: cost type
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:costType
    alias: costType
    owner: CostComponent
    domain_of:
    - CostComponent
    range: Concept
    required: true
    multivalued: false
  scope:
    name: scope
    description: The resource or resources to which the subject applies.
    title: scope
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:scope
    alias: scope
    owner: CostComponent
    domain_of:
    - Role
    - Decision
    - AccessDecision
    - FundingDecision
    - CostComponent
    range: Thing
    required: false
    multivalued: true
  amount:
    name: amount
    description: Monetary amount for this cost component on the stated cost basis.
    title: amount
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:amount
    alias: amount
    owner: CostComponent
    domain_of:
    - CostComponent
    range: decimal
    required: false
    multivalued: false
  costBasis:
    name: costBasis
    description: For example estimated, quoted, invoiced, paid or borne by the provider;
      do not treat these as equivalent.
    title: cost basis
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:costBasis
    alias: costBasis
    owner: CostComponent
    domain_of:
    - CostComponent
    range: Concept
    required: false
    multivalued: false
  currency:
    name: currency
    description: The three-letter currency code used to identify a currency, as defined
      by ISO 4217 (e.g. EUR or GBP).
    title: currency
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
    rank: 1000
    slot_uri: frapo:hasCurrencyCode
    ifabsent: string(EUR)
    alias: currency
    owner: CostComponent
    domain_of:
    - RequestedItem
    - FundingDecision
    - Quotation
    - CostComponent
    - Invoice
    range: string
    required: false
    multivalued: false
class_uri: ramo:CostComponent

```
</details>