# Enum: FundingFallbackChoice 



URI: [FundingFallbackChoice](../enums/FundingFallbackChoice.md)

## Permissible Values

| Value | Meaning | Description |
| --- | --- | --- |
| continue without funding | ramo:continueWithoutFunding | The applicant is willing to proceed without the requested funding |
| withdraw if not funded | ramo:withdrawIfNotFunded | The applicant wishes to withdraw the affected request or item if funding is r... |









## Identifier and Mapping Information







### Schema Source


* from schema: https://w3id.org/ramo/






## LinkML Source

<details>
```yaml
name: FundingFallbackChoice
from_schema: https://w3id.org/ramo/
rank: 1000
permissible_values:
  continue without funding:
    text: continue without funding
    description: The applicant is willing to proceed without the requested funding.
    meaning: ramo:continueWithoutFunding
    title: Continue without funding
  withdraw if not funded:
    text: withdraw if not funded
    description: The applicant wishes to withdraw the affected request or item if
      funding is refused.
    meaning: ramo:withdrawIfNotFunded
    title: Withdraw if not funded

```
</details>
