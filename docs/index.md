# Resource Access Management Ontology

Version: **0.1.0-alpha.1**. [OWL/Turtle](../models/owl/ramo.owl.ttl) · [SHACL](../models/subsidiary_models/shacl/ramo.shacl.ttl) · [LinkML YAML](../models/ramo_schema.yaml).

RAMO is an implementation-oriented ontology designed to provide an interoperable semantic model for managing access to resources across independent organisations and systems, regardless of resource type, scientific domain, or access management platform. It enables the representation of resource access requests and their associated management processes while remaining independent of the ontologies used to describe the requested resources.

URI: https://w3id.org/ramo/

Name: RAMO



## Classes

| Class | Description |
| --- | --- |
| [Agent](classes/Agent.md) | An agent (eg. person, group, software or physical artifact). |
| [AlternateName](classes/AlternateName.md) | List of other names for things. |
| [Concept](classes/Concept.md) | An idea or notion; a unit of thought. |
| [Constraint](classes/Constraint.md) | Limitation applied to an Information Concept. |
| [Criterion](classes/Criterion.md) | Condition for evaluation or assessment. |
| [Doi](classes/Doi.md) | A unique string identifier assigned to a digital object, providing a permanent link for reliable citation and access.  The Digital Object Identifier (DOI) is a persistent identifier that is an ISO standard. |
| [Evidence](classes/Evidence.md) | Proof that a Requirement is met. |
| [ExternalRelatedReference](classes/ExternalRelatedReference.md) | A reference that permits to retrieve an item from an external provider. |
| [File](classes/File.md) | Digital document or record stored in a specific format that contains data or information. |
| [FundingSource](classes/FundingSource.md) | A program, grant, or project providing financial support for the access or use of a product or service, either fully or partially. |
| [InformationRequirement](classes/InformationRequirement.md) | Requested data that is to be proven by Evidence. |
| [Instant](classes/Instant.md) | A temporal entity with zero extent or duration |
| [Interval](classes/Interval.md) | A temporal entity with an extent or duration |
| [Invoice](classes/Invoice.md) | An invoice for payment of goods or services. |
| [Organization](classes/Organization.md) | An organization. |
| [Permission](classes/Permission.md) | A Permission describes a type of action that can be performed on an object that is within the scope of a Role, e.g. a Site, Forum, etc. |
| [Person](classes/Person.md) | A person. |
| [Provider](classes/Provider.md) | A provider of products or services, as a specific organization. |
| [Quotation](classes/Quotation.md) | A formal statement of promise (usually provided in response to a request for quotation) by potential supplier to supply goods or services at specified prices and within a specified period. Acceptance of the quotation by the buyer constitutes an agreement binding on both parties. |
| [Role](classes/Role.md) | A Role is a function of a UserAccount within a scope of a particular Forum, Site, etc. |
| [Thing](classes/Thing.md) | The class of OWL individuals. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessChannel](classes/AccessChannel.md) | A means of submitting a request for access to a resource. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessEvaluation](classes/AccessEvaluation.md) | An individual or collective assessment of the possibilities or conditions of access for a request or its items. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessProvision](classes/AccessProvision.md) | The delivery or performance of access to one or more requested resources. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessRequest](classes/AccessRequest.md) | A request for access to one or more resources. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Agreement](classes/Agreement.md) | An agreement between parties concerning one or more specified objects or activities. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CostComponent](classes/CostComponent.md) | A separately identifiable charge with a stated purpose and scope. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[CriterionAssessment](classes/CriterionAssessment.md) | The result of assessing a subject against one stated criterion. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Decision](classes/Decision.md) | A formal determination concerning a defined subject and scope. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[AccessDecision](classes/AccessDecision.md) | A formal decision on whether access is granted for the request or items concerned. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[FundingDecision](classes/FundingDecision.md) | A formal decision on whether financial support is awarded for the scope concerned. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[EvaluationPanel](classes/EvaluationPanel.md) | An identified group of people that assesses a matter collectively. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Message](classes/Message.md) | A communication intended to convey information to a recipient. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Output](classes/Output.md) | A result produced or supplied in the course of an activity. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProjectContext](classes/ProjectContext.md) | Information about a project that explains the purpose of a request. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ProviderFeedback](classes/ProviderFeedback.md) | Feedback supplied by a provider about access it delivered. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[RequestedItem](classes/RequestedItem.md) | A line in an access request identifying one requested resource. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Revision](classes/Revision.md) | An identifiable state of a resource, preserved so that its content can be retrieved or reconstructed. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[UserFeedback](classes/UserFeedback.md) | Feedback supplied by a user about access they received. |
| &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[UserProfile](classes/UserProfile.md) | Supplementary information associated with an account, distinct from the identity of its holder. |
| [UserAccount](classes/UserAccount.md) | A user account in an online community site. |



## Slots

| Slot | Description |
| --- | --- |
| [accessChannel](slots/accessChannel.md) | Channel via which the request was received |
| [accessRequest](slots/accessRequest.md) | Request for which the access is provided |
| [accountHolder](slots/accountHolder.md) | Refers to the foaf:Agent or foaf:Person who owns this sioc:UserAccount |
| [actualCostLine](slots/actualCostLine.md) | Final cost line for an item or Service, shipping, travel, or another stated c... |
| [actualPeriod](slots/actualPeriod.md) | The interval during which the activity took place |
| [agreement](slots/agreement.md) | Agreement associated with this record; the agreement identifies its coverage |
| [agreementDocument](slots/agreementDocument.md) | A file containing the agreement |
| [agreementPeriod](slots/agreementPeriod.md) | Interval during which the agreement applies, if known |
| [agreementType](slots/agreementType.md) | Kind of agreement, such as a service agreement or material transfer agreement |
| [alternateName](slots/alternateName.md) | Any other name under which the entity can be known |
| [amount](slots/amount.md) | Monetary amount for this cost component on the stated cost basis |
| [amountAwarded](slots/amountAwarded.md) | Amount awarded if known, distinct from the amount invoiced or paid |
| [amountPayable](slots/amountPayable.md) | Amount the user is expected to pay for the line after funding, where recorded |
| [applicationMotivation](slots/applicationMotivation.md) | Why the requested services support this project; distinct from the general pr... |
| [assignedFundingSource](slots/assignedFundingSource.md) | Funding source selected for consideration by the receiving infrastructure, no... |
| [assignedProvider](slots/assignedProvider.md) | Provider assigned to deliver this requested item |
| [attachment](slots/attachment.md) | File attached to this record |
| [basedOnDecision](slots/basedOnDecision.md) | Earlier decision taken into account |
| [basedOnEvaluation](slots/basedOnEvaluation.md) | Earlier, separately retained evaluations used to reach this conclusion |
| [billedItemOrProvision](slots/billedItemOrProvision.md) | Provision or requested items being billed |
| [billedParty](slots/billedParty.md) | Who is being billed |
| [body](slots/body.md) | Textual content of the communication or feedback |
| [booleanResult](slots/booleanResult.md) | True or false as defined by the criterion |
| [changeSummary](slots/changeSummary.md) | A brief description of what changed and, if known, why |
| [channelType](slots/channelType.md) | How a request can be made |
| [conclusion](slots/conclusion.md) | The recommendation, such as eligible, ineligible or more information needed |
| [conclusionMethod](slots/conclusionMethod.md) | How a collective conclusion was reached, such as consensus, majority vote or ... |
| [conclusionMethodText](slots/conclusionMethodText.md) | Description of how the conclusion was reached when no controlled term is used |
| [conclusionText](slots/conclusionText.md) | Recommendation recorded in words rather than as a controlled term |
| [consideredVersion](slots/consideredVersion.md) | The specific revision taken into account when preparing this record |
| [considersCriterion](slots/considersCriterion.md) | A stated judgement rule considered in this evaluation |
| [contactPerson](slots/contactPerson.md) | Person to contact about the matter described |
| [content](slots/content.md) | Content of the result when it can be supplied directly as text |
| [contentUrl](slots/contentUrl.md) | The web address or location where the file content is stored and can be acces... |
| [costBasis](slots/costBasis.md) | For example estimated, quoted, invoiced, paid or borne by the provider; do no... |
| [costComponent](slots/costComponent.md) | A separately identified charge associated with the resource or activity |
| [costType](slots/costType.md) | What the cost is for, such as shipping, travel or accommodation |
| [coveredRecord](slots/coveredRecord.md) | Link the items or provisions actually covered, or the whole request if it all... |
| [createdAt](slots/createdAt.md) | Date of creation of the resource |
| [criterion](slots/criterion.md) | See the official CAV definition at the source linked below |
| [criterionAssessment](slots/criterionAssessment.md) | A result recorded for one assessment criterion |
| [criterionLabelAndDefinition](slots/criterionLabelAndDefinition.md) | What is assessed and how to interpret it |
| [currency](slots/currency.md) | The three-letter currency code used to identify a currency, as defined by ISO... |
| [dateIssued](slots/dateIssued.md) | Date of formal issuance of the resource |
| [decisionCondition](slots/decisionCondition.md) | Condition attached to approval or provision |
| [deliveredOutput](slots/deliveredOutput.md) | A result actually delivered through this access, such as a report or data fil... |
| [description](slots/description.md) | An account of the resource |
| [effectiveDate](slots/effectiveDate.md) | Date on which the resource takes effect |
| [eligibilityCriteria](slots/eligibilityCriteria.md) | Conditions under which individuals or organisations may benefit from the fina... |
| [email](slots/email.md) | The email address |
| [endpointURL](slots/endpointURL.md) | The URL used to reach the channel |
| [estimatedCost](slots/estimatedCost.md) | Estimated cost of the whole requested line, including quantity, before fundin... |
| [estimatedCostLine](slots/estimatedCostLine.md) | An itemised estimate identifying the charge and what it covers |
| [evaluates](slots/evaluates.md) | The whole request or selected requested items assessed in this record |
| [evaluationPanel](slots/evaluationPanel.md) | The panel involved in the assessment |
| [evidenceConsidered](slots/evidenceConsidered.md) | Evidence actually used in this assessment; an attachment is not automatically... |
| [exchangeProfile](slots/exchangeProfile.md) | Versioned description of the exchange rules supported by the channel |
| [externalApprovalReference](slots/externalApprovalReference.md) | Reference assigned by an external funder or decision issuer |
| [externalReferenceIRI](slots/externalReferenceIRI.md) | IRI identifying a delivered result kept elsewhere |
| [externalReferenceRecord](slots/externalReferenceRecord.md) | Structured reference to a result held elsewhere |
| [feedbackTarget](slots/feedbackTarget.md) | The Access request, one or more Requested items, a Provision record, or the c... |
| [file](slots/file.md) | File containing or carrying the content described |
| [finalCost](slots/finalCost.md) | Agreed cost of the whole requested line before applying any funding |
| [finalCostLine](slots/finalCostLine.md) | A repeatable billed cost line for an item or Service, shipping, travel, or an... |
| [firstName](slots/firstName.md) | The first name of a person |
| [format](slots/format.md) | The file type or format that indicates how the data within the file is struct... |
| [fulfilledItem](slots/fulfilledItem.md) | Requested item whose fulfilment is documented by this Provision record |
| [fundedAmount](slots/fundedAmount.md) | Amount of agreed funding applied to the whole line, in the same currency as t... |
| [funder](slots/funder.md) | The organization providing the financial support |
| [fundingFallback](slots/fundingFallback.md) | The applicant's stated preference if funding is refused; it does not itself t... |
| [fundingRequested](slots/fundingRequested.md) | Whether financial support is requested |
| [fundingSource](slots/fundingSource.md) | Source to which the decision applies |
| [fundingSourceUnderReview](slots/fundingSourceUnderReview.md) | Source being considered when the evaluation concerns access funding |
| [grantNumber](slots/grantNumber.md) | A formal reference or agreement number assigned by the funding body |
| [hasBeginning](slots/hasBeginning.md) | Beginning of a temporal entity |
| [hasEnd](slots/hasEnd.md) | End of a temporal entity |
| [identifier](slots/identifier.md) | An unambiguous reference to the resource within a given context |
| [informedByEvaluation](slots/informedByEvaluation.md) | Evaluation taken into account in reaching this decision |
| [intendedUse](slots/intendedUse.md) | The purpose for which access is requested, including the research or applicat... |
| [intendedUseDetails](slots/intendedUseDetails.md) | Detail to accompany a term or explain an intended use not yet in the vocabula... |
| [interfaceDescription](slots/interfaceDescription.md) | Where a compatible system can read the ordering API contract |
| [invoice](slots/invoice.md) | An invoice associated with the resource or transaction |
| [inXSDDate](slots/inXSDDate.md) | Position of an instant, expressed using xsd:date |
| [inXSDDateTimeStamp](slots/inXSDDateTimeStamp.md) | Position of an instant, expressed using xsd:dateTimeStamp |
| [iri](slots/iri.md) | International Resource Identifier (IRI) that uniquely identifies or refers to... |
| [issueDate](slots/issueDate.md) | Date of formal issuance of the resource |
| [issuedBy](slots/issuedBy.md) | Account that issues the evaluation |
| [issuer](slots/issuer.md) | Agent responsible for issuing the record |
| [label](slots/label.md) | A human-readable name for the subject |
| [lastName](slots/lastName.md) | The last name of a person |
| [materialConcerned](slots/materialConcerned.md) | Item used, received, analysed or supplied in this particular provision where ... |
| [materialDescription](slots/materialDescription.md) | Local name, description or reference for material used, received, analysed or... |
| [member](slots/member.md) | Account of a member of the evaluation panel |
| [memberOf](slots/memberOf.md) | Indicates that a person is a member of the Organization with no indication of... |
| [message](slots/message.md) | Message linked to this record |
| [modified](slots/modified.md) | Date on which the resource was changed |
| [modifiedBy](slots/modifiedBy.md) | Account responsible for the recorded modification |
| [name](slots/name.md) | A name for some thing |
| [numericResult](slots/numericResult.md) | Number on the scale defined for the criterion |
| [offerDescriptionAtSubmission](slots/offerDescriptionAtSubmission.md) | Complete description of the offer as submitted, held with the request |
| [offerVersionAtSubmission](slots/offerVersionAtSubmission.md) | Immutable reference to the complete offer description that applied when the r... |
| [operatedBy](slots/operatedBy.md) | The agent responsible for operating the resource |
| [otherCoveredObject](slots/otherCoveredObject.md) | Name, description or external reference for an object covered by the agreemen... |
| [outcome](slots/outcome.md) | The formal result recorded for the matter decided |
| [parentRequest](slots/parentRequest.md) | The request of which this request forms a part |
| [participatingOrganisation](slots/participatingOrganisation.md) | Organisation responsible for, or participating in, the project |
| [permission](slots/permission.md) | A Permission assigned to a Role |
| [preferredFundingSource](slots/preferredFundingSource.md) | A source of financial support preferred by the applicant |
| [preferredPeriod](slots/preferredPeriod.md) | The time interval preferred for a planned activity |
| [preservedState](slots/preservedState.md) | Content captured at a particular revision, or the information needed to recon... |
| [previousVersion](slots/previousVersion.md) | The previous version of a resource in a lineage [PAV] |
| [projectContext](slots/projectContext.md) | Project information that explains the purpose of the request |
| [projectFunding](slots/projectFunding.md) | A source funding the applicant's project, distinct from funding requested for... |
| [projectLead](slots/projectLead.md) | Person responsible for the project |
| [projectPeriod](slots/projectPeriod.md) | The planned or actual time interval of the project |
| [proofOfDelivery](slots/proofOfDelivery.md) | A file documenting delivery of the resource or performance of the activity |
| [provider](slots/provider.md) | An organisation providing the resource or access concerned |
| [providerFeedback](slots/providerFeedback.md) | Feedback from the provider about this provision, distinct from the requester'... |
| [qualificationDocument](slots/qualificationDocument.md) | Reusable file documenting qualification or authorisation |
| [qualificationHolder](slots/qualificationHolder.md) | Person or organisation whose qualification or authorisation the file document... |
| [quantity](slots/quantity.md) | Number of units requested, using the unit defined for the offer |
| [quotation](slots/quotation.md) | A quotation setting out the proposed terms or price |
| [rationale](slots/rationale.md) | The reason given for a recorded conclusion or decision |
| [receivingParty](slots/receivingParty.md) | Contracting party receiving what the agreement covers |
| [recipient](slots/recipient.md) | Account to which the message is addressed |
| [recordedAt](slots/recordedAt.md) | Date and time at which the information was recorded |
| [reference](slots/reference.md) | The identifier reference of the connected external item |
| [referenceIssuer](slots/referenceIssuer.md) | Who issued the external approval reference; not necessarily the infrastructur... |
| [referenceLabel](slots/referenceLabel.md) | Human-readable label informing what this reference is about |
| [referenceProviderName](slots/referenceProviderName.md) | The name for the reference provider |
| [referenceProviderPrefix](slots/referenceProviderPrefix.md) | The url prefix that once completed with the reference will lead to the linked... |
| [relatedPublication](slots/relatedPublication.md) | Publication relevant to the project, referenced by DOI; not necessarily a res... |
| [requestedItem](slots/requestedItem.md) | A requested line item included in or covered by the record |
| [requestedResource](slots/requestedResource.md) | IRI of the resource requested |
| [requestSpecificRequirement](slots/requestSpecificRequirement.md) | A structured information requirement for this requested item |
| [researcherStatus](slots/researcherStatus.md) | Career or researcher category, when needed to assess or report access |
| [responseFormat](slots/responseFormat.md) | Form of response expected for the criterion, such as a Boolean answer or a nu... |
| [responseGuidance](slots/responseGuidance.md) | Meaning of true and false, or bounds and direction of the rating scale used f... |
| [responsibleAgent](slots/responsibleAgent.md) | Person, organisation or panel responsible in the decision-maker role |
| [resultingPublication](slots/resultingPublication.md) | A DOI reference for a publication arising from the access, distinct from a pu... |
| [reviewAuthor](slots/reviewAuthor.md) | Account that provided the feedback |
| [reviewDate](slots/reviewDate.md) | Date or date-time when the review was created |
| [revisionHistory](slots/revisionHistory.md) | A recorded revision from which an earlier state of the resource can be retrie... |
| [role](slots/role.md) | A Role that this UserAccount has |
| [scientificBackground](slots/scientificBackground.md) | Relevant areas of background or expertise where needed; does not duplicate ba... |
| [scope](slots/scope.md) | The resource or resources to which the subject applies |
| [sender](slots/sender.md) | Account that sent the message |
| [sentAt](slots/sentAt.md) | When the message was sent |
| [specificNeed](slots/specificNeed.md) | A need or adaptation expressed for the resource or activity concerned |
| [status](slots/status.md) | The current operational or administrative state of the resource |
| [submittedAt](slots/submittedAt.md) | Date of submission of the resource |
| [subRequest](slots/subRequest.md) | A subsidiary request forming part of this request |
| [supplyingParty](slots/supplyingParty.md) | Contracting party supplying what the agreement covers |
| [templateUsed](slots/templateUsed.md) | The exact version used to generate the document |
| [title](slots/title.md) | A name given to the resource |
| [userAccount](slots/userAccount.md) | Account under which the submission was made |
| [userProfile](slots/userProfile.md) | Profile containing supplementary information associated with the account |
| [validityPeriod](slots/validityPeriod.md) | The interval during which the resource is valid |
| [version](slots/version.md) | The version indicator (name or identifier) of a resource |


## Enumerations

| Enumeration | Description |
| --- | --- |
| [FundingFallbackChoice](enums/FundingFallbackChoice.md) |  |
| [KnownAccessChannelType](enums/KnownAccessChannelType.md) |  |
| [ManagedAccountState](enums/ManagedAccountState.md) |  |


## Types

| Type | Description |
| --- | --- |
| [Boolean](types/Boolean.md) | A binary (true or false) value |
| [Curie](types/Curie.md) | a compact URI |
| [Date](types/Date.md) | a date (year, month and day) in an idealized calendar |
| [DateOrDatetime](types/DateOrDatetime.md) | Either a date or a datetime |
| [Datetime](types/Datetime.md) | The combination of a date and time |
| [Decimal](types/Decimal.md) | A real number with arbitrary precision that conforms to the xsd:decimal speci... |
| [Double](types/Double.md) | A real number that conforms to the xsd:double specification |
| [ExternalIri](types/ExternalIri.md) | An external RDF IRI, not a string or a blank node |
| [Float](types/Float.md) | A real number that conforms to the xsd:float specification |
| [Integer](types/Integer.md) | An integer |
| [Jsonpath](types/Jsonpath.md) | A string encoding a JSON Path |
| [Jsonpointer](types/Jsonpointer.md) | A string encoding a JSON Pointer |
| [Ncname](types/Ncname.md) | Prefix part of CURIE |
| [Nodeidentifier](types/Nodeidentifier.md) | A URI, CURIE or BNODE that represents a node in a model |
| [Objectidentifier](types/Objectidentifier.md) | A URI or CURIE that represents an object in the model |
| [Sparqlpath](types/Sparqlpath.md) | A string encoding a SPARQL Property Path |
| [String](types/String.md) | A character string |
| [Time](types/Time.md) | A time object represents a (local) time of day, independent of any particular... |
| [TimestampWithOffset](types/TimestampWithOffset.md) |  |
| [Uri](types/Uri.md) | a complete URI |
| [Uriorcurie](types/Uriorcurie.md) | a URI or a CURIE |


## Subsets

| Subset | Description |
| --- | --- |
