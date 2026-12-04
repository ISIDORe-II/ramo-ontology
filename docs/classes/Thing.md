

# Class: Thing (Thing) 


_The class of OWL individuals._





URI: [owl:Thing](http://www.w3.org/2002/07/owl#Thing)






```mermaid
 classDiagram
    class Thing
    click Thing href "../Thing"
      Thing <|-- AccessRequest
        click AccessRequest href "../AccessRequest"
      Thing <|-- RequestedItem
        click RequestedItem href "../RequestedItem"
      Thing <|-- ProjectContext
        click ProjectContext href "../ProjectContext"
      Thing <|-- AccessChannel
        click AccessChannel href "../AccessChannel"
      Thing <|-- Revision
        click Revision href "../Revision"
      Thing <|-- UserProfile
        click UserProfile href "../UserProfile"
      Thing <|-- EvaluationPanel
        click EvaluationPanel href "../EvaluationPanel"
      Thing <|-- AccessEvaluation
        click AccessEvaluation href "../AccessEvaluation"
      Thing <|-- CriterionAssessment
        click CriterionAssessment href "../CriterionAssessment"
      Thing <|-- Decision
        click Decision href "../Decision"
      Thing <|-- CostComponent
        click CostComponent href "../CostComponent"
      Thing <|-- Agreement
        click Agreement href "../Agreement"
      Thing <|-- Message
        click Message href "../Message"
      Thing <|-- AccessProvision
        click AccessProvision href "../AccessProvision"
      Thing <|-- Output
        click Output href "../Output"
      Thing <|-- UserFeedback
        click UserFeedback href "../UserFeedback"
      Thing <|-- ProviderFeedback
        click ProviderFeedback href "../ProviderFeedback"
      
      
```





## Inheritance
* **Thing**
    * [AccessRequest](../classes/AccessRequest.md)
    * [RequestedItem](../classes/RequestedItem.md)
    * [ProjectContext](../classes/ProjectContext.md)
    * [AccessChannel](../classes/AccessChannel.md)
    * [Revision](../classes/Revision.md)
    * [UserProfile](../classes/UserProfile.md)
    * [EvaluationPanel](../classes/EvaluationPanel.md)
    * [AccessEvaluation](../classes/AccessEvaluation.md)
    * [CriterionAssessment](../classes/CriterionAssessment.md)
    * [Decision](../classes/Decision.md)
    * [CostComponent](../classes/CostComponent.md)
    * [Agreement](../classes/Agreement.md)
    * [Message](../classes/Message.md)
    * [AccessProvision](../classes/AccessProvision.md)
    * [Output](../classes/Output.md)
    * [UserFeedback](../classes/UserFeedback.md)
    * [ProviderFeedback](../classes/ProviderFeedback.md)



## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [Revision](../classes/Revision.md) | [preservedState](../slots/preservedState.md) | range | [Thing](../classes/Thing.md) |
| [Role](../classes/Role.md) | [scope](../slots/scope.md) | range | [Thing](../classes/Thing.md) |
| [AccessEvaluation](../classes/AccessEvaluation.md) | [evaluates](../slots/evaluates.md) | range | [Thing](../classes/Thing.md) |
| [Decision](../classes/Decision.md) | [scope](../slots/scope.md) | range | [Thing](../classes/Thing.md) |
| [AccessDecision](../classes/AccessDecision.md) | [scope](../slots/scope.md) | range | [Thing](../classes/Thing.md) |
| [AccessDecision](../classes/AccessDecision.md) | [decisionCondition](../slots/decisionCondition.md) | range | [Thing](../classes/Thing.md) |
| [FundingDecision](../classes/FundingDecision.md) | [scope](../slots/scope.md) | range | [Thing](../classes/Thing.md) |
| [CostComponent](../classes/CostComponent.md) | [scope](../slots/scope.md) | range | [Thing](../classes/Thing.md) |
| [Invoice](../classes/Invoice.md) | [billedItemOrProvision](../slots/billedItemOrProvision.md) | range | [Thing](../classes/Thing.md) |
| [Agreement](../classes/Agreement.md) | [coveredRecord](../slots/coveredRecord.md) | range | [Thing](../classes/Thing.md) |
| [AccessProvision](../classes/AccessProvision.md) | [materialConcerned](../slots/materialConcerned.md) | range | [Thing](../classes/Thing.md) |
| [UserFeedback](../classes/UserFeedback.md) | [feedbackTarget](../slots/feedbackTarget.md) | range | [Thing](../classes/Thing.md) |






## See Also

* [https://www.w3.org/2002/07/owl](https://www.w3.org/2002/07/owl)

## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | owl:Thing |
| native | ramo:Thing |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Thing
description: The class of OWL individuals.
title: Thing
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2002/07/owl
class_uri: owl:Thing

```
</details>

### Induced

<details>
```yaml
name: Thing
description: The class of OWL individuals.
title: Thing
from_schema: https://w3id.org/ramo/
see_also:
- https://www.w3.org/2002/07/owl
class_uri: owl:Thing

```
</details>