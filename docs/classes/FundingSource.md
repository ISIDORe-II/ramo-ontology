

# Class: FundingSource (FundingSource) 


_Reference to a source of financial support._





URI: [evorao:FundingSource](https://w3id.org/evorao/FundingSource)






```mermaid
 classDiagram
    class FundingSource
    click FundingSource href "../FundingSource"
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessRequest](../classes/AccessRequest.md) | [preferredFundingSource](../slots/preferredFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [AccessRequest](../classes/AccessRequest.md) | [assignedFundingSource](../slots/assignedFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [RequestedItem](../classes/RequestedItem.md) | [preferredFundingSource](../slots/preferredFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [RequestedItem](../classes/RequestedItem.md) | [assignedFundingSource](../slots/assignedFundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |
| [ProjectContext](../classes/ProjectContext.md) | [projectFunding](../slots/projectFunding.md) | range | [FundingSource](../classes/FundingSource.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [fundingSourceUnderReview](../slots/fundingSourceUnderReview.md) | range | [FundingSource](../classes/FundingSource.md) |
| [FundingDecision](../classes/FundingDecision.md) | [fundingSource](../slots/fundingSource.md) | range | [FundingSource](../classes/FundingSource.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | evorao:FundingSource |
| native | ramo:FundingSource |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: FundingSource
description: Reference to a source of financial support.
title: FundingSource
from_schema: https://w3id.org/ramo/
class_uri: evorao:FundingSource

```
</details>

### Induced

<details>
```yaml
name: FundingSource
description: Reference to a source of financial support.
title: FundingSource
from_schema: https://w3id.org/ramo/
class_uri: evorao:FundingSource

```
</details>