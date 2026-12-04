

# Class: Agent (Agent) 


_An agent acting in the recorded context._





URI: [foaf:Agent](http://xmlns.com/foaf/0.1/Agent)






```mermaid
 classDiagram
    class Agent
    click Agent href "../Agent"
      
```




<!-- no inheritance hierarchy -->


## Slots

| Name | Cardinality and Range | Description | Inheritance |
| ---  | --- | --- | --- |





## Usages

| used by | used in | type | used |
| ---  | --- | --- | --- |
| [AccessChannel](../classes/AccessChannel.md) | [operatedBy](../slots/operatedBy.md) | range | [Agent](../classes/Agent.md) |
| [AccessDecision](../classes/AccessDecision.md) | [responsibleAgent](../slots/responsibleAgent.md) | range | [Agent](../classes/Agent.md) |
| [FundingDecision](../classes/FundingDecision.md) | [referenceIssuer](../slots/referenceIssuer.md) | range | [Agent](../classes/Agent.md) |
| [Quotation](../classes/Quotation.md) | [issuer](../slots/issuer.md) | range | [Agent](../classes/Agent.md) |
| [Invoice](../classes/Invoice.md) | [billedParty](../slots/billedParty.md) | range | [Agent](../classes/Agent.md) |
| [Invoice](../classes/Invoice.md) | [issuer](../slots/issuer.md) | range | [Agent](../classes/Agent.md) |
| [Agreement](../classes/Agreement.md) | [supplyingParty](../slots/supplyingParty.md) | range | [Agent](../classes/Agent.md) |
| [Agreement](../classes/Agreement.md) | [receivingParty](../slots/receivingParty.md) | range | [Agent](../classes/Agent.md) |
| [File](../classes/File.md) | [qualificationHolder](../slots/qualificationHolder.md) | range | [Agent](../classes/Agent.md) |






## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/




## Mappings

| Mapping Type | Mapped Value |
| ---  | ---  |
| self | foaf:Agent |
| native | ramo:Agent |







## LinkML Source

<!-- TODO: investigate https://stackoverflow.com/questions/37606292/how-to-create-tabbed-code-blocks-in-mkdocs-or-sphinx -->

### Direct

<details>
```yaml
name: Agent
description: An agent acting in the recorded context.
title: Agent
from_schema: https://w3id.org/ramo/
class_uri: foaf:Agent

```
</details>

### Induced

<details>
```yaml
name: Agent
description: An agent acting in the recorded context.
title: Agent
from_schema: https://w3id.org/ramo/
class_uri: foaf:Agent

```
</details>