

# Class: Quotation (Quotation) 


_A formal statement of promise (usually provided in response to a request for quotation) by potential supplier to supply goods or services at specified prices and within a specified period. Acceptance of the quotation by the buyer constitutes an agreement binding on both parties._





URI: [frapo:Quotation](http://purl.org/cerif/frapo/Quotation)






```mermaid
 classDiagram
    class Quotation
    click Quotation href "../Quotation"
      Quotation : consideredVersion
        
          
    
    
    Quotation --> "0..1" Revision : consideredVersion
    click Revision href "../Revision"

        
      Quotation : currency
        
      Quotation : estimatedCostLine
        
          
    
    
    Quotation --> "1..*" CostComponent : estimatedCostLine
    click CostComponent href "../CostComponent"

        
      Quotation : identifier
        
      Quotation : issuer
        
          
    
    
    Quotation --> "1" Agent : issuer
    click Agent href "../Agent"

        
      Quotation : requestedItem
        
          
    
    
    Quotation --> "1..*" RequestedItem : requestedItem
    click RequestedItem href "../RequestedItem"

        
      Quotation : revisionHistory
        
          
    
    
    Quotation --> "*" Revision : revisionHistory
    click Revision href "../Revision"

        
      Quotation : validityPeriod
        
          
    
    
    Quotation --> "0..1" Interval : validityPeriod
    click Interval href "../Interval"

        
      Quotation : version
        
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |
| [requestedItem](../slots/requestedItem.md) | 1..* <br/> [RequestedItem](../classes/RequestedItem.md) | A requested line item included in or covered by the record | direct |
| [estimatedCostLine](../slots/estimatedCostLine.md) | 1..* <br/> [CostComponent](../classes/CostComponent.md) | An itemised estimate identifying the charge and what it covers | direct |
| [consideredVersion](../slots/consideredVersion.md) | 0..1 <br/> [Revision](../classes/Revision.md) | The specific revision taken into account when preparing this record | direct |
| [currency](../slots/currency.md) | 0..1 <br/> [String](../types/String.md) | The three-letter currency code used to identify a currency, as defined by ISO... | direct |
| [identifier](../slots/identifier.md) | 1 <br/> [String](../types/String.md) | An unambiguous reference to the resource within a given context | direct |
| [version](../slots/version.md) | 1 <br/> [String](../types/String.md) | The version indicator (name or identifier) of a resource | direct |
| [issuer](../slots/issuer.md) | 1 <br/> [Agent](../classes/Agent.md) | Agent responsible for issuing the record | direct |
| [validityPeriod](../slots/validityPeriod.md) | 0..1 <br/> [Interval](../classes/Interval.md) | The interval during which the resource is valid | direct |
| [revisionHistory](../slots/revisionHistory.md) | * <br/> [Revision](../classes/Revision.md) | A recorded revision from which an earlier state of the resource can be retrie... | direct |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [quotation](../slots/quotation.md) | range | [Quotation](../classes/Quotation.md) |






## See Also

* [https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl](https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | frapo:Quotation |
| native | ramo:Quotation |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Quotation
description: A formal statement of promise (usually provided in response to a request
  for quotation) by potential supplier to supply goods or services at specified prices
  and within a specified period. Acceptance of the quotation by the buyer constitutes
  an agreement binding on both parties.
title: Quotation
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
slots:
- requestedItem
- estimatedCostLine
- consideredVersion
- currency
- identifier
- version
- issuer
- validityPeriod
- revisionHistory
slot_usage:
  requestedItem:
    name: requestedItem
    range: RequestedItem
    required: true
    multivalued: true
  estimatedCostLine:
    name: estimatedCostLine
    range: CostComponent
    required: true
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  version:
    name: version
    range: string
    required: true
    multivalued: false
  issuer:
    name: issuer
    range: Agent
    required: true
    multivalued: false
  validityPeriod:
    name: validityPeriod
    range: Interval
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
class_uri: frapo:Quotation

```
</details>

### Induced

<details>
```yaml
name: Quotation
description: A formal statement of promise (usually provided in response to a request
  for quotation) by potential supplier to supply goods or services at specified prices
  and within a specified period. Acceptance of the quotation by the buyer constitutes
  an agreement binding on both parties.
title: Quotation
from_schema: https://w3id.org/ramo/
see_also:
- https://raw.githubusercontent.com/SPAROntologies/frapo/66bc66793f9db45eb1e9326e0ad539aecbbfe398/docs/current/frapo.ttl
slot_usage:
  requestedItem:
    name: requestedItem
    range: RequestedItem
    required: true
    multivalued: true
  estimatedCostLine:
    name: estimatedCostLine
    range: CostComponent
    required: true
    multivalued: true
  consideredVersion:
    name: consideredVersion
    range: Revision
    required: false
    multivalued: false
  currency:
    name: currency
    ifabsent: string(EUR)
    range: string
    required: false
    multivalued: false
  identifier:
    name: identifier
    range: string
    required: true
    multivalued: false
  version:
    name: version
    range: string
    required: true
    multivalued: false
  issuer:
    name: issuer
    range: Agent
    required: true
    multivalued: false
  validityPeriod:
    name: validityPeriod
    range: Interval
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    range: Revision
    required: false
    multivalued: true
attributes:
  requestedItem:
    name: requestedItem
    description: A requested line item included in or covered by the record.
    title: requested item
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:requestedItem
    alias: requestedItem
    owner: Quotation
    domain_of:
    - AccessRequest
    - Quotation
    range: RequestedItem
    required: true
    multivalued: true
  estimatedCostLine:
    name: estimatedCostLine
    description: An itemised estimate identifying the charge and what it covers.
    title: estimated cost line
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:estimatedCostLine
    alias: estimatedCostLine
    owner: Quotation
    domain_of:
    - Quotation
    range: CostComponent
    required: true
    multivalued: true
  consideredVersion:
    name: consideredVersion
    description: The specific revision taken into account when preparing this record.
    title: considered version
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:consideredVersion
    alias: consideredVersion
    owner: Quotation
    domain_of:
    - AccessEvaluation
    - Decision
    - AccessDecision
    - FundingDecision
    - Quotation
    range: Revision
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
    owner: Quotation
    domain_of:
    - RequestedItem
    - FundingDecision
    - Quotation
    - CostComponent
    - Invoice
    range: string
    required: false
    multivalued: false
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
    owner: Quotation
    domain_of:
    - AccessRequest
    - EvaluationPanel
    - Quotation
    - Invoice
    range: string
    required: true
    multivalued: false
  version:
    name: version
    description: The version indicator (name or identifier) of a resource.
    title: version
    from_schema: https://w3id.org/ramo/
    see_also:
    - https://www.w3.org/ns/dcat3.ttl
    rank: 1000
    slot_uri: dcat:version
    alias: version
    owner: Quotation
    domain_of:
    - Revision
    - Quotation
    - Agreement
    range: string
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
    owner: Quotation
    domain_of:
    - Quotation
    - Invoice
    range: Agent
    required: true
    multivalued: false
  validityPeriod:
    name: validityPeriod
    description: The interval during which the resource is valid.
    title: validity period
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:validityPeriod
    alias: validityPeriod
    owner: Quotation
    domain_of:
    - Quotation
    range: Interval
    required: false
    multivalued: false
  revisionHistory:
    name: revisionHistory
    description: A recorded revision from which an earlier state of the resource can
      be retrieved or reconstructed.
    title: revision history
    from_schema: https://w3id.org/ramo/
    rank: 1000
    slot_uri: ramo:revisionHistory
    alias: revisionHistory
    owner: Quotation
    domain_of:
    - AccessRequest
    - Quotation
    - Agreement
    range: Revision
    required: false
    multivalued: true
class_uri: frapo:Quotation

```
</details>