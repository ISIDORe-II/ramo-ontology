# Auto generated from ramo_schema.yaml by pythongen.py version: 0.0.1
# Schema: RAMO
#
# id: https://w3id.org/ramo/
# description: RAMO is an implementation-oriented ontology designed to provide an interoperable semantic model for managing access to resources across independent organisations and systems, regardless of resource type, scientific domain, or access management platform. It enables the representation of resource access requests and their associated management processes while remaining independent of the ontologies used to describe the requested resources.
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Date, DateOrDatetime, Datetime, Decimal, String, Uri
from linkml_runtime.utils.metamodelcore import Bool, Decimal, URI, XSDDate, XSDDateTime

metamodel_version = "1.7.0"
version = "0.1.0-alpha.1"

# Namespaces
CAV = CurieNamespace('cav', 'http://data.europa.eu/2sa/cav#')
CV = CurieNamespace('cv', 'http://data.europa.eu/m8g/')
DCAT = CurieNamespace('dcat', 'http://www.w3.org/ns/dcat#')
DCT = CurieNamespace('dct', 'http://purl.org/dc/terms/')
EVORAO = CurieNamespace('evorao', 'https://w3id.org/evorao/')
FOAF = CurieNamespace('foaf', 'http://xmlns.com/foaf/0.1/')
FRAPO = CurieNamespace('frapo', 'http://purl.org/cerif/frapo/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
ODRL = CurieNamespace('odrl', 'http://www.w3.org/ns/odrl/2/')
ORG = CurieNamespace('org', 'http://www.w3.org/ns/org#')
OWL = CurieNamespace('owl', 'http://www.w3.org/2002/07/owl#')
RAMO = CurieNamespace('ramo', 'https://w3id.org/ramo/')
RDFS = CurieNamespace('rdfs', 'http://www.w3.org/2000/01/rdf-schema#')
SH = CurieNamespace('sh', 'http://www.w3.org/ns/shacl#')
SIOC = CurieNamespace('sioc', 'http://rdfs.org/sioc/ns#')
SIOCA = CurieNamespace('sioca', 'http://rdfs.org/sioc/access#')
SKOS = CurieNamespace('skos', 'http://www.w3.org/2004/02/skos/core#')
TIME = CurieNamespace('time', 'http://www.w3.org/2006/time#')
XSD = CurieNamespace('xsd', 'http://www.w3.org/2001/XMLSchema#')
DEFAULT_ = RAMO


# Types
class ExternalIri(Uri):
    """ An external RDF IRI, not a string or a blank node. """
    type_class_uri = RDFS["Resource"]
    type_class_curie = "rdfs:Resource"
    type_name = "externalIri"
    type_model_uri = RAMO.ExternalIri


class TimestampWithOffset(Datetime):
    type_class_uri = XSD["dateTimeStamp"]
    type_class_curie = "xsd:dateTimeStamp"
    type_name = "timestampWithOffset"
    type_model_uri = RAMO.TimestampWithOffset


# Class references



class Thing(YAMLRoot):
    """
    The class of OWL individuals.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = OWL["Thing"]
    class_class_curie: ClassVar[str] = "owl:Thing"
    class_name: ClassVar[str] = "Thing"
    class_model_uri: ClassVar[URIRef] = RAMO.Thing


@dataclass(repr=False)
class AccessRequest(Thing):
    """
    A request for access to one or more resources.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["AccessRequest"]
    class_class_curie: ClassVar[str] = "ramo:AccessRequest"
    class_name: ClassVar[str] = "AccessRequest"
    class_model_uri: ClassVar[URIRef] = RAMO.AccessRequest

    identifier: str = None
    userAccount: Union[dict, "UserAccount"] = None
    requestedItem: Union[Union[dict, "RequestedItem"], list[Union[dict, "RequestedItem"]]] = None
    projectContext: Union[dict, "ProjectContext"] = None
    submittedAt: Union[str, XSDDateTime] = None
    provider: Union[Union[dict, "Provider"], list[Union[dict, "Provider"]]] = None
    preferredPeriod: Optional[Union[dict, "Interval"]] = None
    applicationMotivation: Optional[str] = None
    status: Optional[Union[dict, "Concept"]] = None
    parentRequest: Optional[Union[dict, "AccessRequest"]] = None
    subRequest: Optional[Union[Union[dict, "AccessRequest"], list[Union[dict, "AccessRequest"]]]] = empty_list()
    createdAt: Optional[Union[str, XSDDateTime]] = None
    modified: Optional[Union[str, XSDDateTime]] = None
    modifiedBy: Optional[Union[dict, "UserAccount"]] = None
    revisionHistory: Optional[Union[Union[dict, "Revision"], list[Union[dict, "Revision"]]]] = empty_list()
    message: Optional[Union[Union[dict, "Message"], list[Union[dict, "Message"]]]] = empty_list()
    attachment: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    qualificationDocument: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    agreement: Optional[Union[Union[dict, "Agreement"], list[Union[dict, "Agreement"]]]] = empty_list()
    proofOfDelivery: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    costComponent: Optional[Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]]] = empty_list()
    fundingRequested: Optional[Union[bool, Bool]] = None
    preferredFundingSource: Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]] = empty_list()
    assignedFundingSource: Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]] = empty_list()
    fundingFallback: Optional[Union[dict, "Concept"]] = None
    accessChannel: Optional[Union[dict, "AccessChannel"]] = None
    quotation: Optional[Union[Union[dict, "Quotation"], list[Union[dict, "Quotation"]]]] = empty_list()
    invoice: Optional[Union[Union[dict, "Invoice"], list[Union[dict, "Invoice"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.identifier):
            self.MissingRequiredField("identifier")
        if not isinstance(self.identifier, str):
            self.identifier = str(self.identifier)

        if self._is_empty(self.userAccount):
            self.MissingRequiredField("userAccount")
        if not isinstance(self.userAccount, UserAccount):
            self.userAccount = UserAccount(**as_dict(self.userAccount))

        if self._is_empty(self.requestedItem):
            self.MissingRequiredField("requestedItem")
        self._normalize_inlined_as_dict(slot_name="requestedItem", slot_type=RequestedItem, key_name="requestedResource", keyed=False)

        if self._is_empty(self.projectContext):
            self.MissingRequiredField("projectContext")
        if not isinstance(self.projectContext, ProjectContext):
            self.projectContext = ProjectContext(**as_dict(self.projectContext))

        if self._is_empty(self.submittedAt):
            self.MissingRequiredField("submittedAt")
        if not isinstance(self.submittedAt, XSDDateTime):
            self.submittedAt = XSDDateTime(self.submittedAt)

        if self._is_empty(self.provider):
            self.MissingRequiredField("provider")
        if not isinstance(self.provider, list):
            self.provider = [self.provider] if self.provider is not None else []
        self.provider = [v if isinstance(v, Provider) else Provider(**as_dict(v)) for v in self.provider]

        if self.preferredPeriod is not None and not isinstance(self.preferredPeriod, Interval):
            self.preferredPeriod = Interval(**as_dict(self.preferredPeriod))

        if self.applicationMotivation is not None and not isinstance(self.applicationMotivation, str):
            self.applicationMotivation = str(self.applicationMotivation)

        if self.status is not None and not isinstance(self.status, Concept):
            self.status = Concept()

        if self.parentRequest is not None and not isinstance(self.parentRequest, AccessRequest):
            self.parentRequest = AccessRequest(**as_dict(self.parentRequest))

        self._normalize_inlined_as_dict(slot_name="subRequest", slot_type=AccessRequest, key_name="identifier", keyed=False)

        if self.createdAt is not None and not isinstance(self.createdAt, XSDDateTime):
            self.createdAt = XSDDateTime(self.createdAt)

        if self.modified is not None and not isinstance(self.modified, XSDDateTime):
            self.modified = XSDDateTime(self.modified)

        if self.modifiedBy is not None and not isinstance(self.modifiedBy, UserAccount):
            self.modifiedBy = UserAccount(**as_dict(self.modifiedBy))

        self._normalize_inlined_as_dict(slot_name="revisionHistory", slot_type=Revision, key_name="version", keyed=False)

        self._normalize_inlined_as_dict(slot_name="message", slot_type=Message, key_name="sender", keyed=False)

        self._normalize_inlined_as_dict(slot_name="attachment", slot_type=File, key_name="name", keyed=False)

        self._normalize_inlined_as_dict(slot_name="qualificationDocument", slot_type=File, key_name="name", keyed=False)

        if not isinstance(self.agreement, list):
            self.agreement = [self.agreement] if self.agreement is not None else []
        self.agreement = [v if isinstance(v, Agreement) else Agreement(**as_dict(v)) for v in self.agreement]

        self._normalize_inlined_as_dict(slot_name="proofOfDelivery", slot_type=File, key_name="name", keyed=False)

        self._normalize_inlined_as_dict(slot_name="costComponent", slot_type=CostComponent, key_name="costType", keyed=False)

        if self.fundingRequested is not None and not isinstance(self.fundingRequested, Bool):
            self.fundingRequested = Bool(self.fundingRequested)

        self._normalize_inlined_as_dict(slot_name="preferredFundingSource", slot_type=FundingSource, key_name="title", keyed=False)

        self._normalize_inlined_as_dict(slot_name="assignedFundingSource", slot_type=FundingSource, key_name="title", keyed=False)

        if self.fundingFallback is not None and not isinstance(self.fundingFallback, Concept):
            self.fundingFallback = Concept()

        if self.accessChannel is not None and not isinstance(self.accessChannel, AccessChannel):
            self.accessChannel = AccessChannel(**as_dict(self.accessChannel))

        self._normalize_inlined_as_dict(slot_name="quotation", slot_type=Quotation, key_name="requestedItem", keyed=False)

        self._normalize_inlined_as_dict(slot_name="invoice", slot_type=Invoice, key_name="identifier", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RequestedItem(Thing):
    """
    A line in an access request identifying one requested resource.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["RequestedItem"]
    class_class_curie: ClassVar[str] = "ramo:RequestedItem"
    class_name: ClassVar[str] = "RequestedItem"
    class_model_uri: ClassVar[URIRef] = RAMO.RequestedItem

    requestedResource: Union[str, ExternalIri] = None
    preferredFundingSource: Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]] = empty_list()
    assignedProvider: Optional[Union[Union[dict, "Provider"], list[Union[dict, "Provider"]]]] = empty_list()
    status: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()
    estimatedCost: Optional[Decimal] = None
    finalCost: Optional[Decimal] = None
    quantity: Optional[Decimal] = None
    offerVersionAtSubmission: Optional[Union[str, ExternalIri]] = None
    fundingRequested: Optional[Union[bool, Bool]] = None
    assignedFundingSource: Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]] = empty_list()
    agreement: Optional[Union[Union[dict, "Agreement"], list[Union[dict, "Agreement"]]]] = empty_list()
    proofOfDelivery: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    fundingFallback: Optional[Union[dict, "Concept"]] = None
    costComponent: Optional[Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]]] = empty_list()
    fundedAmount: Optional[Decimal] = None
    amountPayable: Optional[Decimal] = None
    currency: Optional[str] = "EUR"
    specificNeed: Optional[Union[str, list[str]]] = empty_list()
    requestSpecificRequirement: Optional[Union[Union[dict, "InformationRequirement"], list[Union[dict, "InformationRequirement"]]]] = empty_list()
    offerDescriptionAtSubmission: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.requestedResource):
            self.MissingRequiredField("requestedResource")
        if not isinstance(self.requestedResource, ExternalIri):
            self.requestedResource = ExternalIri(self.requestedResource)

        self._normalize_inlined_as_dict(slot_name="preferredFundingSource", slot_type=FundingSource, key_name="title", keyed=False)

        if not isinstance(self.assignedProvider, list):
            self.assignedProvider = [self.assignedProvider] if self.assignedProvider is not None else []
        self.assignedProvider = [v if isinstance(v, Provider) else Provider(**as_dict(v)) for v in self.assignedProvider]

        if not isinstance(self.status, list):
            self.status = [self.status] if self.status is not None else []
        self.status = [v if isinstance(v, Concept) else Concept(**as_dict(v)) for v in self.status]

        if self.estimatedCost is not None and not isinstance(self.estimatedCost, Decimal):
            self.estimatedCost = Decimal(self.estimatedCost)

        if self.finalCost is not None and not isinstance(self.finalCost, Decimal):
            self.finalCost = Decimal(self.finalCost)

        if self.quantity is not None and not isinstance(self.quantity, Decimal):
            self.quantity = Decimal(self.quantity)

        if self.offerVersionAtSubmission is not None and not isinstance(self.offerVersionAtSubmission, ExternalIri):
            self.offerVersionAtSubmission = ExternalIri(self.offerVersionAtSubmission)

        if self.fundingRequested is not None and not isinstance(self.fundingRequested, Bool):
            self.fundingRequested = Bool(self.fundingRequested)

        self._normalize_inlined_as_dict(slot_name="assignedFundingSource", slot_type=FundingSource, key_name="title", keyed=False)

        if not isinstance(self.agreement, list):
            self.agreement = [self.agreement] if self.agreement is not None else []
        self.agreement = [v if isinstance(v, Agreement) else Agreement(**as_dict(v)) for v in self.agreement]

        self._normalize_inlined_as_dict(slot_name="proofOfDelivery", slot_type=File, key_name="name", keyed=False)

        if self.fundingFallback is not None and not isinstance(self.fundingFallback, Concept):
            self.fundingFallback = Concept()

        self._normalize_inlined_as_dict(slot_name="costComponent", slot_type=CostComponent, key_name="costType", keyed=False)

        if self.fundedAmount is not None and not isinstance(self.fundedAmount, Decimal):
            self.fundedAmount = Decimal(self.fundedAmount)

        if self.amountPayable is not None and not isinstance(self.amountPayable, Decimal):
            self.amountPayable = Decimal(self.amountPayable)

        if self.currency is not None and not isinstance(self.currency, str):
            self.currency = str(self.currency)

        if not isinstance(self.specificNeed, list):
            self.specificNeed = [self.specificNeed] if self.specificNeed is not None else []
        self.specificNeed = [v if isinstance(v, str) else str(v) for v in self.specificNeed]

        if not isinstance(self.requestSpecificRequirement, list):
            self.requestSpecificRequirement = [self.requestSpecificRequirement] if self.requestSpecificRequirement is not None else []
        self.requestSpecificRequirement = [v if isinstance(v, InformationRequirement) else InformationRequirement(**as_dict(v)) for v in self.requestSpecificRequirement]

        if self.offerDescriptionAtSubmission is not None and not isinstance(self.offerDescriptionAtSubmission, str):
            self.offerDescriptionAtSubmission = str(self.offerDescriptionAtSubmission)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProjectContext(Thing):
    """
    Information about a project that explains the purpose of a request.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["ProjectContext"]
    class_class_curie: ClassVar[str] = "ramo:ProjectContext"
    class_name: ClassVar[str] = "ProjectContext"
    class_model_uri: ClassVar[URIRef] = RAMO.ProjectContext

    title: str = None
    description: str = None
    participatingOrganisation: Optional[Union[Union[dict, "Organization"], list[Union[dict, "Organization"]]]] = empty_list()
    projectPeriod: Optional[Union[dict, "Interval"]] = None
    projectFunding: Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]] = empty_list()
    relatedPublication: Optional[Union[Union[dict, "Doi"], list[Union[dict, "Doi"]]]] = empty_list()
    projectLead: Optional[Union[dict, "Person"]] = None
    intendedUse: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()
    intendedUseDetails: Optional[str] = None
    alternateName: Optional[Union[Union[dict, "AlternateName"], list[Union[dict, "AlternateName"]]]] = empty_list()
    iri: Optional[Union[Union[str, URI], list[Union[str, URI]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.participatingOrganisation, list):
            self.participatingOrganisation = [self.participatingOrganisation] if self.participatingOrganisation is not None else []
        self.participatingOrganisation = [v if isinstance(v, Organization) else Organization(**as_dict(v)) for v in self.participatingOrganisation]

        if self.projectPeriod is not None and not isinstance(self.projectPeriod, Interval):
            self.projectPeriod = Interval(**as_dict(self.projectPeriod))

        self._normalize_inlined_as_dict(slot_name="projectFunding", slot_type=FundingSource, key_name="title", keyed=False)

        self._normalize_inlined_as_dict(slot_name="relatedPublication", slot_type=Doi, key_name="title", keyed=False)

        if self.projectLead is not None and not isinstance(self.projectLead, Person):
            self.projectLead = Person(**as_dict(self.projectLead))

        if not isinstance(self.intendedUse, list):
            self.intendedUse = [self.intendedUse] if self.intendedUse is not None else []
        self.intendedUse = [v if isinstance(v, Concept) else Concept(**as_dict(v)) for v in self.intendedUse]

        if self.intendedUseDetails is not None and not isinstance(self.intendedUseDetails, str):
            self.intendedUseDetails = str(self.intendedUseDetails)

        self._normalize_inlined_as_dict(slot_name="alternateName", slot_type=AlternateName, key_name="title", keyed=False)

        if not isinstance(self.iri, list):
            self.iri = [self.iri] if self.iri is not None else []
        self.iri = [v if isinstance(v, URI) else URI(v) for v in self.iri]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AccessChannel(Thing):
    """
    A means of submitting a request for access to a resource.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["AccessChannel"]
    class_class_curie: ClassVar[str] = "ramo:AccessChannel"
    class_name: ClassVar[str] = "AccessChannel"
    class_model_uri: ClassVar[URIRef] = RAMO.AccessChannel

    channelType: Union[dict, "Concept"] = None
    endpointURL: Union[str, ExternalIri] = None
    operatedBy: Union[dict, "Agent"] = None
    interfaceDescription: Optional[Union[str, ExternalIri]] = None
    exchangeProfile: Optional[Union[Union[str, ExternalIri], list[Union[str, ExternalIri]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.channelType):
            self.MissingRequiredField("channelType")
        if not isinstance(self.channelType, Concept):
            self.channelType = Concept()

        if self._is_empty(self.endpointURL):
            self.MissingRequiredField("endpointURL")
        if not isinstance(self.endpointURL, ExternalIri):
            self.endpointURL = ExternalIri(self.endpointURL)

        if self._is_empty(self.operatedBy):
            self.MissingRequiredField("operatedBy")
        if not isinstance(self.operatedBy, Agent):
            self.operatedBy = Agent()

        if self.interfaceDescription is not None and not isinstance(self.interfaceDescription, ExternalIri):
            self.interfaceDescription = ExternalIri(self.interfaceDescription)

        if not isinstance(self.exchangeProfile, list):
            self.exchangeProfile = [self.exchangeProfile] if self.exchangeProfile is not None else []
        self.exchangeProfile = [v if isinstance(v, ExternalIri) else ExternalIri(v) for v in self.exchangeProfile]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Revision(Thing):
    """
    An identifiable state of a resource, preserved so that its content can be retrieved or reconstructed.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["Revision"]
    class_class_curie: ClassVar[str] = "ramo:Revision"
    class_name: ClassVar[str] = "Revision"
    class_model_uri: ClassVar[URIRef] = RAMO.Revision

    version: str = None
    modified: Union[str, XSDDateTime] = None
    preservedState: Union[dict, Thing] = None
    previousVersion: Optional[Union[dict, "Revision"]] = None
    modifiedBy: Optional[Union[dict, "UserAccount"]] = None
    changeSummary: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, str):
            self.version = str(self.version)

        if self._is_empty(self.modified):
            self.MissingRequiredField("modified")
        if not isinstance(self.modified, XSDDateTime):
            self.modified = XSDDateTime(self.modified)

        if self._is_empty(self.preservedState):
            self.MissingRequiredField("preservedState")
        if not isinstance(self.preservedState, Thing):
            self.preservedState = Thing()

        if self.previousVersion is not None and not isinstance(self.previousVersion, Revision):
            self.previousVersion = Revision(**as_dict(self.previousVersion))

        if self.modifiedBy is not None and not isinstance(self.modifiedBy, UserAccount):
            self.modifiedBy = UserAccount(**as_dict(self.modifiedBy))

        if self.changeSummary is not None and not isinstance(self.changeSummary, str):
            self.changeSummary = str(self.changeSummary)

        super().__post_init__(**kwargs)


class Agent(YAMLRoot):
    """
    An agent (eg. person, group, software or physical artifact).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FOAF["Agent"]
    class_class_curie: ClassVar[str] = "foaf:Agent"
    class_name: ClassVar[str] = "Agent"
    class_model_uri: ClassVar[URIRef] = RAMO.Agent


@dataclass(repr=False)
class Person(YAMLRoot):
    """
    A person.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FOAF["Person"]
    class_class_curie: ClassVar[str] = "foaf:Person"
    class_name: ClassVar[str] = "Person"
    class_model_uri: ClassVar[URIRef] = RAMO.Person

    firstName: Optional[str] = None
    lastName: Optional[str] = None
    memberOf: Optional[Union[Union[dict, "Organization"], list[Union[dict, "Organization"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.firstName is not None and not isinstance(self.firstName, str):
            self.firstName = str(self.firstName)

        if self.lastName is not None and not isinstance(self.lastName, str):
            self.lastName = str(self.lastName)

        if not isinstance(self.memberOf, list):
            self.memberOf = [self.memberOf] if self.memberOf is not None else []
        self.memberOf = [v if isinstance(v, Organization) else Organization(**as_dict(v)) for v in self.memberOf]

        super().__post_init__(**kwargs)


class Organization(YAMLRoot):
    """
    An organization.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FOAF["Organization"]
    class_class_curie: ClassVar[str] = "foaf:Organization"
    class_name: ClassVar[str] = "Organization"
    class_model_uri: ClassVar[URIRef] = RAMO.Organization


class Provider(YAMLRoot):
    """
    A provider of products or services, as a specific organization.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["Provider"]
    class_class_curie: ClassVar[str] = "evorao:Provider"
    class_name: ClassVar[str] = "Provider"
    class_model_uri: ClassVar[URIRef] = RAMO.Provider


@dataclass(repr=False)
class UserAccount(YAMLRoot):
    """
    A user account in an online community site.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SIOC["UserAccount"]
    class_class_curie: ClassVar[str] = "sioc:UserAccount"
    class_name: ClassVar[str] = "UserAccount"
    class_model_uri: ClassVar[URIRef] = RAMO.UserAccount

    accountHolder: Union[dict, Person] = None
    role: Optional[Union[Union[dict, "Role"], list[Union[dict, "Role"]]]] = empty_list()
    status: Optional[Union[dict, "Concept"]] = None
    userProfile: Optional[Union[dict, "UserProfile"]] = None
    email: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.accountHolder):
            self.MissingRequiredField("accountHolder")
        if not isinstance(self.accountHolder, Person):
            self.accountHolder = Person(**as_dict(self.accountHolder))

        self._normalize_inlined_as_dict(slot_name="role", slot_type=Role, key_name="title", keyed=False)

        if self.status is not None and not isinstance(self.status, Concept):
            self.status = Concept()

        if self.userProfile is not None and not isinstance(self.userProfile, UserProfile):
            self.userProfile = UserProfile(**as_dict(self.userProfile))

        if self.email is not None and not isinstance(self.email, str):
            self.email = str(self.email)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserProfile(Thing):
    """
    Supplementary information associated with an account, distinct from the identity of its holder.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["UserProfile"]
    class_class_curie: ClassVar[str] = "ramo:UserProfile"
    class_name: ClassVar[str] = "UserProfile"
    class_model_uri: ClassVar[URIRef] = RAMO.UserProfile

    attachment: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    qualificationDocument: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    researcherStatus: Optional[Union[dict, "Concept"]] = None
    scientificBackground: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_dict(slot_name="attachment", slot_type=File, key_name="name", keyed=False)

        self._normalize_inlined_as_dict(slot_name="qualificationDocument", slot_type=File, key_name="name", keyed=False)

        if self.researcherStatus is not None and not isinstance(self.researcherStatus, Concept):
            self.researcherStatus = Concept()

        if not isinstance(self.scientificBackground, list):
            self.scientificBackground = [self.scientificBackground] if self.scientificBackground is not None else []
        self.scientificBackground = [v if isinstance(v, Concept) else Concept(**as_dict(v)) for v in self.scientificBackground]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Role(YAMLRoot):
    """
    A Role is a function of a UserAccount within a scope of a particular Forum, Site, etc.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SIOC["Role"]
    class_class_curie: ClassVar[str] = "sioc:Role"
    class_name: ClassVar[str] = "Role"
    class_model_uri: ClassVar[URIRef] = RAMO.Role

    title: str = None
    permission: Union[Union[dict, "Permission"], list[Union[dict, "Permission"]]] = None
    scope: Union[Union[dict, Thing], list[Union[dict, Thing]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self._is_empty(self.permission):
            self.MissingRequiredField("permission")
        self._normalize_inlined_as_dict(slot_name="permission", slot_type=Permission, key_name="label", keyed=False)

        if self._is_empty(self.scope):
            self.MissingRequiredField("scope")
        if not isinstance(self.scope, list):
            self.scope = [self.scope] if self.scope is not None else []
        self.scope = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.scope]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Permission(YAMLRoot):
    """
    A Permission describes a type of action that can be performed on an object that is within the scope of a Role,
    e.g. a Site, Forum, etc.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SIOCA["Permission"]
    class_class_curie: ClassVar[str] = "sioca:Permission"
    class_name: ClassVar[str] = "Permission"
    class_model_uri: ClassVar[URIRef] = RAMO.Permission

    label: str = None
    description: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.label):
            self.MissingRequiredField("label")
        if not isinstance(self.label, str):
            self.label = str(self.label)

        if self._is_empty(self.description):
            self.MissingRequiredField("description")
        if not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class EvaluationPanel(Thing):
    """
    An identified group of people that assesses a matter collectively.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["EvaluationPanel"]
    class_class_curie: ClassVar[str] = "ramo:EvaluationPanel"
    class_name: ClassVar[str] = "EvaluationPanel"
    class_model_uri: ClassVar[URIRef] = RAMO.EvaluationPanel

    title: str = None
    member: Union[Union[dict, UserAccount], list[Union[dict, UserAccount]]] = None
    identifier: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self._is_empty(self.member):
            self.MissingRequiredField("member")
        self._normalize_inlined_as_dict(slot_name="member", slot_type=UserAccount, key_name="accountHolder", keyed=False)

        if self.identifier is not None and not isinstance(self.identifier, str):
            self.identifier = str(self.identifier)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AccessEvaluation(Thing):
    """
    An individual or collective assessment of the possibilities or conditions of access for a request or its items.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["AccessEvaluation"]
    class_class_curie: ClassVar[str] = "ramo:AccessEvaluation"
    class_name: ClassVar[str] = "AccessEvaluation"
    class_model_uri: ClassVar[URIRef] = RAMO.AccessEvaluation

    evaluates: Union[Union[dict, Thing], list[Union[dict, Thing]]] = None
    issuedBy: Optional[Union[dict, UserAccount]] = None
    evaluationPanel: Optional[Union[dict, EvaluationPanel]] = None
    considersCriterion: Optional[Union[Union[dict, "Criterion"], list[Union[dict, "Criterion"]]]] = empty_list()
    conclusion: Optional[Union[dict, "Concept"]] = None
    rationale: Optional[str] = None
    basedOnEvaluation: Optional[Union[Union[dict, "AccessEvaluation"], list[Union[dict, "AccessEvaluation"]]]] = empty_list()
    conclusionMethod: Optional[Union[dict, "Concept"]] = None
    dateIssued: Optional[Union[str, XSDDateTime]] = None
    criterionAssessment: Optional[Union[Union[dict, "CriterionAssessment"], list[Union[dict, "CriterionAssessment"]]]] = empty_list()
    consideredVersion: Optional[Union[dict, Revision]] = None
    attachment: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    message: Optional[Union[Union[dict, "Message"], list[Union[dict, "Message"]]]] = empty_list()
    fundingSourceUnderReview: Optional[Union[dict, "FundingSource"]] = None
    evidenceConsidered: Optional[Union[Union[dict, "Evidence"], list[Union[dict, "Evidence"]]]] = empty_list()
    conclusionText: Optional[str] = None
    conclusionMethodText: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.evaluates):
            self.MissingRequiredField("evaluates")
        if not isinstance(self.evaluates, list):
            self.evaluates = [self.evaluates] if self.evaluates is not None else []
        self.evaluates = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.evaluates]

        if self.issuedBy is not None and not isinstance(self.issuedBy, UserAccount):
            self.issuedBy = UserAccount(**as_dict(self.issuedBy))

        if self.evaluationPanel is not None and not isinstance(self.evaluationPanel, EvaluationPanel):
            self.evaluationPanel = EvaluationPanel(**as_dict(self.evaluationPanel))

        self._normalize_inlined_as_dict(slot_name="considersCriterion", slot_type=Criterion, key_name="criterionLabelAndDefinition", keyed=False)

        if self.conclusion is not None and not isinstance(self.conclusion, Concept):
            self.conclusion = Concept()

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        self._normalize_inlined_as_dict(slot_name="basedOnEvaluation", slot_type=AccessEvaluation, key_name="evaluates", keyed=False)

        if self.conclusionMethod is not None and not isinstance(self.conclusionMethod, Concept):
            self.conclusionMethod = Concept()

        if self.dateIssued is not None and not isinstance(self.dateIssued, XSDDateTime):
            self.dateIssued = XSDDateTime(self.dateIssued)

        self._normalize_inlined_as_dict(slot_name="criterionAssessment", slot_type=CriterionAssessment, key_name="criterion", keyed=False)

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, Revision):
            self.consideredVersion = Revision(**as_dict(self.consideredVersion))

        self._normalize_inlined_as_dict(slot_name="attachment", slot_type=File, key_name="name", keyed=False)

        self._normalize_inlined_as_dict(slot_name="message", slot_type=Message, key_name="sender", keyed=False)

        if self.fundingSourceUnderReview is not None and not isinstance(self.fundingSourceUnderReview, FundingSource):
            self.fundingSourceUnderReview = FundingSource(**as_dict(self.fundingSourceUnderReview))

        if not isinstance(self.evidenceConsidered, list):
            self.evidenceConsidered = [self.evidenceConsidered] if self.evidenceConsidered is not None else []
        self.evidenceConsidered = [v if isinstance(v, Evidence) else Evidence(**as_dict(v)) for v in self.evidenceConsidered]

        if self.conclusionText is not None and not isinstance(self.conclusionText, str):
            self.conclusionText = str(self.conclusionText)

        if self.conclusionMethodText is not None and not isinstance(self.conclusionMethodText, str):
            self.conclusionMethodText = str(self.conclusionMethodText)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Criterion(YAMLRoot):
    """
    Condition for evaluation or assessment.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = CV["Criterion"]
    class_class_curie: ClassVar[str] = "cv:Criterion"
    class_name: ClassVar[str] = "Criterion"
    class_model_uri: ClassVar[URIRef] = RAMO.Criterion

    criterionLabelAndDefinition: str = None
    responseFormat: Optional[Union[dict, "Concept"]] = None
    responseGuidance: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.criterionLabelAndDefinition):
            self.MissingRequiredField("criterionLabelAndDefinition")
        if not isinstance(self.criterionLabelAndDefinition, str):
            self.criterionLabelAndDefinition = str(self.criterionLabelAndDefinition)

        if self.responseFormat is not None and not isinstance(self.responseFormat, Concept):
            self.responseFormat = Concept()

        if self.responseGuidance is not None and not isinstance(self.responseGuidance, str):
            self.responseGuidance = str(self.responseGuidance)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CriterionAssessment(Thing):
    """
    The result of assessing a subject against one stated criterion.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["CriterionAssessment"]
    class_class_curie: ClassVar[str] = "ramo:CriterionAssessment"
    class_name: ClassVar[str] = "CriterionAssessment"
    class_model_uri: ClassVar[URIRef] = RAMO.CriterionAssessment

    criterion: Union[dict, Criterion] = None
    booleanResult: Optional[Union[bool, Bool]] = None
    numericResult: Optional[Decimal] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.criterion):
            self.MissingRequiredField("criterion")
        if not isinstance(self.criterion, Criterion):
            self.criterion = Criterion(**as_dict(self.criterion))

        if self.booleanResult is not None and not isinstance(self.booleanResult, Bool):
            self.booleanResult = Bool(self.booleanResult)

        if self.numericResult is not None and not isinstance(self.numericResult, Decimal):
            self.numericResult = Decimal(self.numericResult)

        super().__post_init__(**kwargs)


class Evidence(YAMLRoot):
    """
    Proof that a Requirement is met.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = CV["Evidence"]
    class_class_curie: ClassVar[str] = "cv:Evidence"
    class_name: ClassVar[str] = "Evidence"
    class_model_uri: ClassVar[URIRef] = RAMO.Evidence


class InformationRequirement(YAMLRoot):
    """
    Requested data that is to be proven by Evidence.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = CV["InformationRequirement"]
    class_class_curie: ClassVar[str] = "cv:InformationRequirement"
    class_name: ClassVar[str] = "InformationRequirement"
    class_model_uri: ClassVar[URIRef] = RAMO.InformationRequirement


class Constraint(YAMLRoot):
    """
    Limitation applied to an Information Concept.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = CV["Constraint"]
    class_class_curie: ClassVar[str] = "cv:Constraint"
    class_name: ClassVar[str] = "Constraint"
    class_model_uri: ClassVar[URIRef] = RAMO.Constraint


@dataclass(repr=False)
class Decision(Thing):
    """
    A formal determination concerning a defined subject and scope.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["Decision"]
    class_class_curie: ClassVar[str] = "ramo:Decision"
    class_name: ClassVar[str] = "Decision"
    class_model_uri: ClassVar[URIRef] = RAMO.Decision

    scope: Union[Union[dict, Thing], list[Union[dict, Thing]]] = None
    outcome: Union[dict, "Concept"] = None
    rationale: Optional[str] = None
    informedByEvaluation: Optional[Union[Union[dict, AccessEvaluation], list[Union[dict, AccessEvaluation]]]] = empty_list()
    basedOnDecision: Optional[Union[Union[dict, "Decision"], list[Union[dict, "Decision"]]]] = empty_list()
    consideredVersion: Optional[Union[dict, Revision]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.scope):
            self.MissingRequiredField("scope")
        if not isinstance(self.scope, list):
            self.scope = [self.scope] if self.scope is not None else []
        self.scope = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.scope]

        if self._is_empty(self.outcome):
            self.MissingRequiredField("outcome")
        if not isinstance(self.outcome, Concept):
            self.outcome = Concept()

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        self._normalize_inlined_as_dict(slot_name="informedByEvaluation", slot_type=AccessEvaluation, key_name="evaluates", keyed=False)

        self._normalize_inlined_as_dict(slot_name="basedOnDecision", slot_type=Decision, key_name="scope", keyed=False)

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, Revision):
            self.consideredVersion = Revision(**as_dict(self.consideredVersion))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AccessDecision(Decision):
    """
    A formal decision on whether access is granted for the request or items concerned.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["AccessDecision"]
    class_class_curie: ClassVar[str] = "ramo:AccessDecision"
    class_name: ClassVar[str] = "AccessDecision"
    class_model_uri: ClassVar[URIRef] = RAMO.AccessDecision

    responsibleAgent: Union[Union[dict, Agent], list[Union[dict, Agent]]] = None
    recordedAt: Union[str, XSDDateTime] = None
    scope: Optional[str] = None
    outcome: Optional[str] = None
    informedByEvaluation: Optional[str] = None
    rationale: Optional[str] = None
    decisionCondition: Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]] = empty_list()
    consideredVersion: Optional[str] = None
    basedOnDecision: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.responsibleAgent):
            self.MissingRequiredField("responsibleAgent")
        if not isinstance(self.responsibleAgent, list):
            self.responsibleAgent = [self.responsibleAgent] if self.responsibleAgent is not None else []
        self.responsibleAgent = [v if isinstance(v, Agent) else Agent(**as_dict(v)) for v in self.responsibleAgent]

        if self._is_empty(self.recordedAt):
            self.MissingRequiredField("recordedAt")
        if not isinstance(self.recordedAt, XSDDateTime):
            self.recordedAt = XSDDateTime(self.recordedAt)

        if self._is_empty(self.scope):
            self.MissingRequiredField("scope")
        if not isinstance(self.scope, list):
            self.scope = [self.scope] if self.scope is not None else []
        self.scope = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.scope]

        if self._is_empty(self.outcome):
            self.MissingRequiredField("outcome")
        if not isinstance(self.outcome, Concept):
            self.outcome = Concept()

        if self.scope is not None and not isinstance(self.scope, str):
            self.scope = str(self.scope)

        if self.outcome is not None and not isinstance(self.outcome, str):
            self.outcome = str(self.outcome)

        if self.informedByEvaluation is not None and not isinstance(self.informedByEvaluation, str):
            self.informedByEvaluation = str(self.informedByEvaluation)

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        if not isinstance(self.decisionCondition, list):
            self.decisionCondition = [self.decisionCondition] if self.decisionCondition is not None else []
        self.decisionCondition = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.decisionCondition]

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, str):
            self.consideredVersion = str(self.consideredVersion)

        if self.basedOnDecision is not None and not isinstance(self.basedOnDecision, str):
            self.basedOnDecision = str(self.basedOnDecision)

        self._normalize_inlined_as_dict(slot_name="informedByEvaluation", slot_type=AccessEvaluation, key_name="evaluates", keyed=False)

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, Revision):
            self.consideredVersion = Revision(**as_dict(self.consideredVersion))

        self._normalize_inlined_as_dict(slot_name="basedOnDecision", slot_type=Decision, key_name="scope", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FundingDecision(Decision):
    """
    A formal decision on whether financial support is awarded for the scope concerned.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["FundingDecision"]
    class_class_curie: ClassVar[str] = "ramo:FundingDecision"
    class_name: ClassVar[str] = "FundingDecision"
    class_model_uri: ClassVar[URIRef] = RAMO.FundingDecision

    scope: Optional[str] = None
    outcome: Optional[str] = None
    fundingSource: Optional[Union[dict, "FundingSource"]] = None
    amountAwarded: Optional[Decimal] = None
    externalApprovalReference: Optional[str] = None
    referenceIssuer: Optional[Union[dict, Agent]] = None
    dateIssued: Optional[Union[str, XSDDateTime]] = None
    informedByEvaluation: Optional[str] = None
    rationale: Optional[str] = None
    basedOnDecision: Optional[str] = None
    consideredVersion: Optional[str] = None
    currency: Optional[str] = "EUR"

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.scope):
            self.MissingRequiredField("scope")
        if not isinstance(self.scope, list):
            self.scope = [self.scope] if self.scope is not None else []
        self.scope = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.scope]

        if self._is_empty(self.outcome):
            self.MissingRequiredField("outcome")
        if not isinstance(self.outcome, Concept):
            self.outcome = Concept()

        if self.scope is not None and not isinstance(self.scope, str):
            self.scope = str(self.scope)

        if self.outcome is not None and not isinstance(self.outcome, str):
            self.outcome = str(self.outcome)

        if self.fundingSource is not None and not isinstance(self.fundingSource, FundingSource):
            self.fundingSource = FundingSource(**as_dict(self.fundingSource))

        if self.amountAwarded is not None and not isinstance(self.amountAwarded, Decimal):
            self.amountAwarded = Decimal(self.amountAwarded)

        if self.externalApprovalReference is not None and not isinstance(self.externalApprovalReference, str):
            self.externalApprovalReference = str(self.externalApprovalReference)

        if self.referenceIssuer is not None and not isinstance(self.referenceIssuer, Agent):
            self.referenceIssuer = Agent()

        if self.dateIssued is not None and not isinstance(self.dateIssued, XSDDateTime):
            self.dateIssued = XSDDateTime(self.dateIssued)

        if self.informedByEvaluation is not None and not isinstance(self.informedByEvaluation, str):
            self.informedByEvaluation = str(self.informedByEvaluation)

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        if self.basedOnDecision is not None and not isinstance(self.basedOnDecision, str):
            self.basedOnDecision = str(self.basedOnDecision)

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, str):
            self.consideredVersion = str(self.consideredVersion)

        if self.currency is not None and not isinstance(self.currency, str):
            self.currency = str(self.currency)

        self._normalize_inlined_as_dict(slot_name="informedByEvaluation", slot_type=AccessEvaluation, key_name="evaluates", keyed=False)

        if self.rationale is not None and not isinstance(self.rationale, str):
            self.rationale = str(self.rationale)

        self._normalize_inlined_as_dict(slot_name="basedOnDecision", slot_type=Decision, key_name="scope", keyed=False)

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, Revision):
            self.consideredVersion = Revision(**as_dict(self.consideredVersion))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class FundingSource(YAMLRoot):
    """
    A program, grant, or project providing financial support for the access or use of a product or service, either
    fully or partially.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["FundingSource"]
    class_class_curie: ClassVar[str] = "evorao:FundingSource"
    class_name: ClassVar[str] = "FundingSource"
    class_model_uri: ClassVar[URIRef] = RAMO.FundingSource

    title: str = None
    description: Optional[str] = None
    grantNumber: Optional[str] = None
    funder: Optional[Union[dict, Organization]] = None
    eligibilityCriteria: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.grantNumber is not None and not isinstance(self.grantNumber, str):
            self.grantNumber = str(self.grantNumber)

        if self.funder is not None and not isinstance(self.funder, Organization):
            self.funder = Organization()

        if self.eligibilityCriteria is not None and not isinstance(self.eligibilityCriteria, str):
            self.eligibilityCriteria = str(self.eligibilityCriteria)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Quotation(YAMLRoot):
    """
    A formal statement of promise (usually provided in response to a request for quotation) by potential supplier to
    supply goods or services at specified prices and within a specified period. Acceptance of the quotation by the
    buyer constitutes an agreement binding on both parties.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FRAPO["Quotation"]
    class_class_curie: ClassVar[str] = "frapo:Quotation"
    class_name: ClassVar[str] = "Quotation"
    class_model_uri: ClassVar[URIRef] = RAMO.Quotation

    requestedItem: Union[Union[dict, RequestedItem], list[Union[dict, RequestedItem]]] = None
    estimatedCostLine: Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]] = None
    identifier: str = None
    version: str = None
    issuer: Union[dict, Agent] = None
    consideredVersion: Optional[Union[dict, Revision]] = None
    currency: Optional[str] = "EUR"
    validityPeriod: Optional[Union[dict, "Interval"]] = None
    revisionHistory: Optional[Union[Union[dict, Revision], list[Union[dict, Revision]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.requestedItem):
            self.MissingRequiredField("requestedItem")
        self._normalize_inlined_as_dict(slot_name="requestedItem", slot_type=RequestedItem, key_name="requestedResource", keyed=False)

        if self._is_empty(self.estimatedCostLine):
            self.MissingRequiredField("estimatedCostLine")
        self._normalize_inlined_as_dict(slot_name="estimatedCostLine", slot_type=CostComponent, key_name="costType", keyed=False)

        if self._is_empty(self.identifier):
            self.MissingRequiredField("identifier")
        if not isinstance(self.identifier, str):
            self.identifier = str(self.identifier)

        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, str):
            self.version = str(self.version)

        if self._is_empty(self.issuer):
            self.MissingRequiredField("issuer")
        if not isinstance(self.issuer, Agent):
            self.issuer = Agent()

        if self.consideredVersion is not None and not isinstance(self.consideredVersion, Revision):
            self.consideredVersion = Revision(**as_dict(self.consideredVersion))

        if self.currency is not None and not isinstance(self.currency, str):
            self.currency = str(self.currency)

        if self.validityPeriod is not None and not isinstance(self.validityPeriod, Interval):
            self.validityPeriod = Interval(**as_dict(self.validityPeriod))

        self._normalize_inlined_as_dict(slot_name="revisionHistory", slot_type=Revision, key_name="version", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CostComponent(Thing):
    """
    A separately identifiable charge with a stated purpose and scope.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["CostComponent"]
    class_class_curie: ClassVar[str] = "ramo:CostComponent"
    class_name: ClassVar[str] = "CostComponent"
    class_model_uri: ClassVar[URIRef] = RAMO.CostComponent

    costType: Union[dict, "Concept"] = None
    scope: Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]] = empty_list()
    amount: Optional[Decimal] = None
    costBasis: Optional[Union[dict, "Concept"]] = None
    currency: Optional[str] = "EUR"

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.costType):
            self.MissingRequiredField("costType")
        if not isinstance(self.costType, Concept):
            self.costType = Concept()

        if not isinstance(self.scope, list):
            self.scope = [self.scope] if self.scope is not None else []
        self.scope = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.scope]

        if self.amount is not None and not isinstance(self.amount, Decimal):
            self.amount = Decimal(self.amount)

        if self.costBasis is not None and not isinstance(self.costBasis, Concept):
            self.costBasis = Concept()

        if self.currency is not None and not isinstance(self.currency, str):
            self.currency = str(self.currency)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Invoice(YAMLRoot):
    """
    An invoice for payment of goods or services.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = FRAPO["Invoice"]
    class_class_curie: ClassVar[str] = "frapo:Invoice"
    class_name: ClassVar[str] = "Invoice"
    class_model_uri: ClassVar[URIRef] = RAMO.Invoice

    identifier: str = None
    billedItemOrProvision: Union[Union[dict, Thing], list[Union[dict, Thing]]] = None
    finalCostLine: Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]] = None
    issueDate: Union[str, XSDDate] = None
    issuer: Union[dict, Agent] = None
    currency: Optional[str] = "EUR"
    billedParty: Optional[Union[dict, Agent]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.identifier):
            self.MissingRequiredField("identifier")
        if not isinstance(self.identifier, str):
            self.identifier = str(self.identifier)

        if self._is_empty(self.billedItemOrProvision):
            self.MissingRequiredField("billedItemOrProvision")
        if not isinstance(self.billedItemOrProvision, list):
            self.billedItemOrProvision = [self.billedItemOrProvision] if self.billedItemOrProvision is not None else []
        self.billedItemOrProvision = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.billedItemOrProvision]

        if self._is_empty(self.finalCostLine):
            self.MissingRequiredField("finalCostLine")
        self._normalize_inlined_as_dict(slot_name="finalCostLine", slot_type=CostComponent, key_name="costType", keyed=False)

        if self._is_empty(self.issueDate):
            self.MissingRequiredField("issueDate")
        if not isinstance(self.issueDate, XSDDate):
            self.issueDate = XSDDate(self.issueDate)

        if self._is_empty(self.issuer):
            self.MissingRequiredField("issuer")
        if not isinstance(self.issuer, Agent):
            self.issuer = Agent()

        if self.currency is not None and not isinstance(self.currency, str):
            self.currency = str(self.currency)

        if self.billedParty is not None and not isinstance(self.billedParty, Agent):
            self.billedParty = Agent()

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Agreement(Thing):
    """
    An agreement between parties concerning one or more specified objects or activities.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["Agreement"]
    class_class_curie: ClassVar[str] = "ramo:Agreement"
    class_name: ClassVar[str] = "Agreement"
    class_model_uri: ClassVar[URIRef] = RAMO.Agreement

    agreementType: Optional[Union[dict, "Concept"]] = None
    agreementDocument: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    supplyingParty: Optional[Union[dict, Agent]] = None
    receivingParty: Optional[Union[dict, Agent]] = None
    contactPerson: Optional[Union[Union[dict, Person], list[Union[dict, Person]]]] = empty_list()
    coveredRecord: Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]] = empty_list()
    otherCoveredObject: Optional[Union[str, list[str]]] = empty_list()
    qualificationDocument: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    templateUsed: Optional[Union[dict, "File"]] = None
    status: Optional[Union[dict, "Concept"]] = None
    effectiveDate: Optional[Union[str, XSDDate]] = None
    agreementPeriod: Optional[Union[dict, "Interval"]] = None
    version: Optional[str] = None
    revisionHistory: Optional[Union[Union[dict, Revision], list[Union[dict, Revision]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.agreementType is not None and not isinstance(self.agreementType, Concept):
            self.agreementType = Concept()

        self._normalize_inlined_as_dict(slot_name="agreementDocument", slot_type=File, key_name="name", keyed=False)

        if self.supplyingParty is not None and not isinstance(self.supplyingParty, Agent):
            self.supplyingParty = Agent()

        if self.receivingParty is not None and not isinstance(self.receivingParty, Agent):
            self.receivingParty = Agent()

        if not isinstance(self.contactPerson, list):
            self.contactPerson = [self.contactPerson] if self.contactPerson is not None else []
        self.contactPerson = [v if isinstance(v, Person) else Person(**as_dict(v)) for v in self.contactPerson]

        if not isinstance(self.coveredRecord, list):
            self.coveredRecord = [self.coveredRecord] if self.coveredRecord is not None else []
        self.coveredRecord = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.coveredRecord]

        if not isinstance(self.otherCoveredObject, list):
            self.otherCoveredObject = [self.otherCoveredObject] if self.otherCoveredObject is not None else []
        self.otherCoveredObject = [v if isinstance(v, str) else str(v) for v in self.otherCoveredObject]

        self._normalize_inlined_as_dict(slot_name="qualificationDocument", slot_type=File, key_name="name", keyed=False)

        if self.templateUsed is not None and not isinstance(self.templateUsed, File):
            self.templateUsed = File(**as_dict(self.templateUsed))

        if self.status is not None and not isinstance(self.status, Concept):
            self.status = Concept()

        if self.effectiveDate is not None and not isinstance(self.effectiveDate, XSDDate):
            self.effectiveDate = XSDDate(self.effectiveDate)

        if self.agreementPeriod is not None and not isinstance(self.agreementPeriod, Interval):
            self.agreementPeriod = Interval(**as_dict(self.agreementPeriod))

        if self.version is not None and not isinstance(self.version, str):
            self.version = str(self.version)

        self._normalize_inlined_as_dict(slot_name="revisionHistory", slot_type=Revision, key_name="version", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Message(Thing):
    """
    A communication intended to convey information to a recipient.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["Message"]
    class_class_curie: ClassVar[str] = "ramo:Message"
    class_name: ClassVar[str] = "Message"
    class_model_uri: ClassVar[URIRef] = RAMO.Message

    sender: Union[dict, UserAccount] = None
    recipient: Optional[Union[Union[dict, UserAccount], list[Union[dict, UserAccount]]]] = empty_list()
    sentAt: Optional[Union[str, XSDDateTime]] = None
    body: Optional[str] = None
    attachment: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.sender):
            self.MissingRequiredField("sender")
        if not isinstance(self.sender, UserAccount):
            self.sender = UserAccount(**as_dict(self.sender))

        self._normalize_inlined_as_dict(slot_name="recipient", slot_type=UserAccount, key_name="accountHolder", keyed=False)

        if self.sentAt is not None and not isinstance(self.sentAt, XSDDateTime):
            self.sentAt = XSDDateTime(self.sentAt)

        if self.body is not None and not isinstance(self.body, str):
            self.body = str(self.body)

        self._normalize_inlined_as_dict(slot_name="attachment", slot_type=File, key_name="name", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class File(YAMLRoot):
    """
    Digital document or record stored in a specific format that contains data or information.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["File"]
    class_class_curie: ClassVar[str] = "evorao:File"
    class_name: ClassVar[str] = "File"
    class_model_uri: ClassVar[URIRef] = RAMO.File

    name: str = None
    contentUrl: Union[str, URI] = None
    format: str = None
    qualificationHolder: Optional[Union[Union[dict, Agent], list[Union[dict, Agent]]]] = empty_list()
    description: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.contentUrl):
            self.MissingRequiredField("contentUrl")
        if not isinstance(self.contentUrl, URI):
            self.contentUrl = URI(self.contentUrl)

        if self._is_empty(self.format):
            self.MissingRequiredField("format")
        if not isinstance(self.format, str):
            self.format = str(self.format)

        if not isinstance(self.qualificationHolder, list):
            self.qualificationHolder = [self.qualificationHolder] if self.qualificationHolder is not None else []
        self.qualificationHolder = [v if isinstance(v, Agent) else Agent(**as_dict(v)) for v in self.qualificationHolder]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AccessProvision(Thing):
    """
    The delivery or performance of access to one or more requested resources.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["AccessProvision"]
    class_class_curie: ClassVar[str] = "ramo:AccessProvision"
    class_name: ClassVar[str] = "AccessProvision"
    class_model_uri: ClassVar[URIRef] = RAMO.AccessProvision

    accessRequest: Union[dict, AccessRequest] = None
    fulfilledItem: Union[Union[dict, RequestedItem], list[Union[dict, RequestedItem]]] = None
    provider: Union[dict, Provider] = None
    status: Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]] = empty_list()
    actualPeriod: Optional[Union[dict, "Interval"]] = None
    deliveredOutput: Optional[Union[Union[dict, "Output"], list[Union[dict, "Output"]]]] = empty_list()
    actualCostLine: Optional[Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]]] = empty_list()
    agreement: Optional[Union[Union[dict, Agreement], list[Union[dict, Agreement]]]] = empty_list()
    proofOfDelivery: Optional[Union[Union[dict, File], list[Union[dict, File]]]] = empty_list()
    resultingPublication: Optional[Union[Union[dict, "Doi"], list[Union[dict, "Doi"]]]] = empty_list()
    providerFeedback: Optional[Union[Union[dict, "ProviderFeedback"], list[Union[dict, "ProviderFeedback"]]]] = empty_list()
    materialConcerned: Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]] = empty_list()
    costComponent: Optional[Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]]] = empty_list()
    materialDescription: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.accessRequest):
            self.MissingRequiredField("accessRequest")
        if not isinstance(self.accessRequest, AccessRequest):
            self.accessRequest = AccessRequest(**as_dict(self.accessRequest))

        if self._is_empty(self.fulfilledItem):
            self.MissingRequiredField("fulfilledItem")
        self._normalize_inlined_as_dict(slot_name="fulfilledItem", slot_type=RequestedItem, key_name="requestedResource", keyed=False)

        if self._is_empty(self.provider):
            self.MissingRequiredField("provider")
        if not isinstance(self.provider, Provider):
            self.provider = Provider()

        if not isinstance(self.status, list):
            self.status = [self.status] if self.status is not None else []
        self.status = [v if isinstance(v, Concept) else Concept(**as_dict(v)) for v in self.status]

        if self.actualPeriod is not None and not isinstance(self.actualPeriod, Interval):
            self.actualPeriod = Interval(**as_dict(self.actualPeriod))

        if not isinstance(self.deliveredOutput, list):
            self.deliveredOutput = [self.deliveredOutput] if self.deliveredOutput is not None else []
        self.deliveredOutput = [v if isinstance(v, Output) else Output(**as_dict(v)) for v in self.deliveredOutput]

        self._normalize_inlined_as_dict(slot_name="actualCostLine", slot_type=CostComponent, key_name="costType", keyed=False)

        if not isinstance(self.agreement, list):
            self.agreement = [self.agreement] if self.agreement is not None else []
        self.agreement = [v if isinstance(v, Agreement) else Agreement(**as_dict(v)) for v in self.agreement]

        self._normalize_inlined_as_dict(slot_name="proofOfDelivery", slot_type=File, key_name="name", keyed=False)

        self._normalize_inlined_as_dict(slot_name="resultingPublication", slot_type=Doi, key_name="title", keyed=False)

        if not isinstance(self.providerFeedback, list):
            self.providerFeedback = [self.providerFeedback] if self.providerFeedback is not None else []
        self.providerFeedback = [v if isinstance(v, ProviderFeedback) else ProviderFeedback(**as_dict(v)) for v in self.providerFeedback]

        if not isinstance(self.materialConcerned, list):
            self.materialConcerned = [self.materialConcerned] if self.materialConcerned is not None else []
        self.materialConcerned = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.materialConcerned]

        self._normalize_inlined_as_dict(slot_name="costComponent", slot_type=CostComponent, key_name="costType", keyed=False)

        if not isinstance(self.materialDescription, list):
            self.materialDescription = [self.materialDescription] if self.materialDescription is not None else []
        self.materialDescription = [v if isinstance(v, str) else str(v) for v in self.materialDescription]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Output(Thing):
    """
    A result produced or supplied in the course of an activity.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["Output"]
    class_class_curie: ClassVar[str] = "ramo:Output"
    class_name: ClassVar[str] = "Output"
    class_model_uri: ClassVar[URIRef] = RAMO.Output

    title: Optional[str] = None
    description: Optional[str] = None
    content: Optional[str] = None
    file: Optional[Union[Union[dict, File], list[Union[dict, File]]]] = empty_list()
    externalReferenceIRI: Optional[Union[Union[str, ExternalIri], list[Union[str, ExternalIri]]]] = empty_list()
    externalReferenceRecord: Optional[Union[Union[dict, "ExternalRelatedReference"], list[Union[dict, "ExternalRelatedReference"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.title is not None and not isinstance(self.title, str):
            self.title = str(self.title)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.content is not None and not isinstance(self.content, str):
            self.content = str(self.content)

        self._normalize_inlined_as_dict(slot_name="file", slot_type=File, key_name="name", keyed=False)

        if not isinstance(self.externalReferenceIRI, list):
            self.externalReferenceIRI = [self.externalReferenceIRI] if self.externalReferenceIRI is not None else []
        self.externalReferenceIRI = [v if isinstance(v, ExternalIri) else ExternalIri(v) for v in self.externalReferenceIRI]

        self._normalize_inlined_as_dict(slot_name="externalReferenceRecord", slot_type=ExternalRelatedReference, key_name="reference", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UserFeedback(Thing):
    """
    Feedback supplied by a user about access they received.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["UserFeedback"]
    class_class_curie: ClassVar[str] = "ramo:UserFeedback"
    class_name: ClassVar[str] = "UserFeedback"
    class_model_uri: ClassVar[URIRef] = RAMO.UserFeedback

    feedbackTarget: Union[Union[dict, Thing], list[Union[dict, Thing]]] = None
    reviewAuthor: Union[dict, UserAccount] = None
    reviewDate: Union[str, str] = None
    body: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.feedbackTarget):
            self.MissingRequiredField("feedbackTarget")
        if not isinstance(self.feedbackTarget, list):
            self.feedbackTarget = [self.feedbackTarget] if self.feedbackTarget is not None else []
        self.feedbackTarget = [v if isinstance(v, Thing) else Thing(**as_dict(v)) for v in self.feedbackTarget]

        if self._is_empty(self.reviewAuthor):
            self.MissingRequiredField("reviewAuthor")
        if not isinstance(self.reviewAuthor, UserAccount):
            self.reviewAuthor = UserAccount(**as_dict(self.reviewAuthor))

        if self._is_empty(self.reviewDate):
            self.MissingRequiredField("reviewDate")
        if not isinstance(self.reviewDate, str):
            self.reviewDate = str(self.reviewDate)

        if self.body is not None and not isinstance(self.body, str):
            self.body = str(self.body)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ProviderFeedback(Thing):
    """
    Feedback supplied by a provider about access it delivered.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = RAMO["ProviderFeedback"]
    class_class_curie: ClassVar[str] = "ramo:ProviderFeedback"
    class_name: ClassVar[str] = "ProviderFeedback"
    class_model_uri: ClassVar[URIRef] = RAMO.ProviderFeedback

    reviewAuthor: Optional[Union[dict, UserAccount]] = None
    recordedAt: Optional[Union[str, XSDDateTime]] = None
    body: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.reviewAuthor is not None and not isinstance(self.reviewAuthor, UserAccount):
            self.reviewAuthor = UserAccount(**as_dict(self.reviewAuthor))

        if self.recordedAt is not None and not isinstance(self.recordedAt, XSDDateTime):
            self.recordedAt = XSDDateTime(self.recordedAt)

        if self.body is not None and not isinstance(self.body, str):
            self.body = str(self.body)

        super().__post_init__(**kwargs)


class Concept(YAMLRoot):
    """
    An idea or notion; a unit of thought.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = SKOS["Concept"]
    class_class_curie: ClassVar[str] = "skos:Concept"
    class_name: ClassVar[str] = "Concept"
    class_model_uri: ClassVar[URIRef] = RAMO.Concept


@dataclass(repr=False)
class Doi(YAMLRoot):
    """
    A unique string identifier assigned to a digital object, providing a permanent link for reliable citation and
    access. The Digital Object Identifier (DOI) is a persistent identifier that is an ISO standard.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["Doi"]
    class_class_curie: ClassVar[str] = "evorao:Doi"
    class_name: ClassVar[str] = "Doi"
    class_model_uri: ClassVar[URIRef] = RAMO.Doi

    title: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AlternateName(YAMLRoot):
    """
    List of other names for things.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["AlternateName"]
    class_class_curie: ClassVar[str] = "evorao:AlternateName"
    class_name: ClassVar[str] = "AlternateName"
    class_model_uri: ClassVar[URIRef] = RAMO.AlternateName

    title: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.title):
            self.MissingRequiredField("title")
        if not isinstance(self.title, str):
            self.title = str(self.title)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Interval(YAMLRoot):
    """
    A temporal entity with an extent or duration
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TIME["Interval"]
    class_class_curie: ClassVar[str] = "time:Interval"
    class_name: ClassVar[str] = "Interval"
    class_model_uri: ClassVar[URIRef] = RAMO.Interval

    hasBeginning: Optional[Union[dict, "Instant"]] = None
    hasEnd: Optional[Union[dict, "Instant"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.hasBeginning is not None and not isinstance(self.hasBeginning, Instant):
            self.hasBeginning = Instant(**as_dict(self.hasBeginning))

        if self.hasEnd is not None and not isinstance(self.hasEnd, Instant):
            self.hasEnd = Instant(**as_dict(self.hasEnd))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExternalRelatedReference(YAMLRoot):
    """
    A reference that permits to retrieve an item from an external provider.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = EVORAO["ExternalRelatedReference"]
    class_class_curie: ClassVar[str] = "evorao:ExternalRelatedReference"
    class_name: ClassVar[str] = "ExternalRelatedReference"
    class_model_uri: ClassVar[URIRef] = RAMO.ExternalRelatedReference

    reference: str = None
    referenceLabel: str = None
    referenceProviderPrefix: str = None
    referenceProviderName: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.reference):
            self.MissingRequiredField("reference")
        if not isinstance(self.reference, str):
            self.reference = str(self.reference)

        if self._is_empty(self.referenceLabel):
            self.MissingRequiredField("referenceLabel")
        if not isinstance(self.referenceLabel, str):
            self.referenceLabel = str(self.referenceLabel)

        if self._is_empty(self.referenceProviderPrefix):
            self.MissingRequiredField("referenceProviderPrefix")
        if not isinstance(self.referenceProviderPrefix, str):
            self.referenceProviderPrefix = str(self.referenceProviderPrefix)

        if self._is_empty(self.referenceProviderName):
            self.MissingRequiredField("referenceProviderName")
        if not isinstance(self.referenceProviderName, str):
            self.referenceProviderName = str(self.referenceProviderName)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Instant(YAMLRoot):
    """
    A temporal entity with zero extent or duration
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TIME["Instant"]
    class_class_curie: ClassVar[str] = "time:Instant"
    class_name: ClassVar[str] = "Instant"
    class_model_uri: ClassVar[URIRef] = RAMO.Instant

    inXSDDate: Optional[Union[str, XSDDate]] = None
    inXSDDateTimeStamp: Optional[Union[str, TimestampWithOffset]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.inXSDDate is not None and not isinstance(self.inXSDDate, XSDDate):
            self.inXSDDate = XSDDate(self.inXSDDate)

        if self.inXSDDateTimeStamp is not None and not isinstance(self.inXSDDateTimeStamp, TimestampWithOffset):
            self.inXSDDateTimeStamp = TimestampWithOffset(self.inXSDDateTimeStamp)

        super().__post_init__(**kwargs)


# Enumerations
class KnownAccessChannelType(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="KnownAccessChannelType",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "Ordering API",
            PermissibleValue(
                text="Ordering API",
                description="""Controlled example for machine submission. The list is extensible; other access channel types are valid.""",
                meaning=RAMO["orderingAPI"]))

class ManagedAccountState(EnumDefinitionImpl):

    active = PermissibleValue(
        text="active",
        description="A managed account enabled by its infrastructure.",
        meaning=RAMO["active"])
    blocked = PermissibleValue(
        text="blocked",
        description="A managed account disabled by its infrastructure.",
        meaning=RAMO["blocked"])

    _defn = EnumDefinition(
        name="ManagedAccountState",
    )

class FundingFallbackChoice(EnumDefinitionImpl):

    _defn = EnumDefinition(
        name="FundingFallbackChoice",
    )

    @classmethod
    def _addvals(cls):
        setattr(cls, "continue without funding",
            PermissibleValue(
                text="continue without funding",
                description="The applicant is willing to proceed without the requested funding.",
                meaning=RAMO["continueWithoutFunding"]))
        setattr(cls, "withdraw if not funded",
            PermissibleValue(
                text="withdraw if not funded",
                description="The applicant wishes to withdraw the affected request or item if funding is refused.",
                meaning=RAMO["withdrawIfNotFunded"]))

# Slots
class slots:
    pass

slots.identifier = Slot(uri=DCT.identifier, name="identifier", curie=DCT.curie('identifier'),
                   model_uri=RAMO.identifier, domain=None, range=Optional[str])

slots.userAccount = Slot(uri=RAMO.userAccount, name="userAccount", curie=RAMO.curie('userAccount'),
                   model_uri=RAMO.userAccount, domain=None, range=Optional[str])

slots.requestedItem = Slot(uri=RAMO.requestedItem, name="requestedItem", curie=RAMO.curie('requestedItem'),
                   model_uri=RAMO.requestedItem, domain=None, range=Optional[str])

slots.projectContext = Slot(uri=RAMO.projectContext, name="projectContext", curie=RAMO.curie('projectContext'),
                   model_uri=RAMO.projectContext, domain=None, range=Optional[str])

slots.submittedAt = Slot(uri=DCT.dateSubmitted, name="submittedAt", curie=DCT.curie('dateSubmitted'),
                   model_uri=RAMO.submittedAt, domain=None, range=Optional[str])

slots.preferredPeriod = Slot(uri=RAMO.preferredPeriod, name="preferredPeriod", curie=RAMO.curie('preferredPeriod'),
                   model_uri=RAMO.preferredPeriod, domain=None, range=Optional[str])

slots.applicationMotivation = Slot(uri=RAMO.applicationMotivation, name="applicationMotivation", curie=RAMO.curie('applicationMotivation'),
                   model_uri=RAMO.applicationMotivation, domain=None, range=Optional[str])

slots.status = Slot(uri=RAMO.status, name="status", curie=RAMO.curie('status'),
                   model_uri=RAMO.status, domain=None, range=Optional[str])

slots.parentRequest = Slot(uri=RAMO.parentRequest, name="parentRequest", curie=RAMO.curie('parentRequest'),
                   model_uri=RAMO.parentRequest, domain=None, range=Optional[Union[dict, AccessRequest]])

slots.subRequest = Slot(uri=RAMO.subRequest, name="subRequest", curie=RAMO.curie('subRequest'),
                   model_uri=RAMO.subRequest, domain=None, range=Optional[Union[dict, AccessRequest]])

slots.provider = Slot(uri=RAMO.provider, name="provider", curie=RAMO.curie('provider'),
                   model_uri=RAMO.provider, domain=None, range=Optional[str])

slots.createdAt = Slot(uri=DCT.created, name="createdAt", curie=DCT.curie('created'),
                   model_uri=RAMO.createdAt, domain=None, range=Optional[str])

slots.modified = Slot(uri=DCT.modified, name="modified", curie=DCT.curie('modified'),
                   model_uri=RAMO.modified, domain=None, range=Optional[str])

slots.modifiedBy = Slot(uri=RAMO.modifiedBy, name="modifiedBy", curie=RAMO.curie('modifiedBy'),
                   model_uri=RAMO.modifiedBy, domain=None, range=Optional[str])

slots.revisionHistory = Slot(uri=RAMO.revisionHistory, name="revisionHistory", curie=RAMO.curie('revisionHistory'),
                   model_uri=RAMO.revisionHistory, domain=None, range=Optional[str])

slots.message = Slot(uri=RAMO.message, name="message", curie=RAMO.curie('message'),
                   model_uri=RAMO.message, domain=None, range=Optional[str])

slots.attachment = Slot(uri=RAMO.attachment, name="attachment", curie=RAMO.curie('attachment'),
                   model_uri=RAMO.attachment, domain=None, range=Optional[str])

slots.qualificationDocument = Slot(uri=RAMO.qualificationDocument, name="qualificationDocument", curie=RAMO.curie('qualificationDocument'),
                   model_uri=RAMO.qualificationDocument, domain=None, range=Optional[str])

slots.agreement = Slot(uri=RAMO.agreement, name="agreement", curie=RAMO.curie('agreement'),
                   model_uri=RAMO.agreement, domain=None, range=Optional[str])

slots.proofOfDelivery = Slot(uri=RAMO.proofOfDelivery, name="proofOfDelivery", curie=RAMO.curie('proofOfDelivery'),
                   model_uri=RAMO.proofOfDelivery, domain=None, range=Optional[str])

slots.costComponent = Slot(uri=RAMO.costComponent, name="costComponent", curie=RAMO.curie('costComponent'),
                   model_uri=RAMO.costComponent, domain=None, range=Optional[str])

slots.fundingRequested = Slot(uri=RAMO.fundingRequested, name="fundingRequested", curie=RAMO.curie('fundingRequested'),
                   model_uri=RAMO.fundingRequested, domain=None, range=Optional[str])

slots.preferredFundingSource = Slot(uri=RAMO.preferredFundingSource, name="preferredFundingSource", curie=RAMO.curie('preferredFundingSource'),
                   model_uri=RAMO.preferredFundingSource, domain=None, range=Optional[str])

slots.assignedFundingSource = Slot(uri=RAMO.assignedFundingSource, name="assignedFundingSource", curie=RAMO.curie('assignedFundingSource'),
                   model_uri=RAMO.assignedFundingSource, domain=None, range=Optional[str])

slots.fundingFallback = Slot(uri=RAMO.fundingFallback, name="fundingFallback", curie=RAMO.curie('fundingFallback'),
                   model_uri=RAMO.fundingFallback, domain=None, range=Optional[str])

slots.accessChannel = Slot(uri=RAMO.accessChannel, name="accessChannel", curie=RAMO.curie('accessChannel'),
                   model_uri=RAMO.accessChannel, domain=None, range=Optional[str])

slots.quotation = Slot(uri=RAMO.quotation, name="quotation", curie=RAMO.curie('quotation'),
                   model_uri=RAMO.quotation, domain=None, range=Optional[str])

slots.invoice = Slot(uri=RAMO.invoice, name="invoice", curie=RAMO.curie('invoice'),
                   model_uri=RAMO.invoice, domain=None, range=Optional[str])

slots.requestedResource = Slot(uri=RAMO.requestedResource, name="requestedResource", curie=RAMO.curie('requestedResource'),
                   model_uri=RAMO.requestedResource, domain=None, range=Optional[str])

slots.assignedProvider = Slot(uri=RAMO.assignedProvider, name="assignedProvider", curie=RAMO.curie('assignedProvider'),
                   model_uri=RAMO.assignedProvider, domain=None, range=Optional[str])

slots.estimatedCost = Slot(uri=RAMO.estimatedCost, name="estimatedCost", curie=RAMO.curie('estimatedCost'),
                   model_uri=RAMO.estimatedCost, domain=None, range=Optional[str])

slots.finalCost = Slot(uri=RAMO.finalCost, name="finalCost", curie=RAMO.curie('finalCost'),
                   model_uri=RAMO.finalCost, domain=None, range=Optional[str])

slots.quantity = Slot(uri=RAMO.quantity, name="quantity", curie=RAMO.curie('quantity'),
                   model_uri=RAMO.quantity, domain=None, range=Optional[str])

slots.offerVersionAtSubmission = Slot(uri=RAMO.offerVersionAtSubmission, name="offerVersionAtSubmission", curie=RAMO.curie('offerVersionAtSubmission'),
                   model_uri=RAMO.offerVersionAtSubmission, domain=None, range=Optional[str])

slots.fundedAmount = Slot(uri=RAMO.fundedAmount, name="fundedAmount", curie=RAMO.curie('fundedAmount'),
                   model_uri=RAMO.fundedAmount, domain=None, range=Optional[str])

slots.amountPayable = Slot(uri=RAMO.amountPayable, name="amountPayable", curie=RAMO.curie('amountPayable'),
                   model_uri=RAMO.amountPayable, domain=None, range=Optional[str])

slots.currency = Slot(uri=FRAPO.hasCurrencyCode, name="currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.currency, domain=None, range=Optional[str])

slots.specificNeed = Slot(uri=RAMO.specificNeed, name="specificNeed", curie=RAMO.curie('specificNeed'),
                   model_uri=RAMO.specificNeed, domain=None, range=Optional[str])

slots.requestSpecificRequirement = Slot(uri=RAMO.requestSpecificRequirement, name="requestSpecificRequirement", curie=RAMO.curie('requestSpecificRequirement'),
                   model_uri=RAMO.requestSpecificRequirement, domain=None, range=Optional[str])

slots.offerDescriptionAtSubmission = Slot(uri=RAMO.offerDescriptionAtSubmission, name="offerDescriptionAtSubmission", curie=RAMO.curie('offerDescriptionAtSubmission'),
                   model_uri=RAMO.offerDescriptionAtSubmission, domain=None, range=Optional[str])

slots.title = Slot(uri=DCT.title, name="title", curie=DCT.curie('title'),
                   model_uri=RAMO.title, domain=None, range=Optional[str])

slots.description = Slot(uri=DCT.description, name="description", curie=DCT.curie('description'),
                   model_uri=RAMO.description, domain=None, range=Optional[str])

slots.participatingOrganisation = Slot(uri=RAMO.participatingOrganisation, name="participatingOrganisation", curie=RAMO.curie('participatingOrganisation'),
                   model_uri=RAMO.participatingOrganisation, domain=None, range=Optional[str])

slots.projectPeriod = Slot(uri=RAMO.projectPeriod, name="projectPeriod", curie=RAMO.curie('projectPeriod'),
                   model_uri=RAMO.projectPeriod, domain=None, range=Optional[str])

slots.projectFunding = Slot(uri=RAMO.projectFunding, name="projectFunding", curie=RAMO.curie('projectFunding'),
                   model_uri=RAMO.projectFunding, domain=None, range=Optional[str])

slots.relatedPublication = Slot(uri=RAMO.relatedPublication, name="relatedPublication", curie=RAMO.curie('relatedPublication'),
                   model_uri=RAMO.relatedPublication, domain=None, range=Optional[str])

slots.projectLead = Slot(uri=RAMO.projectLead, name="projectLead", curie=RAMO.curie('projectLead'),
                   model_uri=RAMO.projectLead, domain=None, range=Optional[str])

slots.intendedUse = Slot(uri=RAMO.intendedUse, name="intendedUse", curie=RAMO.curie('intendedUse'),
                   model_uri=RAMO.intendedUse, domain=None, range=Optional[str])

slots.intendedUseDetails = Slot(uri=RAMO.intendedUseDetails, name="intendedUseDetails", curie=RAMO.curie('intendedUseDetails'),
                   model_uri=RAMO.intendedUseDetails, domain=None, range=Optional[str])

slots.alternateName = Slot(uri=EVORAO.alternateName, name="alternateName", curie=EVORAO.curie('alternateName'),
                   model_uri=RAMO.alternateName, domain=None, range=Optional[str])

slots.iri = Slot(uri=EVORAO.iri, name="iri", curie=EVORAO.curie('iri'),
                   model_uri=RAMO.iri, domain=None, range=Optional[str])

slots.channelType = Slot(uri=RAMO.channelType, name="channelType", curie=RAMO.curie('channelType'),
                   model_uri=RAMO.channelType, domain=None, range=Optional[str])

slots.endpointURL = Slot(uri=RAMO.endpointURL, name="endpointURL", curie=RAMO.curie('endpointURL'),
                   model_uri=RAMO.endpointURL, domain=None, range=Optional[str])

slots.operatedBy = Slot(uri=RAMO.operatedBy, name="operatedBy", curie=RAMO.curie('operatedBy'),
                   model_uri=RAMO.operatedBy, domain=None, range=Optional[str])

slots.interfaceDescription = Slot(uri=RAMO.interfaceDescription, name="interfaceDescription", curie=RAMO.curie('interfaceDescription'),
                   model_uri=RAMO.interfaceDescription, domain=None, range=Optional[str])

slots.exchangeProfile = Slot(uri=RAMO.exchangeProfile, name="exchangeProfile", curie=RAMO.curie('exchangeProfile'),
                   model_uri=RAMO.exchangeProfile, domain=None, range=Optional[str])

slots.version = Slot(uri=DCAT.version, name="version", curie=DCAT.curie('version'),
                   model_uri=RAMO.version, domain=None, range=Optional[str])

slots.previousVersion = Slot(uri=DCAT.previousVersion, name="previousVersion", curie=DCAT.curie('previousVersion'),
                   model_uri=RAMO.previousVersion, domain=None, range=Optional[str])

slots.changeSummary = Slot(uri=RAMO.changeSummary, name="changeSummary", curie=RAMO.curie('changeSummary'),
                   model_uri=RAMO.changeSummary, domain=None, range=Optional[str])

slots.preservedState = Slot(uri=RAMO.preservedState, name="preservedState", curie=RAMO.curie('preservedState'),
                   model_uri=RAMO.preservedState, domain=None, range=Optional[str])

slots.firstName = Slot(uri=FOAF.firstName, name="firstName", curie=FOAF.curie('firstName'),
                   model_uri=RAMO.firstName, domain=None, range=Optional[str])

slots.lastName = Slot(uri=FOAF.lastName, name="lastName", curie=FOAF.curie('lastName'),
                   model_uri=RAMO.lastName, domain=None, range=Optional[str])

slots.memberOf = Slot(uri=ORG.memberOf, name="memberOf", curie=ORG.curie('memberOf'),
                   model_uri=RAMO.memberOf, domain=None, range=Optional[str])

slots.accountHolder = Slot(uri=SIOC.account_of, name="accountHolder", curie=SIOC.curie('account_of'),
                   model_uri=RAMO.accountHolder, domain=None, range=Optional[str])

slots.role = Slot(uri=SIOC.has_function, name="role", curie=SIOC.curie('has_function'),
                   model_uri=RAMO.role, domain=None, range=Optional[str])

slots.userProfile = Slot(uri=RAMO.userProfile, name="userProfile", curie=RAMO.curie('userProfile'),
                   model_uri=RAMO.userProfile, domain=None, range=Optional[str])

slots.email = Slot(uri=EVORAO.email, name="email", curie=EVORAO.curie('email'),
                   model_uri=RAMO.email, domain=None, range=Optional[str])

slots.researcherStatus = Slot(uri=RAMO.researcherStatus, name="researcherStatus", curie=RAMO.curie('researcherStatus'),
                   model_uri=RAMO.researcherStatus, domain=None, range=Optional[str])

slots.scientificBackground = Slot(uri=RAMO.scientificBackground, name="scientificBackground", curie=RAMO.curie('scientificBackground'),
                   model_uri=RAMO.scientificBackground, domain=None, range=Optional[str])

slots.permission = Slot(uri=SIOCA.has_permission, name="permission", curie=SIOCA.curie('has_permission'),
                   model_uri=RAMO.permission, domain=None, range=Optional[str])

slots.scope = Slot(uri=RAMO.scope, name="scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.scope, domain=None, range=Optional[str])

slots.label = Slot(uri=RDFS.label, name="label", curie=RDFS.curie('label'),
                   model_uri=RAMO.label, domain=None, range=Optional[str])

slots.member = Slot(uri=RAMO.member, name="member", curie=RAMO.curie('member'),
                   model_uri=RAMO.member, domain=None, range=Optional[str])

slots.evaluates = Slot(uri=RAMO.evaluates, name="evaluates", curie=RAMO.curie('evaluates'),
                   model_uri=RAMO.evaluates, domain=None, range=Optional[str])

slots.issuedBy = Slot(uri=RAMO.issuedBy, name="issuedBy", curie=RAMO.curie('issuedBy'),
                   model_uri=RAMO.issuedBy, domain=None, range=Optional[str])

slots.evaluationPanel = Slot(uri=RAMO.evaluationPanel, name="evaluationPanel", curie=RAMO.curie('evaluationPanel'),
                   model_uri=RAMO.evaluationPanel, domain=None, range=Optional[str])

slots.considersCriterion = Slot(uri=RAMO.considersCriterion, name="considersCriterion", curie=RAMO.curie('considersCriterion'),
                   model_uri=RAMO.considersCriterion, domain=None, range=Optional[str])

slots.conclusion = Slot(uri=RAMO.conclusion, name="conclusion", curie=RAMO.curie('conclusion'),
                   model_uri=RAMO.conclusion, domain=None, range=Optional[str])

slots.rationale = Slot(uri=RAMO.rationale, name="rationale", curie=RAMO.curie('rationale'),
                   model_uri=RAMO.rationale, domain=None, range=Optional[str])

slots.basedOnEvaluation = Slot(uri=RAMO.basedOnEvaluation, name="basedOnEvaluation", curie=RAMO.curie('basedOnEvaluation'),
                   model_uri=RAMO.basedOnEvaluation, domain=None, range=Optional[str])

slots.conclusionMethod = Slot(uri=RAMO.conclusionMethod, name="conclusionMethod", curie=RAMO.curie('conclusionMethod'),
                   model_uri=RAMO.conclusionMethod, domain=None, range=Optional[str])

slots.dateIssued = Slot(uri=DCT.issued, name="dateIssued", curie=DCT.curie('issued'),
                   model_uri=RAMO.dateIssued, domain=None, range=Optional[str])

slots.criterionAssessment = Slot(uri=RAMO.criterionAssessment, name="criterionAssessment", curie=RAMO.curie('criterionAssessment'),
                   model_uri=RAMO.criterionAssessment, domain=None, range=Optional[str])

slots.consideredVersion = Slot(uri=RAMO.consideredVersion, name="consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.consideredVersion, domain=None, range=Optional[str])

slots.fundingSourceUnderReview = Slot(uri=RAMO.fundingSourceUnderReview, name="fundingSourceUnderReview", curie=RAMO.curie('fundingSourceUnderReview'),
                   model_uri=RAMO.fundingSourceUnderReview, domain=None, range=Optional[str])

slots.evidenceConsidered = Slot(uri=RAMO.evidenceConsidered, name="evidenceConsidered", curie=RAMO.curie('evidenceConsidered'),
                   model_uri=RAMO.evidenceConsidered, domain=None, range=Optional[str])

slots.conclusionText = Slot(uri=RAMO.conclusionText, name="conclusionText", curie=RAMO.curie('conclusionText'),
                   model_uri=RAMO.conclusionText, domain=None, range=Optional[str])

slots.conclusionMethodText = Slot(uri=RAMO.conclusionMethodText, name="conclusionMethodText", curie=RAMO.curie('conclusionMethodText'),
                   model_uri=RAMO.conclusionMethodText, domain=None, range=Optional[str])

slots.criterionLabelAndDefinition = Slot(uri=RAMO.criterionLabelAndDefinition, name="criterionLabelAndDefinition", curie=RAMO.curie('criterionLabelAndDefinition'),
                   model_uri=RAMO.criterionLabelAndDefinition, domain=None, range=Optional[str])

slots.responseFormat = Slot(uri=RAMO.responseFormat, name="responseFormat", curie=RAMO.curie('responseFormat'),
                   model_uri=RAMO.responseFormat, domain=None, range=Optional[str])

slots.responseGuidance = Slot(uri=RAMO.responseGuidance, name="responseGuidance", curie=RAMO.curie('responseGuidance'),
                   model_uri=RAMO.responseGuidance, domain=None, range=Optional[str])

slots.criterion = Slot(uri=CAV.assignedTo, name="criterion", curie=CAV.curie('assignedTo'),
                   model_uri=RAMO.criterion, domain=None, range=Optional[str])

slots.booleanResult = Slot(uri=RAMO.booleanResult, name="booleanResult", curie=RAMO.curie('booleanResult'),
                   model_uri=RAMO.booleanResult, domain=None, range=Optional[str])

slots.numericResult = Slot(uri=RAMO.numericResult, name="numericResult", curie=RAMO.curie('numericResult'),
                   model_uri=RAMO.numericResult, domain=None, range=Optional[str])

slots.outcome = Slot(uri=RAMO.outcome, name="outcome", curie=RAMO.curie('outcome'),
                   model_uri=RAMO.outcome, domain=None, range=Optional[str])

slots.informedByEvaluation = Slot(uri=RAMO.informedByEvaluation, name="informedByEvaluation", curie=RAMO.curie('informedByEvaluation'),
                   model_uri=RAMO.informedByEvaluation, domain=None, range=Optional[str])

slots.basedOnDecision = Slot(uri=RAMO.basedOnDecision, name="basedOnDecision", curie=RAMO.curie('basedOnDecision'),
                   model_uri=RAMO.basedOnDecision, domain=None, range=Optional[str])

slots.responsibleAgent = Slot(uri=RAMO.responsibleAgent, name="responsibleAgent", curie=RAMO.curie('responsibleAgent'),
                   model_uri=RAMO.responsibleAgent, domain=None, range=Optional[str])

slots.recordedAt = Slot(uri=RAMO.recordedAt, name="recordedAt", curie=RAMO.curie('recordedAt'),
                   model_uri=RAMO.recordedAt, domain=None, range=Optional[str])

slots.decisionCondition = Slot(uri=RAMO.decisionCondition, name="decisionCondition", curie=RAMO.curie('decisionCondition'),
                   model_uri=RAMO.decisionCondition, domain=None, range=Optional[str])

slots.fundingSource = Slot(uri=RAMO.fundingSource, name="fundingSource", curie=RAMO.curie('fundingSource'),
                   model_uri=RAMO.fundingSource, domain=None, range=Optional[str])

slots.amountAwarded = Slot(uri=RAMO.amountAwarded, name="amountAwarded", curie=RAMO.curie('amountAwarded'),
                   model_uri=RAMO.amountAwarded, domain=None, range=Optional[str])

slots.externalApprovalReference = Slot(uri=RAMO.externalApprovalReference, name="externalApprovalReference", curie=RAMO.curie('externalApprovalReference'),
                   model_uri=RAMO.externalApprovalReference, domain=None, range=Optional[str])

slots.referenceIssuer = Slot(uri=RAMO.referenceIssuer, name="referenceIssuer", curie=RAMO.curie('referenceIssuer'),
                   model_uri=RAMO.referenceIssuer, domain=None, range=Optional[str])

slots.estimatedCostLine = Slot(uri=RAMO.estimatedCostLine, name="estimatedCostLine", curie=RAMO.curie('estimatedCostLine'),
                   model_uri=RAMO.estimatedCostLine, domain=None, range=Optional[str])

slots.issuer = Slot(uri=RAMO.issuer, name="issuer", curie=RAMO.curie('issuer'),
                   model_uri=RAMO.issuer, domain=None, range=Optional[str])

slots.validityPeriod = Slot(uri=RAMO.validityPeriod, name="validityPeriod", curie=RAMO.curie('validityPeriod'),
                   model_uri=RAMO.validityPeriod, domain=None, range=Optional[str])

slots.costType = Slot(uri=RAMO.costType, name="costType", curie=RAMO.curie('costType'),
                   model_uri=RAMO.costType, domain=None, range=Optional[str])

slots.amount = Slot(uri=RAMO.amount, name="amount", curie=RAMO.curie('amount'),
                   model_uri=RAMO.amount, domain=None, range=Optional[str])

slots.costBasis = Slot(uri=RAMO.costBasis, name="costBasis", curie=RAMO.curie('costBasis'),
                   model_uri=RAMO.costBasis, domain=None, range=Optional[str])

slots.billedItemOrProvision = Slot(uri=RAMO.billedItemOrProvision, name="billedItemOrProvision", curie=RAMO.curie('billedItemOrProvision'),
                   model_uri=RAMO.billedItemOrProvision, domain=None, range=Optional[str])

slots.finalCostLine = Slot(uri=RAMO.finalCostLine, name="finalCostLine", curie=RAMO.curie('finalCostLine'),
                   model_uri=RAMO.finalCostLine, domain=None, range=Optional[str])

slots.billedParty = Slot(uri=RAMO.billedParty, name="billedParty", curie=RAMO.curie('billedParty'),
                   model_uri=RAMO.billedParty, domain=None, range=Optional[str])

slots.issueDate = Slot(uri=DCT.issued, name="issueDate", curie=DCT.curie('issued'),
                   model_uri=RAMO.issueDate, domain=None, range=Optional[str])

slots.agreementType = Slot(uri=RAMO.agreementType, name="agreementType", curie=RAMO.curie('agreementType'),
                   model_uri=RAMO.agreementType, domain=None, range=Optional[str])

slots.agreementDocument = Slot(uri=RAMO.agreementDocument, name="agreementDocument", curie=RAMO.curie('agreementDocument'),
                   model_uri=RAMO.agreementDocument, domain=None, range=Optional[str])

slots.supplyingParty = Slot(uri=RAMO.supplyingParty, name="supplyingParty", curie=RAMO.curie('supplyingParty'),
                   model_uri=RAMO.supplyingParty, domain=None, range=Optional[str])

slots.receivingParty = Slot(uri=RAMO.receivingParty, name="receivingParty", curie=RAMO.curie('receivingParty'),
                   model_uri=RAMO.receivingParty, domain=None, range=Optional[str])

slots.contactPerson = Slot(uri=RAMO.contactPerson, name="contactPerson", curie=RAMO.curie('contactPerson'),
                   model_uri=RAMO.contactPerson, domain=None, range=Optional[str])

slots.coveredRecord = Slot(uri=RAMO.coveredRecord, name="coveredRecord", curie=RAMO.curie('coveredRecord'),
                   model_uri=RAMO.coveredRecord, domain=None, range=Optional[str])

slots.otherCoveredObject = Slot(uri=RAMO.otherCoveredObject, name="otherCoveredObject", curie=RAMO.curie('otherCoveredObject'),
                   model_uri=RAMO.otherCoveredObject, domain=None, range=Optional[str])

slots.templateUsed = Slot(uri=RAMO.templateUsed, name="templateUsed", curie=RAMO.curie('templateUsed'),
                   model_uri=RAMO.templateUsed, domain=None, range=Optional[str])

slots.effectiveDate = Slot(uri=RAMO.effectiveDate, name="effectiveDate", curie=RAMO.curie('effectiveDate'),
                   model_uri=RAMO.effectiveDate, domain=None, range=Optional[str])

slots.agreementPeriod = Slot(uri=RAMO.agreementPeriod, name="agreementPeriod", curie=RAMO.curie('agreementPeriod'),
                   model_uri=RAMO.agreementPeriod, domain=None, range=Optional[str])

slots.sender = Slot(uri=RAMO.sender, name="sender", curie=RAMO.curie('sender'),
                   model_uri=RAMO.sender, domain=None, range=Optional[str])

slots.recipient = Slot(uri=RAMO.recipient, name="recipient", curie=RAMO.curie('recipient'),
                   model_uri=RAMO.recipient, domain=None, range=Optional[str])

slots.sentAt = Slot(uri=RAMO.sentAt, name="sentAt", curie=RAMO.curie('sentAt'),
                   model_uri=RAMO.sentAt, domain=None, range=Optional[str])

slots.body = Slot(uri=RAMO.body, name="body", curie=RAMO.curie('body'),
                   model_uri=RAMO.body, domain=None, range=Optional[str])

slots.qualificationHolder = Slot(uri=RAMO.qualificationHolder, name="qualificationHolder", curie=RAMO.curie('qualificationHolder'),
                   model_uri=RAMO.qualificationHolder, domain=None, range=Optional[str])

slots.accessRequest = Slot(uri=RAMO.accessRequest, name="accessRequest", curie=RAMO.curie('accessRequest'),
                   model_uri=RAMO.accessRequest, domain=None, range=Optional[str])

slots.fulfilledItem = Slot(uri=RAMO.fulfilledItem, name="fulfilledItem", curie=RAMO.curie('fulfilledItem'),
                   model_uri=RAMO.fulfilledItem, domain=None, range=Optional[str])

slots.actualPeriod = Slot(uri=RAMO.actualPeriod, name="actualPeriod", curie=RAMO.curie('actualPeriod'),
                   model_uri=RAMO.actualPeriod, domain=None, range=Optional[str])

slots.deliveredOutput = Slot(uri=RAMO.deliveredOutput, name="deliveredOutput", curie=RAMO.curie('deliveredOutput'),
                   model_uri=RAMO.deliveredOutput, domain=None, range=Optional[str])

slots.actualCostLine = Slot(uri=RAMO.actualCostLine, name="actualCostLine", curie=RAMO.curie('actualCostLine'),
                   model_uri=RAMO.actualCostLine, domain=None, range=Optional[str])

slots.resultingPublication = Slot(uri=RAMO.resultingPublication, name="resultingPublication", curie=RAMO.curie('resultingPublication'),
                   model_uri=RAMO.resultingPublication, domain=None, range=Optional[str])

slots.providerFeedback = Slot(uri=RAMO.providerFeedback, name="providerFeedback", curie=RAMO.curie('providerFeedback'),
                   model_uri=RAMO.providerFeedback, domain=None, range=Optional[str])

slots.materialConcerned = Slot(uri=RAMO.materialConcerned, name="materialConcerned", curie=RAMO.curie('materialConcerned'),
                   model_uri=RAMO.materialConcerned, domain=None, range=Optional[str])

slots.materialDescription = Slot(uri=RAMO.materialDescription, name="materialDescription", curie=RAMO.curie('materialDescription'),
                   model_uri=RAMO.materialDescription, domain=None, range=Optional[str])

slots.content = Slot(uri=RAMO.content, name="content", curie=RAMO.curie('content'),
                   model_uri=RAMO.content, domain=None, range=Optional[str])

slots.file = Slot(uri=RAMO.file, name="file", curie=RAMO.curie('file'),
                   model_uri=RAMO.file, domain=None, range=Optional[str])

slots.externalReferenceIRI = Slot(uri=RAMO.externalReferenceIRI, name="externalReferenceIRI", curie=RAMO.curie('externalReferenceIRI'),
                   model_uri=RAMO.externalReferenceIRI, domain=None, range=Optional[str])

slots.externalReferenceRecord = Slot(uri=RAMO.externalReferenceRecord, name="externalReferenceRecord", curie=RAMO.curie('externalReferenceRecord'),
                   model_uri=RAMO.externalReferenceRecord, domain=None, range=Optional[str])

slots.feedbackTarget = Slot(uri=RAMO.feedbackTarget, name="feedbackTarget", curie=RAMO.curie('feedbackTarget'),
                   model_uri=RAMO.feedbackTarget, domain=None, range=Optional[str])

slots.reviewAuthor = Slot(uri=RAMO.reviewAuthor, name="reviewAuthor", curie=RAMO.curie('reviewAuthor'),
                   model_uri=RAMO.reviewAuthor, domain=None, range=Optional[str])

slots.reviewDate = Slot(uri=RAMO.reviewDate, name="reviewDate", curie=RAMO.curie('reviewDate'),
                   model_uri=RAMO.reviewDate, domain=None, range=Optional[str])

slots.hasBeginning = Slot(uri=TIME.hasBeginning, name="hasBeginning", curie=TIME.curie('hasBeginning'),
                   model_uri=RAMO.hasBeginning, domain=None, range=Optional[str])

slots.hasEnd = Slot(uri=TIME.hasEnd, name="hasEnd", curie=TIME.curie('hasEnd'),
                   model_uri=RAMO.hasEnd, domain=None, range=Optional[str])

slots.inXSDDate = Slot(uri=TIME.inXSDDate, name="inXSDDate", curie=TIME.curie('inXSDDate'),
                   model_uri=RAMO.inXSDDate, domain=None, range=Optional[str])

slots.inXSDDateTimeStamp = Slot(uri=TIME.inXSDDateTimeStamp, name="inXSDDateTimeStamp", curie=TIME.curie('inXSDDateTimeStamp'),
                   model_uri=RAMO.inXSDDateTimeStamp, domain=None, range=Optional[str])

slots.reference = Slot(uri=EVORAO.reference, name="reference", curie=EVORAO.curie('reference'),
                   model_uri=RAMO.reference, domain=None, range=Optional[str])

slots.referenceLabel = Slot(uri=EVORAO.referenceLabel, name="referenceLabel", curie=EVORAO.curie('referenceLabel'),
                   model_uri=RAMO.referenceLabel, domain=None, range=Optional[str])

slots.referenceProviderPrefix = Slot(uri=EVORAO.referenceProviderPrefix, name="referenceProviderPrefix", curie=EVORAO.curie('referenceProviderPrefix'),
                   model_uri=RAMO.referenceProviderPrefix, domain=None, range=Optional[str])

slots.referenceProviderName = Slot(uri=EVORAO.referenceProviderName, name="referenceProviderName", curie=EVORAO.curie('referenceProviderName'),
                   model_uri=RAMO.referenceProviderName, domain=None, range=Optional[str])

slots.name = Slot(uri=FOAF.name, name="name", curie=FOAF.curie('name'),
                   model_uri=RAMO.name, domain=None, range=Optional[str])

slots.contentUrl = Slot(uri=EVORAO.contentUrl, name="contentUrl", curie=EVORAO.curie('contentUrl'),
                   model_uri=RAMO.contentUrl, domain=None, range=Optional[str])

slots.format = Slot(uri=EVORAO.format, name="format", curie=EVORAO.curie('format'),
                   model_uri=RAMO.format, domain=None, range=Optional[str])

slots.grantNumber = Slot(uri=EVORAO.grantNumber, name="grantNumber", curie=EVORAO.curie('grantNumber'),
                   model_uri=RAMO.grantNumber, domain=None, range=Optional[str])

slots.funder = Slot(uri=EVORAO.funder, name="funder", curie=EVORAO.curie('funder'),
                   model_uri=RAMO.funder, domain=None, range=Optional[str])

slots.eligibilityCriteria = Slot(uri=EVORAO.eligibilityCriteria, name="eligibilityCriteria", curie=EVORAO.curie('eligibilityCriteria'),
                   model_uri=RAMO.eligibilityCriteria, domain=None, range=Optional[str])

slots.AccessRequest_identifier = Slot(uri=DCT.identifier, name="AccessRequest_identifier", curie=DCT.curie('identifier'),
                   model_uri=RAMO.AccessRequest_identifier, domain=AccessRequest, range=str)

slots.AccessRequest_userAccount = Slot(uri=RAMO.userAccount, name="AccessRequest_userAccount", curie=RAMO.curie('userAccount'),
                   model_uri=RAMO.AccessRequest_userAccount, domain=AccessRequest, range=Union[dict, "UserAccount"])

slots.AccessRequest_requestedItem = Slot(uri=RAMO.requestedItem, name="AccessRequest_requestedItem", curie=RAMO.curie('requestedItem'),
                   model_uri=RAMO.AccessRequest_requestedItem, domain=AccessRequest, range=Union[Union[dict, "RequestedItem"], list[Union[dict, "RequestedItem"]]])

slots.AccessRequest_projectContext = Slot(uri=RAMO.projectContext, name="AccessRequest_projectContext", curie=RAMO.curie('projectContext'),
                   model_uri=RAMO.AccessRequest_projectContext, domain=AccessRequest, range=Union[dict, "ProjectContext"])

slots.AccessRequest_submittedAt = Slot(uri=DCT.dateSubmitted, name="AccessRequest_submittedAt", curie=DCT.curie('dateSubmitted'),
                   model_uri=RAMO.AccessRequest_submittedAt, domain=AccessRequest, range=Union[str, XSDDateTime])

slots.AccessRequest_preferredPeriod = Slot(uri=RAMO.preferredPeriod, name="AccessRequest_preferredPeriod", curie=RAMO.curie('preferredPeriod'),
                   model_uri=RAMO.AccessRequest_preferredPeriod, domain=AccessRequest, range=Optional[Union[dict, "Interval"]])

slots.AccessRequest_applicationMotivation = Slot(uri=RAMO.applicationMotivation, name="AccessRequest_applicationMotivation", curie=RAMO.curie('applicationMotivation'),
                   model_uri=RAMO.AccessRequest_applicationMotivation, domain=AccessRequest, range=Optional[str])

slots.AccessRequest_status = Slot(uri=RAMO.status, name="AccessRequest_status", curie=RAMO.curie('status'),
                   model_uri=RAMO.AccessRequest_status, domain=AccessRequest, range=Optional[Union[dict, "Concept"]])

slots.AccessRequest_parentRequest = Slot(uri=RAMO.parentRequest, name="AccessRequest_parentRequest", curie=RAMO.curie('parentRequest'),
                   model_uri=RAMO.AccessRequest_parentRequest, domain=AccessRequest, range=Optional[Union[dict, "AccessRequest"]])

slots.AccessRequest_subRequest = Slot(uri=RAMO.subRequest, name="AccessRequest_subRequest", curie=RAMO.curie('subRequest'),
                   model_uri=RAMO.AccessRequest_subRequest, domain=AccessRequest, range=Optional[Union[Union[dict, "AccessRequest"], list[Union[dict, "AccessRequest"]]]])

slots.AccessRequest_provider = Slot(uri=RAMO.provider, name="AccessRequest_provider", curie=RAMO.curie('provider'),
                   model_uri=RAMO.AccessRequest_provider, domain=AccessRequest, range=Union[Union[dict, "Provider"], list[Union[dict, "Provider"]]])

slots.AccessRequest_createdAt = Slot(uri=DCT.created, name="AccessRequest_createdAt", curie=DCT.curie('created'),
                   model_uri=RAMO.AccessRequest_createdAt, domain=AccessRequest, range=Optional[Union[str, XSDDateTime]])

slots.AccessRequest_modified = Slot(uri=DCT.modified, name="AccessRequest_modified", curie=DCT.curie('modified'),
                   model_uri=RAMO.AccessRequest_modified, domain=AccessRequest, range=Optional[Union[str, XSDDateTime]])

slots.AccessRequest_modifiedBy = Slot(uri=RAMO.modifiedBy, name="AccessRequest_modifiedBy", curie=RAMO.curie('modifiedBy'),
                   model_uri=RAMO.AccessRequest_modifiedBy, domain=AccessRequest, range=Optional[Union[dict, "UserAccount"]])

slots.AccessRequest_revisionHistory = Slot(uri=RAMO.revisionHistory, name="AccessRequest_revisionHistory", curie=RAMO.curie('revisionHistory'),
                   model_uri=RAMO.AccessRequest_revisionHistory, domain=AccessRequest, range=Optional[Union[Union[dict, "Revision"], list[Union[dict, "Revision"]]]])

slots.AccessRequest_message = Slot(uri=RAMO.message, name="AccessRequest_message", curie=RAMO.curie('message'),
                   model_uri=RAMO.AccessRequest_message, domain=AccessRequest, range=Optional[Union[Union[dict, "Message"], list[Union[dict, "Message"]]]])

slots.AccessRequest_attachment = Slot(uri=RAMO.attachment, name="AccessRequest_attachment", curie=RAMO.curie('attachment'),
                   model_uri=RAMO.AccessRequest_attachment, domain=AccessRequest, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.AccessRequest_qualificationDocument = Slot(uri=RAMO.qualificationDocument, name="AccessRequest_qualificationDocument", curie=RAMO.curie('qualificationDocument'),
                   model_uri=RAMO.AccessRequest_qualificationDocument, domain=AccessRequest, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.AccessRequest_agreement = Slot(uri=RAMO.agreement, name="AccessRequest_agreement", curie=RAMO.curie('agreement'),
                   model_uri=RAMO.AccessRequest_agreement, domain=AccessRequest, range=Optional[Union[Union[dict, "Agreement"], list[Union[dict, "Agreement"]]]])

slots.AccessRequest_proofOfDelivery = Slot(uri=RAMO.proofOfDelivery, name="AccessRequest_proofOfDelivery", curie=RAMO.curie('proofOfDelivery'),
                   model_uri=RAMO.AccessRequest_proofOfDelivery, domain=AccessRequest, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.AccessRequest_costComponent = Slot(uri=RAMO.costComponent, name="AccessRequest_costComponent", curie=RAMO.curie('costComponent'),
                   model_uri=RAMO.AccessRequest_costComponent, domain=AccessRequest, range=Optional[Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]]])

slots.AccessRequest_fundingRequested = Slot(uri=RAMO.fundingRequested, name="AccessRequest_fundingRequested", curie=RAMO.curie('fundingRequested'),
                   model_uri=RAMO.AccessRequest_fundingRequested, domain=AccessRequest, range=Optional[Union[bool, Bool]])

slots.AccessRequest_preferredFundingSource = Slot(uri=RAMO.preferredFundingSource, name="AccessRequest_preferredFundingSource", curie=RAMO.curie('preferredFundingSource'),
                   model_uri=RAMO.AccessRequest_preferredFundingSource, domain=AccessRequest, range=Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]])

slots.AccessRequest_assignedFundingSource = Slot(uri=RAMO.assignedFundingSource, name="AccessRequest_assignedFundingSource", curie=RAMO.curie('assignedFundingSource'),
                   model_uri=RAMO.AccessRequest_assignedFundingSource, domain=AccessRequest, range=Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]])

slots.AccessRequest_fundingFallback = Slot(uri=RAMO.fundingFallback, name="AccessRequest_fundingFallback", curie=RAMO.curie('fundingFallback'),
                   model_uri=RAMO.AccessRequest_fundingFallback, domain=AccessRequest, range=Optional[Union[dict, "Concept"]])

slots.AccessRequest_accessChannel = Slot(uri=RAMO.accessChannel, name="AccessRequest_accessChannel", curie=RAMO.curie('accessChannel'),
                   model_uri=RAMO.AccessRequest_accessChannel, domain=AccessRequest, range=Optional[Union[dict, "AccessChannel"]])

slots.AccessRequest_quotation = Slot(uri=RAMO.quotation, name="AccessRequest_quotation", curie=RAMO.curie('quotation'),
                   model_uri=RAMO.AccessRequest_quotation, domain=AccessRequest, range=Optional[Union[Union[dict, "Quotation"], list[Union[dict, "Quotation"]]]])

slots.AccessRequest_invoice = Slot(uri=RAMO.invoice, name="AccessRequest_invoice", curie=RAMO.curie('invoice'),
                   model_uri=RAMO.AccessRequest_invoice, domain=AccessRequest, range=Optional[Union[Union[dict, "Invoice"], list[Union[dict, "Invoice"]]]])

slots.RequestedItem_requestedResource = Slot(uri=RAMO.requestedResource, name="RequestedItem_requestedResource", curie=RAMO.curie('requestedResource'),
                   model_uri=RAMO.RequestedItem_requestedResource, domain=RequestedItem, range=Union[str, ExternalIri])

slots.RequestedItem_preferredFundingSource = Slot(uri=RAMO.preferredFundingSource, name="RequestedItem_preferredFundingSource", curie=RAMO.curie('preferredFundingSource'),
                   model_uri=RAMO.RequestedItem_preferredFundingSource, domain=RequestedItem, range=Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]])

slots.RequestedItem_assignedProvider = Slot(uri=RAMO.assignedProvider, name="RequestedItem_assignedProvider", curie=RAMO.curie('assignedProvider'),
                   model_uri=RAMO.RequestedItem_assignedProvider, domain=RequestedItem, range=Optional[Union[Union[dict, "Provider"], list[Union[dict, "Provider"]]]])

slots.RequestedItem_status = Slot(uri=RAMO.status, name="RequestedItem_status", curie=RAMO.curie('status'),
                   model_uri=RAMO.RequestedItem_status, domain=RequestedItem, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.RequestedItem_estimatedCost = Slot(uri=RAMO.estimatedCost, name="RequestedItem_estimatedCost", curie=RAMO.curie('estimatedCost'),
                   model_uri=RAMO.RequestedItem_estimatedCost, domain=RequestedItem, range=Optional[Decimal])

slots.RequestedItem_finalCost = Slot(uri=RAMO.finalCost, name="RequestedItem_finalCost", curie=RAMO.curie('finalCost'),
                   model_uri=RAMO.RequestedItem_finalCost, domain=RequestedItem, range=Optional[Decimal])

slots.RequestedItem_quantity = Slot(uri=RAMO.quantity, name="RequestedItem_quantity", curie=RAMO.curie('quantity'),
                   model_uri=RAMO.RequestedItem_quantity, domain=RequestedItem, range=Optional[Decimal])

slots.RequestedItem_offerVersionAtSubmission = Slot(uri=RAMO.offerVersionAtSubmission, name="RequestedItem_offerVersionAtSubmission", curie=RAMO.curie('offerVersionAtSubmission'),
                   model_uri=RAMO.RequestedItem_offerVersionAtSubmission, domain=RequestedItem, range=Optional[Union[str, ExternalIri]])

slots.RequestedItem_fundingRequested = Slot(uri=RAMO.fundingRequested, name="RequestedItem_fundingRequested", curie=RAMO.curie('fundingRequested'),
                   model_uri=RAMO.RequestedItem_fundingRequested, domain=RequestedItem, range=Optional[Union[bool, Bool]])

slots.RequestedItem_assignedFundingSource = Slot(uri=RAMO.assignedFundingSource, name="RequestedItem_assignedFundingSource", curie=RAMO.curie('assignedFundingSource'),
                   model_uri=RAMO.RequestedItem_assignedFundingSource, domain=RequestedItem, range=Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]])

slots.RequestedItem_agreement = Slot(uri=RAMO.agreement, name="RequestedItem_agreement", curie=RAMO.curie('agreement'),
                   model_uri=RAMO.RequestedItem_agreement, domain=RequestedItem, range=Optional[Union[Union[dict, "Agreement"], list[Union[dict, "Agreement"]]]])

slots.RequestedItem_proofOfDelivery = Slot(uri=RAMO.proofOfDelivery, name="RequestedItem_proofOfDelivery", curie=RAMO.curie('proofOfDelivery'),
                   model_uri=RAMO.RequestedItem_proofOfDelivery, domain=RequestedItem, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.RequestedItem_fundingFallback = Slot(uri=RAMO.fundingFallback, name="RequestedItem_fundingFallback", curie=RAMO.curie('fundingFallback'),
                   model_uri=RAMO.RequestedItem_fundingFallback, domain=RequestedItem, range=Optional[Union[dict, "Concept"]])

slots.RequestedItem_costComponent = Slot(uri=RAMO.costComponent, name="RequestedItem_costComponent", curie=RAMO.curie('costComponent'),
                   model_uri=RAMO.RequestedItem_costComponent, domain=RequestedItem, range=Optional[Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]]])

slots.RequestedItem_fundedAmount = Slot(uri=RAMO.fundedAmount, name="RequestedItem_fundedAmount", curie=RAMO.curie('fundedAmount'),
                   model_uri=RAMO.RequestedItem_fundedAmount, domain=RequestedItem, range=Optional[Decimal])

slots.RequestedItem_amountPayable = Slot(uri=RAMO.amountPayable, name="RequestedItem_amountPayable", curie=RAMO.curie('amountPayable'),
                   model_uri=RAMO.RequestedItem_amountPayable, domain=RequestedItem, range=Optional[Decimal])

slots.RequestedItem_currency = Slot(uri=FRAPO.hasCurrencyCode, name="RequestedItem_currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.RequestedItem_currency, domain=RequestedItem, range=Optional[str])

slots.RequestedItem_specificNeed = Slot(uri=RAMO.specificNeed, name="RequestedItem_specificNeed", curie=RAMO.curie('specificNeed'),
                   model_uri=RAMO.RequestedItem_specificNeed, domain=RequestedItem, range=Optional[Union[str, list[str]]])

slots.RequestedItem_requestSpecificRequirement = Slot(uri=RAMO.requestSpecificRequirement, name="RequestedItem_requestSpecificRequirement", curie=RAMO.curie('requestSpecificRequirement'),
                   model_uri=RAMO.RequestedItem_requestSpecificRequirement, domain=RequestedItem, range=Optional[Union[Union[dict, "InformationRequirement"], list[Union[dict, "InformationRequirement"]]]])

slots.RequestedItem_offerDescriptionAtSubmission = Slot(uri=RAMO.offerDescriptionAtSubmission, name="RequestedItem_offerDescriptionAtSubmission", curie=RAMO.curie('offerDescriptionAtSubmission'),
                   model_uri=RAMO.RequestedItem_offerDescriptionAtSubmission, domain=RequestedItem, range=Optional[str])

slots.ProjectContext_title = Slot(uri=DCT.title, name="ProjectContext_title", curie=DCT.curie('title'),
                   model_uri=RAMO.ProjectContext_title, domain=ProjectContext, range=str)

slots.ProjectContext_description = Slot(uri=DCT.description, name="ProjectContext_description", curie=DCT.curie('description'),
                   model_uri=RAMO.ProjectContext_description, domain=ProjectContext, range=str)

slots.ProjectContext_participatingOrganisation = Slot(uri=RAMO.participatingOrganisation, name="ProjectContext_participatingOrganisation", curie=RAMO.curie('participatingOrganisation'),
                   model_uri=RAMO.ProjectContext_participatingOrganisation, domain=ProjectContext, range=Optional[Union[Union[dict, "Organization"], list[Union[dict, "Organization"]]]])

slots.ProjectContext_projectPeriod = Slot(uri=RAMO.projectPeriod, name="ProjectContext_projectPeriod", curie=RAMO.curie('projectPeriod'),
                   model_uri=RAMO.ProjectContext_projectPeriod, domain=ProjectContext, range=Optional[Union[dict, "Interval"]])

slots.ProjectContext_projectFunding = Slot(uri=RAMO.projectFunding, name="ProjectContext_projectFunding", curie=RAMO.curie('projectFunding'),
                   model_uri=RAMO.ProjectContext_projectFunding, domain=ProjectContext, range=Optional[Union[Union[dict, "FundingSource"], list[Union[dict, "FundingSource"]]]])

slots.ProjectContext_relatedPublication = Slot(uri=RAMO.relatedPublication, name="ProjectContext_relatedPublication", curie=RAMO.curie('relatedPublication'),
                   model_uri=RAMO.ProjectContext_relatedPublication, domain=ProjectContext, range=Optional[Union[Union[dict, "Doi"], list[Union[dict, "Doi"]]]])

slots.ProjectContext_projectLead = Slot(uri=RAMO.projectLead, name="ProjectContext_projectLead", curie=RAMO.curie('projectLead'),
                   model_uri=RAMO.ProjectContext_projectLead, domain=ProjectContext, range=Optional[Union[dict, "Person"]])

slots.ProjectContext_intendedUse = Slot(uri=RAMO.intendedUse, name="ProjectContext_intendedUse", curie=RAMO.curie('intendedUse'),
                   model_uri=RAMO.ProjectContext_intendedUse, domain=ProjectContext, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.ProjectContext_intendedUseDetails = Slot(uri=RAMO.intendedUseDetails, name="ProjectContext_intendedUseDetails", curie=RAMO.curie('intendedUseDetails'),
                   model_uri=RAMO.ProjectContext_intendedUseDetails, domain=ProjectContext, range=Optional[str])

slots.ProjectContext_alternateName = Slot(uri=EVORAO.alternateName, name="ProjectContext_alternateName", curie=EVORAO.curie('alternateName'),
                   model_uri=RAMO.ProjectContext_alternateName, domain=ProjectContext, range=Optional[Union[Union[dict, "AlternateName"], list[Union[dict, "AlternateName"]]]])

slots.ProjectContext_iri = Slot(uri=EVORAO.iri, name="ProjectContext_iri", curie=EVORAO.curie('iri'),
                   model_uri=RAMO.ProjectContext_iri, domain=ProjectContext, range=Optional[Union[Union[str, URI], list[Union[str, URI]]]])

slots.AccessChannel_channelType = Slot(uri=RAMO.channelType, name="AccessChannel_channelType", curie=RAMO.curie('channelType'),
                   model_uri=RAMO.AccessChannel_channelType, domain=AccessChannel, range=Union[dict, "Concept"])

slots.AccessChannel_endpointURL = Slot(uri=RAMO.endpointURL, name="AccessChannel_endpointURL", curie=RAMO.curie('endpointURL'),
                   model_uri=RAMO.AccessChannel_endpointURL, domain=AccessChannel, range=Union[str, ExternalIri])

slots.AccessChannel_operatedBy = Slot(uri=RAMO.operatedBy, name="AccessChannel_operatedBy", curie=RAMO.curie('operatedBy'),
                   model_uri=RAMO.AccessChannel_operatedBy, domain=AccessChannel, range=Union[dict, "Agent"])

slots.AccessChannel_interfaceDescription = Slot(uri=RAMO.interfaceDescription, name="AccessChannel_interfaceDescription", curie=RAMO.curie('interfaceDescription'),
                   model_uri=RAMO.AccessChannel_interfaceDescription, domain=AccessChannel, range=Optional[Union[str, ExternalIri]])

slots.AccessChannel_exchangeProfile = Slot(uri=RAMO.exchangeProfile, name="AccessChannel_exchangeProfile", curie=RAMO.curie('exchangeProfile'),
                   model_uri=RAMO.AccessChannel_exchangeProfile, domain=AccessChannel, range=Optional[Union[Union[str, ExternalIri], list[Union[str, ExternalIri]]]])

slots.Revision_version = Slot(uri=DCAT.version, name="Revision_version", curie=DCAT.curie('version'),
                   model_uri=RAMO.Revision_version, domain=Revision, range=str)

slots.Revision_previousVersion = Slot(uri=DCAT.previousVersion, name="Revision_previousVersion", curie=DCAT.curie('previousVersion'),
                   model_uri=RAMO.Revision_previousVersion, domain=Revision, range=Optional[Union[dict, "Revision"]])

slots.Revision_modified = Slot(uri=DCT.modified, name="Revision_modified", curie=DCT.curie('modified'),
                   model_uri=RAMO.Revision_modified, domain=Revision, range=Union[str, XSDDateTime])

slots.Revision_modifiedBy = Slot(uri=RAMO.modifiedBy, name="Revision_modifiedBy", curie=RAMO.curie('modifiedBy'),
                   model_uri=RAMO.Revision_modifiedBy, domain=Revision, range=Optional[Union[dict, "UserAccount"]])

slots.Revision_changeSummary = Slot(uri=RAMO.changeSummary, name="Revision_changeSummary", curie=RAMO.curie('changeSummary'),
                   model_uri=RAMO.Revision_changeSummary, domain=Revision, range=Optional[str])

slots.Revision_preservedState = Slot(uri=RAMO.preservedState, name="Revision_preservedState", curie=RAMO.curie('preservedState'),
                   model_uri=RAMO.Revision_preservedState, domain=Revision, range=Union[dict, Thing])

slots.Person_firstName = Slot(uri=FOAF.firstName, name="Person_firstName", curie=FOAF.curie('firstName'),
                   model_uri=RAMO.Person_firstName, domain=Person, range=Optional[str])

slots.Person_lastName = Slot(uri=FOAF.lastName, name="Person_lastName", curie=FOAF.curie('lastName'),
                   model_uri=RAMO.Person_lastName, domain=Person, range=Optional[str])

slots.Person_memberOf = Slot(uri=ORG.memberOf, name="Person_memberOf", curie=ORG.curie('memberOf'),
                   model_uri=RAMO.Person_memberOf, domain=Person, range=Optional[Union[Union[dict, "Organization"], list[Union[dict, "Organization"]]]])

slots.UserAccount_accountHolder = Slot(uri=SIOC.account_of, name="UserAccount_accountHolder", curie=SIOC.curie('account_of'),
                   model_uri=RAMO.UserAccount_accountHolder, domain=UserAccount, range=Union[dict, Person])

slots.UserAccount_role = Slot(uri=SIOC.has_function, name="UserAccount_role", curie=SIOC.curie('has_function'),
                   model_uri=RAMO.UserAccount_role, domain=UserAccount, range=Optional[Union[Union[dict, "Role"], list[Union[dict, "Role"]]]])

slots.UserAccount_status = Slot(uri=RAMO.status, name="UserAccount_status", curie=RAMO.curie('status'),
                   model_uri=RAMO.UserAccount_status, domain=UserAccount, range=Optional[Union[dict, "Concept"]])

slots.UserAccount_userProfile = Slot(uri=RAMO.userProfile, name="UserAccount_userProfile", curie=RAMO.curie('userProfile'),
                   model_uri=RAMO.UserAccount_userProfile, domain=UserAccount, range=Optional[Union[dict, "UserProfile"]])

slots.UserAccount_email = Slot(uri=EVORAO.email, name="UserAccount_email", curie=EVORAO.curie('email'),
                   model_uri=RAMO.UserAccount_email, domain=UserAccount, range=Optional[str])

slots.UserProfile_attachment = Slot(uri=RAMO.attachment, name="UserProfile_attachment", curie=RAMO.curie('attachment'),
                   model_uri=RAMO.UserProfile_attachment, domain=UserProfile, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.UserProfile_qualificationDocument = Slot(uri=RAMO.qualificationDocument, name="UserProfile_qualificationDocument", curie=RAMO.curie('qualificationDocument'),
                   model_uri=RAMO.UserProfile_qualificationDocument, domain=UserProfile, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.UserProfile_researcherStatus = Slot(uri=RAMO.researcherStatus, name="UserProfile_researcherStatus", curie=RAMO.curie('researcherStatus'),
                   model_uri=RAMO.UserProfile_researcherStatus, domain=UserProfile, range=Optional[Union[dict, "Concept"]])

slots.UserProfile_scientificBackground = Slot(uri=RAMO.scientificBackground, name="UserProfile_scientificBackground", curie=RAMO.curie('scientificBackground'),
                   model_uri=RAMO.UserProfile_scientificBackground, domain=UserProfile, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.Role_title = Slot(uri=DCT.title, name="Role_title", curie=DCT.curie('title'),
                   model_uri=RAMO.Role_title, domain=Role, range=str)

slots.Role_permission = Slot(uri=SIOCA.has_permission, name="Role_permission", curie=SIOCA.curie('has_permission'),
                   model_uri=RAMO.Role_permission, domain=Role, range=Union[Union[dict, "Permission"], list[Union[dict, "Permission"]]])

slots.Role_scope = Slot(uri=RAMO.scope, name="Role_scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.Role_scope, domain=Role, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.Permission_label = Slot(uri=RDFS.label, name="Permission_label", curie=RDFS.curie('label'),
                   model_uri=RAMO.Permission_label, domain=Permission, range=str)

slots.Permission_description = Slot(uri=DCT.description, name="Permission_description", curie=DCT.curie('description'),
                   model_uri=RAMO.Permission_description, domain=Permission, range=str)

slots.EvaluationPanel_title = Slot(uri=DCT.title, name="EvaluationPanel_title", curie=DCT.curie('title'),
                   model_uri=RAMO.EvaluationPanel_title, domain=EvaluationPanel, range=str)

slots.EvaluationPanel_member = Slot(uri=RAMO.member, name="EvaluationPanel_member", curie=RAMO.curie('member'),
                   model_uri=RAMO.EvaluationPanel_member, domain=EvaluationPanel, range=Union[Union[dict, UserAccount], list[Union[dict, UserAccount]]])

slots.EvaluationPanel_identifier = Slot(uri=DCT.identifier, name="EvaluationPanel_identifier", curie=DCT.curie('identifier'),
                   model_uri=RAMO.EvaluationPanel_identifier, domain=EvaluationPanel, range=Optional[str])

slots.AccessEvaluation_evaluates = Slot(uri=RAMO.evaluates, name="AccessEvaluation_evaluates", curie=RAMO.curie('evaluates'),
                   model_uri=RAMO.AccessEvaluation_evaluates, domain=AccessEvaluation, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.AccessEvaluation_issuedBy = Slot(uri=RAMO.issuedBy, name="AccessEvaluation_issuedBy", curie=RAMO.curie('issuedBy'),
                   model_uri=RAMO.AccessEvaluation_issuedBy, domain=AccessEvaluation, range=Optional[Union[dict, UserAccount]])

slots.AccessEvaluation_evaluationPanel = Slot(uri=RAMO.evaluationPanel, name="AccessEvaluation_evaluationPanel", curie=RAMO.curie('evaluationPanel'),
                   model_uri=RAMO.AccessEvaluation_evaluationPanel, domain=AccessEvaluation, range=Optional[Union[dict, EvaluationPanel]])

slots.AccessEvaluation_considersCriterion = Slot(uri=RAMO.considersCriterion, name="AccessEvaluation_considersCriterion", curie=RAMO.curie('considersCriterion'),
                   model_uri=RAMO.AccessEvaluation_considersCriterion, domain=AccessEvaluation, range=Optional[Union[Union[dict, "Criterion"], list[Union[dict, "Criterion"]]]])

slots.AccessEvaluation_conclusion = Slot(uri=RAMO.conclusion, name="AccessEvaluation_conclusion", curie=RAMO.curie('conclusion'),
                   model_uri=RAMO.AccessEvaluation_conclusion, domain=AccessEvaluation, range=Optional[Union[dict, "Concept"]])

slots.AccessEvaluation_rationale = Slot(uri=RAMO.rationale, name="AccessEvaluation_rationale", curie=RAMO.curie('rationale'),
                   model_uri=RAMO.AccessEvaluation_rationale, domain=AccessEvaluation, range=Optional[str])

slots.AccessEvaluation_basedOnEvaluation = Slot(uri=RAMO.basedOnEvaluation, name="AccessEvaluation_basedOnEvaluation", curie=RAMO.curie('basedOnEvaluation'),
                   model_uri=RAMO.AccessEvaluation_basedOnEvaluation, domain=AccessEvaluation, range=Optional[Union[Union[dict, "AccessEvaluation"], list[Union[dict, "AccessEvaluation"]]]])

slots.AccessEvaluation_conclusionMethod = Slot(uri=RAMO.conclusionMethod, name="AccessEvaluation_conclusionMethod", curie=RAMO.curie('conclusionMethod'),
                   model_uri=RAMO.AccessEvaluation_conclusionMethod, domain=AccessEvaluation, range=Optional[Union[dict, "Concept"]])

slots.AccessEvaluation_dateIssued = Slot(uri=DCT.issued, name="AccessEvaluation_dateIssued", curie=DCT.curie('issued'),
                   model_uri=RAMO.AccessEvaluation_dateIssued, domain=AccessEvaluation, range=Optional[Union[str, XSDDateTime]])

slots.AccessEvaluation_criterionAssessment = Slot(uri=RAMO.criterionAssessment, name="AccessEvaluation_criterionAssessment", curie=RAMO.curie('criterionAssessment'),
                   model_uri=RAMO.AccessEvaluation_criterionAssessment, domain=AccessEvaluation, range=Optional[Union[Union[dict, "CriterionAssessment"], list[Union[dict, "CriterionAssessment"]]]])

slots.AccessEvaluation_consideredVersion = Slot(uri=RAMO.consideredVersion, name="AccessEvaluation_consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.AccessEvaluation_consideredVersion, domain=AccessEvaluation, range=Optional[Union[dict, Revision]])

slots.AccessEvaluation_attachment = Slot(uri=RAMO.attachment, name="AccessEvaluation_attachment", curie=RAMO.curie('attachment'),
                   model_uri=RAMO.AccessEvaluation_attachment, domain=AccessEvaluation, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.AccessEvaluation_message = Slot(uri=RAMO.message, name="AccessEvaluation_message", curie=RAMO.curie('message'),
                   model_uri=RAMO.AccessEvaluation_message, domain=AccessEvaluation, range=Optional[Union[Union[dict, "Message"], list[Union[dict, "Message"]]]])

slots.AccessEvaluation_fundingSourceUnderReview = Slot(uri=RAMO.fundingSourceUnderReview, name="AccessEvaluation_fundingSourceUnderReview", curie=RAMO.curie('fundingSourceUnderReview'),
                   model_uri=RAMO.AccessEvaluation_fundingSourceUnderReview, domain=AccessEvaluation, range=Optional[Union[dict, "FundingSource"]])

slots.AccessEvaluation_evidenceConsidered = Slot(uri=RAMO.evidenceConsidered, name="AccessEvaluation_evidenceConsidered", curie=RAMO.curie('evidenceConsidered'),
                   model_uri=RAMO.AccessEvaluation_evidenceConsidered, domain=AccessEvaluation, range=Optional[Union[Union[dict, "Evidence"], list[Union[dict, "Evidence"]]]])

slots.AccessEvaluation_conclusionText = Slot(uri=RAMO.conclusionText, name="AccessEvaluation_conclusionText", curie=RAMO.curie('conclusionText'),
                   model_uri=RAMO.AccessEvaluation_conclusionText, domain=AccessEvaluation, range=Optional[str])

slots.AccessEvaluation_conclusionMethodText = Slot(uri=RAMO.conclusionMethodText, name="AccessEvaluation_conclusionMethodText", curie=RAMO.curie('conclusionMethodText'),
                   model_uri=RAMO.AccessEvaluation_conclusionMethodText, domain=AccessEvaluation, range=Optional[str])

slots.Criterion_criterionLabelAndDefinition = Slot(uri=RAMO.criterionLabelAndDefinition, name="Criterion_criterionLabelAndDefinition", curie=RAMO.curie('criterionLabelAndDefinition'),
                   model_uri=RAMO.Criterion_criterionLabelAndDefinition, domain=Criterion, range=str)

slots.Criterion_responseFormat = Slot(uri=RAMO.responseFormat, name="Criterion_responseFormat", curie=RAMO.curie('responseFormat'),
                   model_uri=RAMO.Criterion_responseFormat, domain=Criterion, range=Optional[Union[dict, "Concept"]])

slots.Criterion_responseGuidance = Slot(uri=RAMO.responseGuidance, name="Criterion_responseGuidance", curie=RAMO.curie('responseGuidance'),
                   model_uri=RAMO.Criterion_responseGuidance, domain=Criterion, range=Optional[str])

slots.CriterionAssessment_criterion = Slot(uri=CAV.assignedTo, name="CriterionAssessment_criterion", curie=CAV.curie('assignedTo'),
                   model_uri=RAMO.CriterionAssessment_criterion, domain=CriterionAssessment, range=Union[dict, Criterion])

slots.CriterionAssessment_booleanResult = Slot(uri=RAMO.booleanResult, name="CriterionAssessment_booleanResult", curie=RAMO.curie('booleanResult'),
                   model_uri=RAMO.CriterionAssessment_booleanResult, domain=CriterionAssessment, range=Optional[Union[bool, Bool]])

slots.CriterionAssessment_numericResult = Slot(uri=RAMO.numericResult, name="CriterionAssessment_numericResult", curie=RAMO.curie('numericResult'),
                   model_uri=RAMO.CriterionAssessment_numericResult, domain=CriterionAssessment, range=Optional[Decimal])

slots.Decision_scope = Slot(uri=RAMO.scope, name="Decision_scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.Decision_scope, domain=Decision, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.Decision_outcome = Slot(uri=RAMO.outcome, name="Decision_outcome", curie=RAMO.curie('outcome'),
                   model_uri=RAMO.Decision_outcome, domain=Decision, range=Union[dict, "Concept"])

slots.Decision_rationale = Slot(uri=RAMO.rationale, name="Decision_rationale", curie=RAMO.curie('rationale'),
                   model_uri=RAMO.Decision_rationale, domain=Decision, range=Optional[str])

slots.Decision_informedByEvaluation = Slot(uri=RAMO.informedByEvaluation, name="Decision_informedByEvaluation", curie=RAMO.curie('informedByEvaluation'),
                   model_uri=RAMO.Decision_informedByEvaluation, domain=Decision, range=Optional[Union[Union[dict, AccessEvaluation], list[Union[dict, AccessEvaluation]]]])

slots.Decision_basedOnDecision = Slot(uri=RAMO.basedOnDecision, name="Decision_basedOnDecision", curie=RAMO.curie('basedOnDecision'),
                   model_uri=RAMO.Decision_basedOnDecision, domain=Decision, range=Optional[Union[Union[dict, "Decision"], list[Union[dict, "Decision"]]]])

slots.Decision_consideredVersion = Slot(uri=RAMO.consideredVersion, name="Decision_consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.Decision_consideredVersion, domain=Decision, range=Optional[Union[dict, Revision]])

slots.AccessDecision_scope = Slot(uri=RAMO.scope, name="AccessDecision_scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.AccessDecision_scope, domain=AccessDecision, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.AccessDecision_outcome = Slot(uri=RAMO.outcome, name="AccessDecision_outcome", curie=RAMO.curie('outcome'),
                   model_uri=RAMO.AccessDecision_outcome, domain=AccessDecision, range=Union[dict, "Concept"])

slots.AccessDecision_informedByEvaluation = Slot(uri=RAMO.informedByEvaluation, name="AccessDecision_informedByEvaluation", curie=RAMO.curie('informedByEvaluation'),
                   model_uri=RAMO.AccessDecision_informedByEvaluation, domain=AccessDecision, range=Optional[Union[Union[dict, AccessEvaluation], list[Union[dict, AccessEvaluation]]]])

slots.AccessDecision_responsibleAgent = Slot(uri=RAMO.responsibleAgent, name="AccessDecision_responsibleAgent", curie=RAMO.curie('responsibleAgent'),
                   model_uri=RAMO.AccessDecision_responsibleAgent, domain=AccessDecision, range=Union[Union[dict, Agent], list[Union[dict, Agent]]])

slots.AccessDecision_recordedAt = Slot(uri=RAMO.recordedAt, name="AccessDecision_recordedAt", curie=RAMO.curie('recordedAt'),
                   model_uri=RAMO.AccessDecision_recordedAt, domain=AccessDecision, range=Union[str, XSDDateTime])

slots.AccessDecision_rationale = Slot(uri=RAMO.rationale, name="AccessDecision_rationale", curie=RAMO.curie('rationale'),
                   model_uri=RAMO.AccessDecision_rationale, domain=AccessDecision, range=Optional[str])

slots.AccessDecision_decisionCondition = Slot(uri=RAMO.decisionCondition, name="AccessDecision_decisionCondition", curie=RAMO.curie('decisionCondition'),
                   model_uri=RAMO.AccessDecision_decisionCondition, domain=AccessDecision, range=Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]])

slots.AccessDecision_consideredVersion = Slot(uri=RAMO.consideredVersion, name="AccessDecision_consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.AccessDecision_consideredVersion, domain=AccessDecision, range=Optional[Union[dict, Revision]])

slots.AccessDecision_basedOnDecision = Slot(uri=RAMO.basedOnDecision, name="AccessDecision_basedOnDecision", curie=RAMO.curie('basedOnDecision'),
                   model_uri=RAMO.AccessDecision_basedOnDecision, domain=AccessDecision, range=Optional[Union[Union[dict, Decision], list[Union[dict, Decision]]]])

slots.FundingDecision_scope = Slot(uri=RAMO.scope, name="FundingDecision_scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.FundingDecision_scope, domain=FundingDecision, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.FundingDecision_outcome = Slot(uri=RAMO.outcome, name="FundingDecision_outcome", curie=RAMO.curie('outcome'),
                   model_uri=RAMO.FundingDecision_outcome, domain=FundingDecision, range=Union[dict, "Concept"])

slots.FundingDecision_fundingSource = Slot(uri=RAMO.fundingSource, name="FundingDecision_fundingSource", curie=RAMO.curie('fundingSource'),
                   model_uri=RAMO.FundingDecision_fundingSource, domain=FundingDecision, range=Optional[Union[dict, "FundingSource"]])

slots.FundingDecision_amountAwarded = Slot(uri=RAMO.amountAwarded, name="FundingDecision_amountAwarded", curie=RAMO.curie('amountAwarded'),
                   model_uri=RAMO.FundingDecision_amountAwarded, domain=FundingDecision, range=Optional[Decimal])

slots.FundingDecision_externalApprovalReference = Slot(uri=RAMO.externalApprovalReference, name="FundingDecision_externalApprovalReference", curie=RAMO.curie('externalApprovalReference'),
                   model_uri=RAMO.FundingDecision_externalApprovalReference, domain=FundingDecision, range=Optional[str])

slots.FundingDecision_referenceIssuer = Slot(uri=RAMO.referenceIssuer, name="FundingDecision_referenceIssuer", curie=RAMO.curie('referenceIssuer'),
                   model_uri=RAMO.FundingDecision_referenceIssuer, domain=FundingDecision, range=Optional[Union[dict, Agent]])

slots.FundingDecision_dateIssued = Slot(uri=DCT.issued, name="FundingDecision_dateIssued", curie=DCT.curie('issued'),
                   model_uri=RAMO.FundingDecision_dateIssued, domain=FundingDecision, range=Optional[Union[str, XSDDateTime]])

slots.FundingDecision_informedByEvaluation = Slot(uri=RAMO.informedByEvaluation, name="FundingDecision_informedByEvaluation", curie=RAMO.curie('informedByEvaluation'),
                   model_uri=RAMO.FundingDecision_informedByEvaluation, domain=FundingDecision, range=Optional[Union[Union[dict, AccessEvaluation], list[Union[dict, AccessEvaluation]]]])

slots.FundingDecision_rationale = Slot(uri=RAMO.rationale, name="FundingDecision_rationale", curie=RAMO.curie('rationale'),
                   model_uri=RAMO.FundingDecision_rationale, domain=FundingDecision, range=Optional[str])

slots.FundingDecision_basedOnDecision = Slot(uri=RAMO.basedOnDecision, name="FundingDecision_basedOnDecision", curie=RAMO.curie('basedOnDecision'),
                   model_uri=RAMO.FundingDecision_basedOnDecision, domain=FundingDecision, range=Optional[Union[Union[dict, Decision], list[Union[dict, Decision]]]])

slots.FundingDecision_consideredVersion = Slot(uri=RAMO.consideredVersion, name="FundingDecision_consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.FundingDecision_consideredVersion, domain=FundingDecision, range=Optional[Union[dict, Revision]])

slots.FundingDecision_currency = Slot(uri=FRAPO.hasCurrencyCode, name="FundingDecision_currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.FundingDecision_currency, domain=FundingDecision, range=Optional[str])

slots.FundingSource_title = Slot(uri=DCT.title, name="FundingSource_title", curie=DCT.curie('title'),
                   model_uri=RAMO.FundingSource_title, domain=FundingSource, range=str)

slots.FundingSource_description = Slot(uri=DCT.description, name="FundingSource_description", curie=DCT.curie('description'),
                   model_uri=RAMO.FundingSource_description, domain=FundingSource, range=Optional[str])

slots.FundingSource_grantNumber = Slot(uri=EVORAO.grantNumber, name="FundingSource_grantNumber", curie=EVORAO.curie('grantNumber'),
                   model_uri=RAMO.FundingSource_grantNumber, domain=FundingSource, range=Optional[str])

slots.FundingSource_funder = Slot(uri=EVORAO.funder, name="FundingSource_funder", curie=EVORAO.curie('funder'),
                   model_uri=RAMO.FundingSource_funder, domain=FundingSource, range=Optional[Union[dict, Organization]])

slots.FundingSource_eligibilityCriteria = Slot(uri=EVORAO.eligibilityCriteria, name="FundingSource_eligibilityCriteria", curie=EVORAO.curie('eligibilityCriteria'),
                   model_uri=RAMO.FundingSource_eligibilityCriteria, domain=FundingSource, range=Optional[str])

slots.Quotation_requestedItem = Slot(uri=RAMO.requestedItem, name="Quotation_requestedItem", curie=RAMO.curie('requestedItem'),
                   model_uri=RAMO.Quotation_requestedItem, domain=Quotation, range=Union[Union[dict, RequestedItem], list[Union[dict, RequestedItem]]])

slots.Quotation_estimatedCostLine = Slot(uri=RAMO.estimatedCostLine, name="Quotation_estimatedCostLine", curie=RAMO.curie('estimatedCostLine'),
                   model_uri=RAMO.Quotation_estimatedCostLine, domain=Quotation, range=Union[Union[dict, "CostComponent"], list[Union[dict, "CostComponent"]]])

slots.Quotation_consideredVersion = Slot(uri=RAMO.consideredVersion, name="Quotation_consideredVersion", curie=RAMO.curie('consideredVersion'),
                   model_uri=RAMO.Quotation_consideredVersion, domain=Quotation, range=Optional[Union[dict, Revision]])

slots.Quotation_currency = Slot(uri=FRAPO.hasCurrencyCode, name="Quotation_currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.Quotation_currency, domain=Quotation, range=Optional[str])

slots.Quotation_identifier = Slot(uri=DCT.identifier, name="Quotation_identifier", curie=DCT.curie('identifier'),
                   model_uri=RAMO.Quotation_identifier, domain=Quotation, range=str)

slots.Quotation_version = Slot(uri=DCAT.version, name="Quotation_version", curie=DCAT.curie('version'),
                   model_uri=RAMO.Quotation_version, domain=Quotation, range=str)

slots.Quotation_issuer = Slot(uri=RAMO.issuer, name="Quotation_issuer", curie=RAMO.curie('issuer'),
                   model_uri=RAMO.Quotation_issuer, domain=Quotation, range=Union[dict, Agent])

slots.Quotation_validityPeriod = Slot(uri=RAMO.validityPeriod, name="Quotation_validityPeriod", curie=RAMO.curie('validityPeriod'),
                   model_uri=RAMO.Quotation_validityPeriod, domain=Quotation, range=Optional[Union[dict, "Interval"]])

slots.Quotation_revisionHistory = Slot(uri=RAMO.revisionHistory, name="Quotation_revisionHistory", curie=RAMO.curie('revisionHistory'),
                   model_uri=RAMO.Quotation_revisionHistory, domain=Quotation, range=Optional[Union[Union[dict, Revision], list[Union[dict, Revision]]]])

slots.CostComponent_costType = Slot(uri=RAMO.costType, name="CostComponent_costType", curie=RAMO.curie('costType'),
                   model_uri=RAMO.CostComponent_costType, domain=CostComponent, range=Union[dict, "Concept"])

slots.CostComponent_scope = Slot(uri=RAMO.scope, name="CostComponent_scope", curie=RAMO.curie('scope'),
                   model_uri=RAMO.CostComponent_scope, domain=CostComponent, range=Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]])

slots.CostComponent_amount = Slot(uri=RAMO.amount, name="CostComponent_amount", curie=RAMO.curie('amount'),
                   model_uri=RAMO.CostComponent_amount, domain=CostComponent, range=Optional[Decimal])

slots.CostComponent_costBasis = Slot(uri=RAMO.costBasis, name="CostComponent_costBasis", curie=RAMO.curie('costBasis'),
                   model_uri=RAMO.CostComponent_costBasis, domain=CostComponent, range=Optional[Union[dict, "Concept"]])

slots.CostComponent_currency = Slot(uri=FRAPO.hasCurrencyCode, name="CostComponent_currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.CostComponent_currency, domain=CostComponent, range=Optional[str])

slots.Invoice_identifier = Slot(uri=DCT.identifier, name="Invoice_identifier", curie=DCT.curie('identifier'),
                   model_uri=RAMO.Invoice_identifier, domain=Invoice, range=str)

slots.Invoice_billedItemOrProvision = Slot(uri=RAMO.billedItemOrProvision, name="Invoice_billedItemOrProvision", curie=RAMO.curie('billedItemOrProvision'),
                   model_uri=RAMO.Invoice_billedItemOrProvision, domain=Invoice, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.Invoice_finalCostLine = Slot(uri=RAMO.finalCostLine, name="Invoice_finalCostLine", curie=RAMO.curie('finalCostLine'),
                   model_uri=RAMO.Invoice_finalCostLine, domain=Invoice, range=Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]])

slots.Invoice_currency = Slot(uri=FRAPO.hasCurrencyCode, name="Invoice_currency", curie=FRAPO.curie('hasCurrencyCode'),
                   model_uri=RAMO.Invoice_currency, domain=Invoice, range=Optional[str])

slots.Invoice_billedParty = Slot(uri=RAMO.billedParty, name="Invoice_billedParty", curie=RAMO.curie('billedParty'),
                   model_uri=RAMO.Invoice_billedParty, domain=Invoice, range=Optional[Union[dict, Agent]])

slots.Invoice_issueDate = Slot(uri=DCT.issued, name="Invoice_issueDate", curie=DCT.curie('issued'),
                   model_uri=RAMO.Invoice_issueDate, domain=Invoice, range=Union[str, XSDDate])

slots.Invoice_issuer = Slot(uri=RAMO.issuer, name="Invoice_issuer", curie=RAMO.curie('issuer'),
                   model_uri=RAMO.Invoice_issuer, domain=Invoice, range=Union[dict, Agent])

slots.Agreement_agreementType = Slot(uri=RAMO.agreementType, name="Agreement_agreementType", curie=RAMO.curie('agreementType'),
                   model_uri=RAMO.Agreement_agreementType, domain=Agreement, range=Optional[Union[dict, "Concept"]])

slots.Agreement_agreementDocument = Slot(uri=RAMO.agreementDocument, name="Agreement_agreementDocument", curie=RAMO.curie('agreementDocument'),
                   model_uri=RAMO.Agreement_agreementDocument, domain=Agreement, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.Agreement_supplyingParty = Slot(uri=RAMO.supplyingParty, name="Agreement_supplyingParty", curie=RAMO.curie('supplyingParty'),
                   model_uri=RAMO.Agreement_supplyingParty, domain=Agreement, range=Optional[Union[dict, Agent]])

slots.Agreement_receivingParty = Slot(uri=RAMO.receivingParty, name="Agreement_receivingParty", curie=RAMO.curie('receivingParty'),
                   model_uri=RAMO.Agreement_receivingParty, domain=Agreement, range=Optional[Union[dict, Agent]])

slots.Agreement_contactPerson = Slot(uri=RAMO.contactPerson, name="Agreement_contactPerson", curie=RAMO.curie('contactPerson'),
                   model_uri=RAMO.Agreement_contactPerson, domain=Agreement, range=Optional[Union[Union[dict, Person], list[Union[dict, Person]]]])

slots.Agreement_coveredRecord = Slot(uri=RAMO.coveredRecord, name="Agreement_coveredRecord", curie=RAMO.curie('coveredRecord'),
                   model_uri=RAMO.Agreement_coveredRecord, domain=Agreement, range=Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]])

slots.Agreement_otherCoveredObject = Slot(uri=RAMO.otherCoveredObject, name="Agreement_otherCoveredObject", curie=RAMO.curie('otherCoveredObject'),
                   model_uri=RAMO.Agreement_otherCoveredObject, domain=Agreement, range=Optional[Union[str, list[str]]])

slots.Agreement_qualificationDocument = Slot(uri=RAMO.qualificationDocument, name="Agreement_qualificationDocument", curie=RAMO.curie('qualificationDocument'),
                   model_uri=RAMO.Agreement_qualificationDocument, domain=Agreement, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.Agreement_templateUsed = Slot(uri=RAMO.templateUsed, name="Agreement_templateUsed", curie=RAMO.curie('templateUsed'),
                   model_uri=RAMO.Agreement_templateUsed, domain=Agreement, range=Optional[Union[dict, "File"]])

slots.Agreement_status = Slot(uri=RAMO.status, name="Agreement_status", curie=RAMO.curie('status'),
                   model_uri=RAMO.Agreement_status, domain=Agreement, range=Optional[Union[dict, "Concept"]])

slots.Agreement_effectiveDate = Slot(uri=RAMO.effectiveDate, name="Agreement_effectiveDate", curie=RAMO.curie('effectiveDate'),
                   model_uri=RAMO.Agreement_effectiveDate, domain=Agreement, range=Optional[Union[str, XSDDate]])

slots.Agreement_agreementPeriod = Slot(uri=RAMO.agreementPeriod, name="Agreement_agreementPeriod", curie=RAMO.curie('agreementPeriod'),
                   model_uri=RAMO.Agreement_agreementPeriod, domain=Agreement, range=Optional[Union[dict, "Interval"]])

slots.Agreement_version = Slot(uri=DCAT.version, name="Agreement_version", curie=DCAT.curie('version'),
                   model_uri=RAMO.Agreement_version, domain=Agreement, range=Optional[str])

slots.Agreement_revisionHistory = Slot(uri=RAMO.revisionHistory, name="Agreement_revisionHistory", curie=RAMO.curie('revisionHistory'),
                   model_uri=RAMO.Agreement_revisionHistory, domain=Agreement, range=Optional[Union[Union[dict, Revision], list[Union[dict, Revision]]]])

slots.Message_sender = Slot(uri=RAMO.sender, name="Message_sender", curie=RAMO.curie('sender'),
                   model_uri=RAMO.Message_sender, domain=Message, range=Union[dict, UserAccount])

slots.Message_recipient = Slot(uri=RAMO.recipient, name="Message_recipient", curie=RAMO.curie('recipient'),
                   model_uri=RAMO.Message_recipient, domain=Message, range=Optional[Union[Union[dict, UserAccount], list[Union[dict, UserAccount]]]])

slots.Message_sentAt = Slot(uri=RAMO.sentAt, name="Message_sentAt", curie=RAMO.curie('sentAt'),
                   model_uri=RAMO.Message_sentAt, domain=Message, range=Optional[Union[str, XSDDateTime]])

slots.Message_body = Slot(uri=RAMO.body, name="Message_body", curie=RAMO.curie('body'),
                   model_uri=RAMO.Message_body, domain=Message, range=Optional[str])

slots.Message_attachment = Slot(uri=RAMO.attachment, name="Message_attachment", curie=RAMO.curie('attachment'),
                   model_uri=RAMO.Message_attachment, domain=Message, range=Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]])

slots.File_qualificationHolder = Slot(uri=RAMO.qualificationHolder, name="File_qualificationHolder", curie=RAMO.curie('qualificationHolder'),
                   model_uri=RAMO.File_qualificationHolder, domain=File, range=Optional[Union[Union[dict, Agent], list[Union[dict, Agent]]]])

slots.File_name = Slot(uri=FOAF.name, name="File_name", curie=FOAF.curie('name'),
                   model_uri=RAMO.File_name, domain=File, range=str)

slots.File_description = Slot(uri=DCT.description, name="File_description", curie=DCT.curie('description'),
                   model_uri=RAMO.File_description, domain=File, range=Optional[str])

slots.File_contentUrl = Slot(uri=EVORAO.contentUrl, name="File_contentUrl", curie=EVORAO.curie('contentUrl'),
                   model_uri=RAMO.File_contentUrl, domain=File, range=Union[str, URI])

slots.File_format = Slot(uri=EVORAO.format, name="File_format", curie=EVORAO.curie('format'),
                   model_uri=RAMO.File_format, domain=File, range=str)

slots.AccessProvision_accessRequest = Slot(uri=RAMO.accessRequest, name="AccessProvision_accessRequest", curie=RAMO.curie('accessRequest'),
                   model_uri=RAMO.AccessProvision_accessRequest, domain=AccessProvision, range=Union[dict, AccessRequest])

slots.AccessProvision_fulfilledItem = Slot(uri=RAMO.fulfilledItem, name="AccessProvision_fulfilledItem", curie=RAMO.curie('fulfilledItem'),
                   model_uri=RAMO.AccessProvision_fulfilledItem, domain=AccessProvision, range=Union[Union[dict, RequestedItem], list[Union[dict, RequestedItem]]])

slots.AccessProvision_provider = Slot(uri=RAMO.provider, name="AccessProvision_provider", curie=RAMO.curie('provider'),
                   model_uri=RAMO.AccessProvision_provider, domain=AccessProvision, range=Union[dict, Provider])

slots.AccessProvision_status = Slot(uri=RAMO.status, name="AccessProvision_status", curie=RAMO.curie('status'),
                   model_uri=RAMO.AccessProvision_status, domain=AccessProvision, range=Optional[Union[Union[dict, "Concept"], list[Union[dict, "Concept"]]]])

slots.AccessProvision_actualPeriod = Slot(uri=RAMO.actualPeriod, name="AccessProvision_actualPeriod", curie=RAMO.curie('actualPeriod'),
                   model_uri=RAMO.AccessProvision_actualPeriod, domain=AccessProvision, range=Optional[Union[dict, "Interval"]])

slots.AccessProvision_deliveredOutput = Slot(uri=RAMO.deliveredOutput, name="AccessProvision_deliveredOutput", curie=RAMO.curie('deliveredOutput'),
                   model_uri=RAMO.AccessProvision_deliveredOutput, domain=AccessProvision, range=Optional[Union[Union[dict, "Output"], list[Union[dict, "Output"]]]])

slots.AccessProvision_actualCostLine = Slot(uri=RAMO.actualCostLine, name="AccessProvision_actualCostLine", curie=RAMO.curie('actualCostLine'),
                   model_uri=RAMO.AccessProvision_actualCostLine, domain=AccessProvision, range=Optional[Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]]])

slots.AccessProvision_agreement = Slot(uri=RAMO.agreement, name="AccessProvision_agreement", curie=RAMO.curie('agreement'),
                   model_uri=RAMO.AccessProvision_agreement, domain=AccessProvision, range=Optional[Union[Union[dict, Agreement], list[Union[dict, Agreement]]]])

slots.AccessProvision_proofOfDelivery = Slot(uri=RAMO.proofOfDelivery, name="AccessProvision_proofOfDelivery", curie=RAMO.curie('proofOfDelivery'),
                   model_uri=RAMO.AccessProvision_proofOfDelivery, domain=AccessProvision, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.AccessProvision_resultingPublication = Slot(uri=RAMO.resultingPublication, name="AccessProvision_resultingPublication", curie=RAMO.curie('resultingPublication'),
                   model_uri=RAMO.AccessProvision_resultingPublication, domain=AccessProvision, range=Optional[Union[Union[dict, "Doi"], list[Union[dict, "Doi"]]]])

slots.AccessProvision_providerFeedback = Slot(uri=RAMO.providerFeedback, name="AccessProvision_providerFeedback", curie=RAMO.curie('providerFeedback'),
                   model_uri=RAMO.AccessProvision_providerFeedback, domain=AccessProvision, range=Optional[Union[Union[dict, "ProviderFeedback"], list[Union[dict, "ProviderFeedback"]]]])

slots.AccessProvision_materialConcerned = Slot(uri=RAMO.materialConcerned, name="AccessProvision_materialConcerned", curie=RAMO.curie('materialConcerned'),
                   model_uri=RAMO.AccessProvision_materialConcerned, domain=AccessProvision, range=Optional[Union[Union[dict, Thing], list[Union[dict, Thing]]]])

slots.AccessProvision_costComponent = Slot(uri=RAMO.costComponent, name="AccessProvision_costComponent", curie=RAMO.curie('costComponent'),
                   model_uri=RAMO.AccessProvision_costComponent, domain=AccessProvision, range=Optional[Union[Union[dict, CostComponent], list[Union[dict, CostComponent]]]])

slots.AccessProvision_materialDescription = Slot(uri=RAMO.materialDescription, name="AccessProvision_materialDescription", curie=RAMO.curie('materialDescription'),
                   model_uri=RAMO.AccessProvision_materialDescription, domain=AccessProvision, range=Optional[Union[str, list[str]]])

slots.Output_title = Slot(uri=DCT.title, name="Output_title", curie=DCT.curie('title'),
                   model_uri=RAMO.Output_title, domain=Output, range=Optional[str])

slots.Output_description = Slot(uri=DCT.description, name="Output_description", curie=DCT.curie('description'),
                   model_uri=RAMO.Output_description, domain=Output, range=Optional[str])

slots.Output_content = Slot(uri=RAMO.content, name="Output_content", curie=RAMO.curie('content'),
                   model_uri=RAMO.Output_content, domain=Output, range=Optional[str])

slots.Output_file = Slot(uri=RAMO.file, name="Output_file", curie=RAMO.curie('file'),
                   model_uri=RAMO.Output_file, domain=Output, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.Output_externalReferenceIRI = Slot(uri=RAMO.externalReferenceIRI, name="Output_externalReferenceIRI", curie=RAMO.curie('externalReferenceIRI'),
                   model_uri=RAMO.Output_externalReferenceIRI, domain=Output, range=Optional[Union[Union[str, ExternalIri], list[Union[str, ExternalIri]]]])

slots.Output_externalReferenceRecord = Slot(uri=RAMO.externalReferenceRecord, name="Output_externalReferenceRecord", curie=RAMO.curie('externalReferenceRecord'),
                   model_uri=RAMO.Output_externalReferenceRecord, domain=Output, range=Optional[Union[Union[dict, "ExternalRelatedReference"], list[Union[dict, "ExternalRelatedReference"]]]])

slots.UserFeedback_feedbackTarget = Slot(uri=RAMO.feedbackTarget, name="UserFeedback_feedbackTarget", curie=RAMO.curie('feedbackTarget'),
                   model_uri=RAMO.UserFeedback_feedbackTarget, domain=UserFeedback, range=Union[Union[dict, Thing], list[Union[dict, Thing]]])

slots.UserFeedback_reviewAuthor = Slot(uri=RAMO.reviewAuthor, name="UserFeedback_reviewAuthor", curie=RAMO.curie('reviewAuthor'),
                   model_uri=RAMO.UserFeedback_reviewAuthor, domain=UserFeedback, range=Union[dict, UserAccount])

slots.UserFeedback_reviewDate = Slot(uri=RAMO.reviewDate, name="UserFeedback_reviewDate", curie=RAMO.curie('reviewDate'),
                   model_uri=RAMO.UserFeedback_reviewDate, domain=UserFeedback, range=Union[str, str])

slots.UserFeedback_body = Slot(uri=RAMO.body, name="UserFeedback_body", curie=RAMO.curie('body'),
                   model_uri=RAMO.UserFeedback_body, domain=UserFeedback, range=Optional[str])

slots.ProviderFeedback_reviewAuthor = Slot(uri=RAMO.reviewAuthor, name="ProviderFeedback_reviewAuthor", curie=RAMO.curie('reviewAuthor'),
                   model_uri=RAMO.ProviderFeedback_reviewAuthor, domain=ProviderFeedback, range=Optional[Union[dict, UserAccount]])

slots.ProviderFeedback_recordedAt = Slot(uri=RAMO.recordedAt, name="ProviderFeedback_recordedAt", curie=RAMO.curie('recordedAt'),
                   model_uri=RAMO.ProviderFeedback_recordedAt, domain=ProviderFeedback, range=Optional[Union[str, XSDDateTime]])

slots.ProviderFeedback_body = Slot(uri=RAMO.body, name="ProviderFeedback_body", curie=RAMO.curie('body'),
                   model_uri=RAMO.ProviderFeedback_body, domain=ProviderFeedback, range=Optional[str])

slots.Doi_title = Slot(uri=DCT.title, name="Doi_title", curie=DCT.curie('title'),
                   model_uri=RAMO.Doi_title, domain=Doi, range=str)

slots.AlternateName_title = Slot(uri=DCT.title, name="AlternateName_title", curie=DCT.curie('title'),
                   model_uri=RAMO.AlternateName_title, domain=AlternateName, range=str)

slots.Interval_hasBeginning = Slot(uri=TIME.hasBeginning, name="Interval_hasBeginning", curie=TIME.curie('hasBeginning'),
                   model_uri=RAMO.Interval_hasBeginning, domain=Interval, range=Optional[Union[dict, "Instant"]])

slots.Interval_hasEnd = Slot(uri=TIME.hasEnd, name="Interval_hasEnd", curie=TIME.curie('hasEnd'),
                   model_uri=RAMO.Interval_hasEnd, domain=Interval, range=Optional[Union[dict, "Instant"]])

slots.ExternalRelatedReference_reference = Slot(uri=EVORAO.reference, name="ExternalRelatedReference_reference", curie=EVORAO.curie('reference'),
                   model_uri=RAMO.ExternalRelatedReference_reference, domain=ExternalRelatedReference, range=str)

slots.ExternalRelatedReference_referenceLabel = Slot(uri=EVORAO.referenceLabel, name="ExternalRelatedReference_referenceLabel", curie=EVORAO.curie('referenceLabel'),
                   model_uri=RAMO.ExternalRelatedReference_referenceLabel, domain=ExternalRelatedReference, range=str)

slots.ExternalRelatedReference_referenceProviderPrefix = Slot(uri=EVORAO.referenceProviderPrefix, name="ExternalRelatedReference_referenceProviderPrefix", curie=EVORAO.curie('referenceProviderPrefix'),
                   model_uri=RAMO.ExternalRelatedReference_referenceProviderPrefix, domain=ExternalRelatedReference, range=str)

slots.ExternalRelatedReference_referenceProviderName = Slot(uri=EVORAO.referenceProviderName, name="ExternalRelatedReference_referenceProviderName", curie=EVORAO.curie('referenceProviderName'),
                   model_uri=RAMO.ExternalRelatedReference_referenceProviderName, domain=ExternalRelatedReference, range=str)

slots.Instant_inXSDDate = Slot(uri=TIME.inXSDDate, name="Instant_inXSDDate", curie=TIME.curie('inXSDDate'),
                   model_uri=RAMO.Instant_inXSDDate, domain=Instant, range=Optional[Union[str, XSDDate]])

slots.Instant_inXSDDateTimeStamp = Slot(uri=TIME.inXSDDateTimeStamp, name="Instant_inXSDDateTimeStamp", curie=TIME.curie('inXSDDateTimeStamp'),
                   model_uri=RAMO.Instant_inXSDDateTimeStamp, domain=Instant, range=Optional[Union[str, TimestampWithOffset]])
