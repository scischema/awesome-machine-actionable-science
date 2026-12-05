# Awesome Machine-Actionable Science [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Scientific knowledge, experiments, and research data represented in forms that computers can interpret, validate, exchange, and execute.

A curated list of scientific metadata schemas, reporting standards, ontologies, protocol languages, and tools. Browse by purpose, with disciplinary subsections for scientific data models. The categories distinguish reporting requirements, descriptive models, semantic vocabularies, and executable workflows.

<a id="contents"></a>

## 📑 Contents

- [🧭 Browse by Task](#browse-by-task)
- [🏷️ Legend](#legend)
- [📋 Reporting Guidelines](#reporting-guidelines)
- [🧩 Scientific Metadata Schemas](#scientific-metadata-schemas)
  - [🌐 Across Disciplines](#across-disciplines)
  - [⚗️ Chemistry and Materials](#chemistry-and-materials)
  - [🧬 Biology, Medicine, and Neuroscience](#biology-medicine-and-neuroscience)
  - [🌍 Earth and Environmental Sciences](#earth-and-environmental-sciences)
  - [⚛️ Physics and Astronomy](#physics-and-astronomy)
  - [🧠 Social and Behavioral Sciences](#social-and-behavioral-sciences)
- [🕸️ Ontologies and Scientific Vocabularies](#ontologies-and-scientific-vocabularies)
- [📐 Quantities and Measurement Units](#quantities-and-measurement-units)
- [🧪 Laboratory Protocols and Automation](#laboratory-protocols-and-automation)
- [⚙️ Computational Workflows](#computational-workflows)
- [🔗 Provenance and Research Objects](#provenance-and-research-objects)
- [🔎 Data Discovery and Citation](#data-discovery-and-citation)
- [🛠️ Schema Authoring and Validation](#schema-authoring-and-validation)
- [🗂️ Registries and Community Resources](#registries-and-community-resources)

<a id="browse-by-task"></a>

## 🧭 Browse by Task

| I want to… | Browse |
| --- | --- |
| Identify what an experiment or study should report | [📋 Reporting Guidelines](#reporting-guidelines) |
| Describe scientific entities, methods, and measurements | [🧩 Scientific Metadata Schemas](#scientific-metadata-schemas) |
| Reuse scientific meanings and measurement units | [🕸️ Ontologies](#ontologies-and-scientific-vocabularies) · [📐 Quantities and Units](#quantities-and-measurement-units) |
| Specify laboratory procedures and instrument interactions | [🧪 Laboratory Protocols and Automation](#laboratory-protocols-and-automation) |
| Run and reproduce computational analyses | [⚙️ Computational Workflows](#computational-workflows) |
| Trace how results were produced and package research artifacts | [🔗 Provenance and Research Objects](#provenance-and-research-objects) |
| Make research resources discoverable and citable | [🔎 Data Discovery and Citation](#data-discovery-and-citation) |
| Build structured templates and validate records | [🛠️ Schema Authoring and Validation](#schema-authoring-and-validation) |
| Find disciplinary standards and communities | [🗂️ Registries and Community Resources](#registries-and-community-resources) |

<a id="legend"></a>

## 🏷️ Legend

Each entry carries one or two resource-type tags. Topic icons guide navigation, and scientific icons mark disciplinary subsections.

| Tag | What you will find |
| --- | --- |
| 📋 `Guideline` | Reporting recommendations, checklists, or documentation templates. |
| 🧩 `Specification` | Data models, schemas, exchange formats, APIs, or protocol and workflow languages. |
| 🕸️ `Vocabulary` | Ontologies, controlled terms, or quantity and unit vocabularies. |
| 🛠️ `Tool` | Software or hosted platforms for authoring, validation, execution, or data management. |
| 🗂️ `Registry` | Catalogs and portals for finding standards or ontologies. |
| 👥 `Community` | Initiatives coordinating disciplinary research data practices and infrastructure. |

<a id="reporting-guidelines"></a>

## 📋 Reporting Guidelines

*Information that should be reported about an experiment, study, or model.*

- [APA JARS](https://apastyle.apa.org/jars) - Reporting standards for quantitative, qualitative, and mixed methods research in psychology. 📋 `Guideline`
- [ASTM D4065](https://doi.org/10.1520/D4065-20) - Standard practice for determining and reporting the dynamic mechanical properties of plastics. Full standard requires access beyond the public scope. 📋 `Guideline`
- [MIAPPE](https://www.miappe.org/) - Minimum information checklist and metadata model for describing plant phenotyping experiments. 📋 `Guideline` 🧩 `Specification`
- [MINSEQE](https://doi.org/10.5281/zenodo.5706412) - Minimum information recommendations for describing high-throughput nucleotide sequencing experiments. 📋 `Guideline`
- [MIQE 2.0](https://doi.org/10.1093/clinchem/hvaf043) - Reporting guidance for quantitative real-time PCR experiments, including experimental design, controls, and analysis. 📋 `Guideline`
- [Model Cards](https://doi.org/10.1145/3287560.3287596) - Structured documentation of machine learning models, intended uses, evaluation conditions, and limitations. 📋 `Guideline`
- [REMBI](https://doi.org/10.1038/s41592-021-01166-8) - Recommended metadata for biological images, linking image data to experimental and acquisition context. 📋 `Guideline`

<a id="scientific-metadata-schemas"></a>

## 🧩 Scientific Metadata Schemas

*Models and exchange formats for scientific entities, experimental conditions, measurements, and results.*

<a id="across-disciplines"></a>

### 🌐 Across Disciplines

- [Allotrope Framework](https://docs.allotrope.org/) - Data formats, models, and ontologies for representing laboratory analytical data and processes. 🧩 `Specification` 🕸️ `Vocabulary`
- [ISA](https://isa-tools.org/format/specification) - Investigation, Study, and Assay model with ISA-Tab and ISA-JSON formats for experimental metadata. 🧩 `Specification`
- [SciSchema.org](https://scischema.org/) - Expert-annotated schemas for scientific process descriptions, published as JSON Schema and SHACL across multiple disciplines. 🧩 `Specification`

<a id="chemistry-and-materials"></a>

### ⚗️ Chemistry and Materials

- [CoreMeta4Cat](https://github.com/nfdi4cat/CoreMeta4Cat) - LinkML metadata reference collection for catalysis research. 🧩 `Specification`
- [Crystallographic Information Framework](https://www.iucr.org/resources/cif) - Exchange format and dictionaries for crystallographic structures, experiments, and results. 🧩 `Specification`
- [EnzymeML](https://enzymeml.github.io/) - Exchange format for enzyme reaction experiments, including reaction conditions and kinetic measurements. 🧩 `Specification`
- [NanoMine](https://pubs.aip.org/aip/apm/article/6/11/111108/121743/NanoMine-schema-An-extensible-data-representation) - Polymer nanocomposite data schema connecting composition, processing, characterization, and material properties. 🧩 `Specification`
- [NeXus](https://fairmat-nfdi.github.io/nexus_definitions/) - Definitions for organizing scientific measurements and associated metadata, including technique-specific application definitions. 🧩 `Specification`
- [NOMAD Metainfo](https://docs.nomad-lab.eu/reference/metainfo.html) - Extensible metadata framework for describing materials science calculations, experiments, and their results. 🧩 `Specification`
- [Open Reaction Database](https://github.com/open-reaction-database/ord-schema) - Reaction data model and tools for recording chemical inputs, conditions, procedures, and outcomes. 🧩 `Specification` 🛠️ `Tool`
- [OPTIMADE](https://www.optimade.org/) - Common API specification and data structures for querying interoperable materials databases. 🧩 `Specification`

<a id="biology-medicine-and-neuroscience"></a>

### 🧬 Biology, Medicine, and Neuroscience

- [BIDS](https://bids-specification.readthedocs.io/en/stable/) - Conventions for organizing neuroimaging and related data with structured metadata and directory layouts. 🧩 `Specification`
- [CDISC](https://www.cdisc.org/standards) - Standards for representing and exchanging clinical research data from collection through analysis and submission. 🧩 `Specification`
- [DICOM](https://www.dicomstandard.org/current) - Standard for medical imaging information, including image objects, acquisition metadata, and exchange services. 🧩 `Specification`
- [MIxS](https://genomicsstandardsconsortium.github.io/mixs/) - Minimum information checklists and environmental extensions for describing sequence data and their sampling context. 📋 `Guideline` 🧩 `Specification`
- [NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/docs/packages/) - Attribute packages for describing biological source materials used in sequencing and other experiments. 🧩 `Specification`
- [Neurodata Without Borders](https://nwb.org/) - Data standard and software ecosystem for neurophysiology recordings and experimental metadata. 🧩 `Specification`
- [OME Data Model](https://docs.openmicroscopy.org/ome-model/6.3.1/) - Model for microscopy images, instruments, acquisition settings, and associated metadata. 🧩 `Specification`
- [OME-Zarr](https://ngff.openmicroscopy.org/) - Next-generation file format for multidimensional bioimaging data and metadata using Zarr storage. 🧩 `Specification`
- [openEHR](https://specifications.openehr.org/) - Specifications and archetype-based models for interoperable electronic health record information. 🧩 `Specification`
- [openMINDS](https://github.com/openMetadataInitiative/openMINDS) - Modular metadata schemas for neuroscience research products, specimens, activities, and their relationships. 🧩 `Specification`
- [SBML](https://sbml.org/) - Exchange format for computational models of biological processes, including reaction networks and model parameters. 🧩 `Specification`

<a id="earth-and-environmental-sciences"></a>

### 🌍 Earth and Environmental Sciences

- [CF Conventions](https://cfconventions.org/) - Climate and Forecast metadata conventions for interpreting variables, coordinates, and units in scientific datasets. 🧩 `Specification`
- [Darwin Core](https://dwc.tdwg.org/) - Standard terms for sharing biodiversity information about organisms, occurrences, sampling events, and related entities. 🕸️ `Vocabulary`
- [Ecological Metadata Language](https://eml.ecoinformatics.org/) - Metadata standard for describing ecological datasets, methods, coverage, entities, and attributes. 🧩 `Specification`

<a id="physics-and-astronomy"></a>

### ⚛️ Physics and Astronomy

- [Core Scientific Metadata Model](https://icatproject-contrib.github.io/CSMD/) - Model for facility science metadata linking investigations, samples, instruments, datasets, and data files. 🧩 `Specification`
- [EDM4hep](https://github.com/key4hep/EDM4hep) - Common event data model for high-energy physics simulation, reconstruction, and analysis. 🧩 `Specification`
- [FITS](https://fits.gsfc.nasa.gov/fits_standard.html) - Standard format for astronomical data with headers describing arrays, tables, and observations. 🧩 `Specification`
- [HEPData Submission Format](https://hepdata-submission.readthedocs.io/en/latest/) - YAML format for high-energy physics tables, variables, uncertainties, and associated submission metadata. 🧩 `Specification`
- [IVOA Standards](https://www.ivoa.net/documents/) - Specifications for interoperable astronomical data models, discovery, access, and exchange within the Virtual Observatory. 🧩 `Specification`

<a id="social-and-behavioral-sciences"></a>

### 🧠 Social and Behavioral Sciences

- [DDI](https://ddialliance.org/) - Standards for describing social science studies, instruments, variables, and research data across their lifecycle. 🧩 `Specification`
- [Psych-DS](https://psychds-docs.readthedocs.io/en/latest/) - Dataset organization and metadata specification for psychological research data. 🧩 `Specification`

<a id="ontologies-and-scientific-vocabularies"></a>

## 🕸️ Ontologies and Scientific Vocabularies

*Shared terms and relationships for expressing scientific meaning.*

- [Chemical Methods Ontology](https://obofoundry.org/ontology/chmo.html) - Vocabulary for methods used to collect, prepare, and characterize chemical and material samples. 🕸️ `Vocabulary`
- [Cognitive Atlas](https://www.cognitiveatlas.org/) - Knowledge base connecting cognitive concepts to experimental tasks and their relationships. 🕸️ `Vocabulary`
- [EMMO](https://github.com/emmo-repo/EMMO) - Ontological framework for representing materials, physical phenomena, measurements, and modeling concepts. 🕸️ `Vocabulary`
- [HED](https://www.hedtags.org/hed-resources/hed-specification/01_Introduction.html) - Hierarchical Event Descriptors for machine-readable annotation of events in experimental data. 🕸️ `Vocabulary`
- [HED Task Models](https://www.hedtags.org/hed-task/) - Structured task descriptions connecting experimental designs, conditions, and cognitive processes. 🧩 `Specification`
- [Metadata4Ing](https://w3id.org/nfdi4ing/metadata4ing/) - Ontology for describing research data generation, investigated objects, methods, tools, and participants. 🕸️ `Vocabulary`
- [OBI](https://obi-ontology.org/) - Ontology for Biomedical Investigations covering study designs, assays, instruments, materials, and data. 🕸️ `Vocabulary`
- [PMD Core Ontology](https://w3id.org/pmd/co/) - Ontology for connecting materials, processes, equipment, and data in materials science and engineering. 🕸️ `Vocabulary`
- [SMART Protocols](https://pmc.ncbi.nlm.nih.gov/articles/PMC5683383/) - Ontology for representing experimental protocols, including steps, reagents, equipment, and sample information. 🕸️ `Vocabulary`
- [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) - W3C ontologies for sensors, observations, sampling, actuators, and their scientific context. 🕸️ `Vocabulary`
- [The World Avatar](https://github.com/TheWorldAvatar) - Knowledge graph ecosystem with domain ontologies and agents, including chemistry and laboratory representations. 🕸️ `Vocabulary` 🛠️ `Tool`

<a id="quantities-and-measurement-units"></a>

## 📐 Quantities and Measurement Units

*Vocabularies for stating what was measured and how its value is expressed.*

- [Ontology of Units of Measure](https://github.com/HajoRijgersberg/OM) - Ontology of quantities, units, dimensions, and measurement scales for scientific applications. 🕸️ `Vocabulary`
- [QUDT](https://www.qudt.org/) - Linked vocabularies of quantity kinds, units, dimension vectors, and conversion information. 🕸️ `Vocabulary`
- [UCUM](https://ucum.org/ucum) - Unified Code for Units of Measure for unambiguous machine communication of measurement units. 🧩 `Specification`

<a id="laboratory-protocols-and-automation"></a>

## 🧪 Laboratory Protocols and Automation

*Representing procedures, recording laboratory work, and communicating with instruments.*

- [Autoprotocol](https://autoprotocol.org/) - Structured language for specifying experimental operations and their parameters for laboratory automation. 🧩 `Specification`
- [Chemotion](https://chemotion.net/) - Electronic laboratory notebook and repository for recording, managing, and sharing chemical experiments and analytical data. 🛠️ `Tool`
- [LabOP](https://bioprotocols.github.io/labop/) - Laboratory Open Protocol language for representing protocol primitives, control flow, and protocol execution. 🧩 `Specification` 🛠️ `Tool`
- [protocols.io](https://www.protocols.io/) - Platform for publishing, versioning, and sharing step-by-step research protocols. 🛠️ `Tool`
- [SiLA 2](https://sila-standard.com/) - Communication standard for integrating laboratory instruments, services, and automation software. 🧩 `Specification`
- [XDL](https://pubmed.ncbi.nlm.nih.gov/33004517/) - Chemical Description Language for representing synthesis procedures in a form that supports automated execution. 🧩 `Specification`

<a id="computational-workflows"></a>

## ⚙️ Computational Workflows

*Specifying and executing scientific analyses and simulations.*

- [AiiDA](https://www.aiida.net/) - Workflow infrastructure for automated computational science with persistent data provenance. 🛠️ `Tool`
- [Common Workflow Language](https://www.commonwl.org/specification/) - Open specifications for describing command-line tools and portable computational workflows. 🧩 `Specification`
- [REANA](https://www.reana.io/) - Platform for running reproducible, containerized scientific analysis workflows. 🛠️ `Tool`
- [SED-ML](https://sed-ml.org/) - Simulation Experiment Description Markup Language for specifying model simulations, analyses, and outputs. 🧩 `Specification`

<a id="provenance-and-research-objects"></a>

## 🔗 Provenance and Research Objects

*Recording what happened and packaging the artifacts needed to understand or reproduce it.*

- [BioCompute Objects](https://docs.biocomputeobject.org/) - Structured records of computational analyses, including execution, parameters, inputs, outputs, and provenance. 🧩 `Specification`
- [CERN Analysis Preservation](https://cernanalysispreservation.readthedocs.io/en/latest/) - Platform for preserving particle physics analyses with their documentation, software, datasets, and workflows. 🛠️ `Tool`
- [COMBINE Archive](https://co.mbine.org/standards/) - Archive format for bundling computational biology models, simulation descriptions, and associated metadata. 🧩 `Specification`
- [Nanopublications](https://nanopub.net/) - Small, identifiable knowledge publications that package assertions with provenance and publication information. 🧩 `Specification`
- [PROV-O](https://www.w3.org/TR/prov-o/) - W3C ontology for expressing provenance through entities, activities, agents, and their relationships. 🕸️ `Vocabulary`
- [RO-Crate](https://www.researchobject.org/ro-crate/) - Lightweight packaging of research data, software, and contextual metadata using JSON-LD. 🧩 `Specification`
- [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/) - RO-Crate profiles for describing workflow execution and linking inputs, outputs, tools, and provenance. 🧩 `Specification`

<a id="data-discovery-and-citation"></a>

## 🔎 Data Discovery and Citation

*Describing research resources so that people and services can find, interpret, and cite them.*

- [Bioschemas](https://bioschemas.org/) - Schema.org profiles and types for making life science resources discoverable through structured web metadata. 🧩 `Specification` 🕸️ `Vocabulary`
- [Croissant](https://mlcommons.org/working-groups/data/croissant/) - Machine-readable dataset descriptions for machine learning, including data resources, structure, and semantics. 🧩 `Specification`
- [DataCite Metadata Schema](https://schema.datacite.org/) - Metadata for identifying, citing, and connecting research outputs through persistent identifiers. 🧩 `Specification`
- [Data Tag Suite](https://doi.org/10.1038/sdata.2017.59) - DATS metadata model for describing datasets to support discovery across disciplines. 🧩 `Specification`
- [DCAT](https://www.w3.org/TR/vocab-dcat-3/) - W3C vocabulary for describing data catalogs, datasets, distributions, and data services. 🕸️ `Vocabulary`
- [Dublin Core Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) - General-purpose terms for resource description, including creators, subjects, rights, and relationships. 🕸️ `Vocabulary`
- [EarthChem](https://www.earthchem.org/) - Geochemical data infrastructure with data submission templates, vocabularies, and repository services. 🛠️ `Tool`
- [Schema.org](https://schema.org/) - Shared web vocabulary with terms for datasets, research resources, actions, and measurements. 🕸️ `Vocabulary`
- [Science-on-Schema.org (SOSO)](https://github.com/ESIPFed/science-on-schema.org) - Community guidelines for describing scientific datasets and repositories using Schema.org. 🧩 `Specification`

<a id="schema-authoring-and-validation"></a>

## 🛠️ Schema Authoring and Validation

*Creating structured models, connecting them to vocabularies, and checking data against constraints.*

- [CEDAR](https://metadatacenter.org/) - Tools for building ontology-linked metadata templates and collecting structured research metadata. 🛠️ `Tool`
- [JSON-LD](https://www.w3.org/TR/json-ld11/) - JSON-based format for expressing linked data and connecting data fields to shared identifiers. 🧩 `Specification`
- [JSON Schema](https://json-schema.org/) - Vocabulary for describing JSON data structures and validating types, required properties, and other constraints. 🧩 `Specification`
- [LinkML](https://linkml.io/linkml/) - Modeling framework for defining schemas in YAML and generating validation, documentation, and exchange artifacts. 🧩 `Specification` 🛠️ `Tool`
- [NIST Materials Data Curation System](https://www.nist.gov/programs-projects/materials-data-curation-system) - Schema-driven infrastructure for collecting and sharing structured materials data. 🛠️ `Tool`
- [ORKG Templates](https://orkg.org/) - Templates for structuring research contributions as comparable knowledge graph descriptions. 🛠️ `Tool`
- [pySHACL](https://github.com/RDFLib/pySHACL) - Python implementation for validating RDF data graphs against SHACL shapes. 🛠️ `Tool`
- [SchemaMiner](https://github.com/sciknoworg/schema-miner) - Scientific schema mining from literature with iterative refinement and human review. 🛠️ `Tool`
- [SHACL](https://www.w3.org/TR/shacl/) - W3C language for defining and validating constraints over RDF graphs. 🧩 `Specification`

<a id="registries-and-community-resources"></a>

## 🗂️ Registries and Community Resources

*Finding standards, reusable terms, and the communities developing them.*

- [DCMI Metadata Standards Index](https://msi.dublincore.org/) - Index of metadata standards and related specifications for discovering reusable description approaches. 🗂️ `Registry`
- [FAIRsharing](https://fairsharing.org/) - Registry connecting data and metadata standards with databases, policies, and research communities. 🗂️ `Registry`
- [MatPortal](https://matportal.org/) - Portal for finding and exploring ontologies relevant to materials science. 🗂️ `Registry`
- [NFDI-MatWerk](https://nfdi-matwerk.de/) - Research data infrastructure community for materials science and engineering. 👥 `Community`
- [NFDI4Cat](https://github.com/nfdi4cat) - Catalysis research data community developing infrastructure, standards, and interoperable data practices. 👥 `Community`
- [NFDI4Chem](https://www.nfdi4chem.de/) - Chemistry research data initiative providing standards guidance, tools, and infrastructure for FAIR data. 👥 `Community`
- [NFDI4Ing](https://nfdi4ing.de/) - Engineering research data community developing services, metadata approaches, and data management guidance. 👥 `Community`
- [OBO Foundry](https://obofoundry.org/) - Coordinated collection of interoperable ontologies for biological and biomedical research. 🗂️ `Registry`
- [RDA Metadata Standards Catalog](https://rdamsc.bath.ac.uk/) - Catalog of disciplinary metadata standards and the tools and organizations supporting them. 🗂️ `Registry`

<a id="contributing"></a>

## 🤝 Contributing

Suggest additions or corrections through an [issue](https://github.com/scischema/awesome-machine-actionable-science/issues) or [pull request](https://github.com/scischema/awesome-machine-actionable-science/pulls). Include an authoritative public link, a short description of the resource's scientific use, and the most appropriate category. Prefer documented, reusable resources with a clear relationship to structured scientific information. Choose up to two resource tags from the [legend](#legend). Check for duplicates and keep descriptions factual, concise, and ending with a period before the tags.

<a id="license"></a>

## ⚖️ License

This list is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Linked resources retain their own licenses and access conditions.

<a id="acknowledgements"></a>

## ✨ Acknowledgements

Maintained by the [SciSchema community](https://github.com/scischema). Initial organization and editing were assisted by [OpenAI Codex](https://openai.com/codex/); scientific corrections and community contributions are welcome.
