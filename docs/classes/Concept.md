

# Class: Concept (Concept) 


_An idea or notion; a unit of thought._





URI: [skos:Concept](http://www.w3.org/2004/02/skos/core#Concept)






```mermaid
 classDiagram
    class Concept
    click Concept href "../Concept"
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [status](../slots/status.md) | range | [Concept](../classes/Concept.md) |
| [AccessRequest](../classes/AccessRequest.md) | [fundingFallback](../slots/fundingFallback.md) | range | [Concept](../classes/Concept.md) |
| [RequestedItem](../classes/RequestedItem.md) | [status](../slots/status.md) | range | [Concept](../classes/Concept.md) |
| [RequestedItem](../classes/RequestedItem.md) | [fundingFallback](../slots/fundingFallback.md) | range | [Concept](../classes/Concept.md) |
| [ProjectContext](../classes/ProjectContext.md) | [intendedUse](../slots/intendedUse.md) | range | [Concept](../classes/Concept.md) |
| [AccessChannel](../classes/AccessChannel.md) | [channelType](../slots/channelType.md) | range | [Concept](../classes/Concept.md) |
| [UserAccount](../classes/UserAccount.md) | [status](../slots/status.md) | range | [Concept](../classes/Concept.md) |
| [UserProfile](../classes/UserProfile.md) | [researcherStatus](../slots/researcherStatus.md) | range | [Concept](../classes/Concept.md) |
| [UserProfile](../classes/UserProfile.md) | [scientificBackground](../slots/scientificBackground.md) | range | [Concept](../classes/Concept.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [conclusion](../slots/conclusion.md) | range | [Concept](../classes/Concept.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [conclusionMethod](../slots/conclusionMethod.md) | range | [Concept](../classes/Concept.md) |
| [Criterion](../classes/Criterion.md) | [responseFormat](../slots/responseFormat.md) | range | [Concept](../classes/Concept.md) |
| [Decision](../classes/Decision.md) | [outcome](../slots/outcome.md) | range | [Concept](../classes/Concept.md) |
| [AccessDecision](../classes/AccessDecision.md) | [outcome](../slots/outcome.md) | range | [Concept](../classes/Concept.md) |
| [FundingDecision](../classes/FundingDecision.md) | [outcome](../slots/outcome.md) | range | [Concept](../classes/Concept.md) |
| [CostComponent](../classes/CostComponent.md) | [costType](../slots/costType.md) | range | [Concept](../classes/Concept.md) |
| [CostComponent](../classes/CostComponent.md) | [costBasis](../slots/costBasis.md) | range | [Concept](../classes/Concept.md) |
| [Agreement](../classes/Agreement.md) | [agreementType](../slots/agreementType.md) | range | [Concept](../classes/Concept.md) |
| [Agreement](../classes/Agreement.md) | [status](../slots/status.md) | range | [Concept](../classes/Concept.md) |
| [AccessProvision](../classes/AccessProvision.md) | [status](../slots/status.md) | range | [Concept](../classes/Concept.md) |






## See Also

* [https://www.w3.org/2009/08/skos-reference/skos.rdf](https://www.w3.org/2009/08/skos-reference/skos.rdf)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | skos:Concept |
| native | ramo:Concept |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Concept
description: An idea or notion; a unit of thought.
title: Concept
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2009/08/skos-reference/skos.rdf
class_uri: skos:Concept

```
</details>

### Induced

<details>
```yaml
name: Concept
description: An idea or notion; a unit of thought.
title: Concept
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2009/08/skos-reference/skos.rdf
class_uri: skos:Concept

```
</details>