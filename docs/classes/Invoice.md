

# Class: Invoice (Invoice) 


_An invoice for payment of goods or services._





URI: [frapo:Invoice](http://purl.org/cerif/frapo/Invoice)






```mermaid
 classDiagram
    class Invoice
    click Invoice href "../Invoice"
      Invoice : billedItemOrProvision
        
          
    
    
    Invoice --> "1..*" Thing : billedItemOrProvision
    click Thing href "../Thing"

        
      Invoice : billedParty
        
          
    
    
    Invoice --> "0..1" Agent : billedParty
    click Agent href "../Agent"

        
      Invoice : currency
        
      Invoice : finalCostLine
        
          
    
    
    Invoice --> "1..*" CostComponent : finalCostLine
    click CostComponent href "../CostComponent"

        
      Invoice : identifier
        
      Invoice : issueDate
        
      Invoice : issuer
        
          
    
    
    Invoice --> "1" Agent : issuer
    click Agent href "../Agent"

        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [identifier](../slots/identifier.md) | 1 <br/> [String](../types/String.md) | An unambiguous reference to the resource within a given context | direct |
| [billedItemOrProvision](../slots/billedItemOrProvision.md) | 1..* <br/> [Thing](../classes/Thing.md) | Provision or requested items being billed | direct |
| [finalCostLine](../slots/finalCostLine.md) | 1..* <br/> [CostComponent](../classes/CostComponent.md) | A repeatable billed cost line for an item or Service, shipping, travel, or an... | direct |
| [currency](../slots/currency.md) | 0..1 <br/> [String](../types/String.md) | The three-letter currency code used to identify a currency, as defined by ISO... | direct |
| [billedParty](../slots/billedParty.md) | 0..1 <br/> [Agent](../classes/Agent.md) | Who is being billed | direct |
| [issueDate](../slots/issueDate.md) | 1 <br/> [Date](../types/Date.md) | Date of formal issuance of the resource | direct |
| [issuer](../slots/issuer.md) | 1 <br/> [Agent](../classes/Agent.md) | Agent responsible for issuing the record | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [invoice](../slots/invoice.md) | range | [Invoice](../classes/Invoice.md) |






## See Also

* [https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl](https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | frapo:Invoice |
| native | ramo:Invoice |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Invoice
description: An invoice for payment of goods or services.
title: Invoice
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
slots:
- identifier
- billedItemOrProvision
- finalCostLine
- currency
- billedParty
- issueDate
- issuer
slot_usage:
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  billedItemOrProvision:
    name: billedItemOrProvision
    range: Thing
    required: true
    multivalued: true
  finalCostLine:
    name: finalCostLine
    range: CostComponent
    required: true
    multivalued: true
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  billedParty:
    name: billedParty
    range: Agent
    required: false
    multivalued: false
  issueDate:
    name: issueDate
    range: date
    required: true
    multivalued: false
  issuer:
    name: issuer
    range: Agent
    required: true
    multivalued: false
class_uri: frapo:Invoice

```
</details>

### Induced

<details>
```yaml
name: Invoice
description: An invoice for payment of goods or services.
title: Invoice
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
slot_usage:
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  billedItemOrProvision:
    name: billedItemOrProvision
    range: Thing
    required: true
    multivalued: true
  finalCostLine:
    name: finalCostLine
    range: CostComponent
    required: true
    multivalued: true
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  billedParty:
    name: billedParty
    range: Agent
    required: false
    multivalued: false
  issueDate:
    name: issueDate
    range: date
    required: true
    multivalued: false
  issuer:
    name: issuer
    range: Agent
    required: true
    multivalued: false
attributes:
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
    owner: Invoice
    domain_of:
    - AccessRequest
    - EvaluationPanel
    - Quotation
    - Invoice
    range: string
    required: true
    multivalued: false
  billedItemOrProvision:
    name: billedItemOrProvision
    description: Provision or requested items being billed.
    title: billed provision/item
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:billedItemOrProvision
    alias: billedItemOrProvision
    owner: Invoice
    domain_of:
    - Invoice
    range: Thing
    required: true
    multivalued: true
  finalCostLine:
    name: finalCostLine
    description: A repeatable billed cost line for an item or Service, shipping, travel,
      or another stated component.
    title: final cost line
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:finalCostLine
    alias: finalCostLine
    owner: Invoice
    domain_of:
    - Invoice
    range: CostComponent
    required: true
    multivalued: true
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
    owner: Invoice
    domain_of:
    - RequestedItem
    - FundingDecision
    - Quotation
    - CostComponent
    - Invoice
    range: string
    required: false
    multivalued: false
  billedParty:
    name: billedParty
    description: Who is being billed. This might be the user or an infrastructure
      that arranged the access.
    title: billed party
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:billedParty
    alias: billedParty
    owner: Invoice
    domain_of:
    - Invoice
    range: Agent
    required: false
    multivalued: false
  issueDate:
    name: issueDate
    description: Date of formal issuance of the resource.
    title: issue date
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl
    rank: 1000
    slot_uri: dct:issued
    alias: issueDate
    owner: Invoice
    domain_of:
    - Invoice
    range: date
    required: true
    multivalued: false
  issuer:
    name: issuer
    description: Agent responsible for issuing the record.
    title: issuer
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:issuer
    alias: issuer
    owner: Invoice
    domain_of:
    - Quotation
    - Invoice
    range: Agent
    required: true
    multivalued: false
class_uri: frapo:Invoice

```
</details>