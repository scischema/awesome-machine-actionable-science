# Awesome Machine-Actionable Science [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Scientific knowledge, experiments, and research data represented in forms that computers can interpret, validate, exchange, and execute.

A curated list of scientific metadata schemas, reporting standards, ontologies, protocol languages, and tools. Browse by purpose, with disciplinary subsections for scientific data models. The categories distinguish reporting requirements, descriptive models, semantic vocabularies, and executable workflows.

## Contents

- [Browse by Task](#browse-by-task)
- [Reporting Guidelines](#reporting-guidelines)
- [Scientific Metadata Schemas](#scientific-metadata-schemas)
  - [Across Disciplines](#across-disciplines)
  - [Chemistry and Materials](#chemistry-and-materials)
  - [Biology, Medicine, and Neuroscience](#biology-medicine-and-neuroscience)
  - [Earth and Environmental Sciences](#earth-and-environmental-sciences)
  - [Physics and Astronomy](#physics-and-astronomy)
  - [Social and Behavioral Sciences](#social-and-behavioral-sciences)
- [Ontologies and Scientific Vocabularies](#ontologies-and-scientific-vocabularies)
- [Quantities and Measurement Units](#quantities-and-measurement-units)
- [Laboratory Protocols and Automation](#laboratory-protocols-and-automation)
- [Computational Workflows](#computational-workflows)
- [Provenance and Research Objects](#provenance-and-research-objects)
- [Data Discovery and Citation](#data-discovery-and-citation)
- [Schema Authoring and Validation](#schema-authoring-and-validation)
- [Registries and Community Resources](#registries-and-community-resources)

## Browse by Task

| I want to… | Browse |
| --- | --- |
| Identify what an experiment or study should report | [Reporting Guidelines](#reporting-guidelines) |
| Describe scientific entities, methods, and measurements | [Scientific Metadata Schemas](#scientific-metadata-schemas) |
| Reuse scientific meanings and measurement units | [Ontologies](#ontologies-and-scientific-vocabularies) · [Quantities and Units](#quantities-and-measurement-units) |
| Specify laboratory procedures and instrument interactions | [Laboratory Protocols and Automation](#laboratory-protocols-and-automation) |
| Run and reproduce computational analyses | [Computational Workflows](#computational-workflows) |
| Trace how results were produced and package research artifacts | [Provenance and Research Objects](#provenance-and-research-objects) |
| Make research resources discoverable and citable | [Data Discovery and Citation](#data-discovery-and-citation) |
| Build structured templates and validate records | [Schema Authoring and Validation](#schema-authoring-and-validation) |
| Find disciplinary standards and communities | [Registries and Community Resources](#registries-and-community-resources) |

## Reporting Guidelines

*Information that should be reported about an experiment, study, or model.*

- [APA JARS](https://apastyle.apa.org/jars) - Reporting standards for quantitative, qualitative, and mixed methods research in psychology.
- [ASTM D4065](https://doi.org/10.1520/D4065-20) - Standard practice for determining and reporting the dynamic mechanical properties of plastics. Full standard requires access beyond the public scope.
- [MIAPPE](https://www.miappe.org/) - Minimum information checklist and metadata model for describing plant phenotyping experiments.
- [MINSEQE](https://doi.org/10.5281/zenodo.5706412) - Minimum information recommendations for describing high-throughput nucleotide sequencing experiments.
- [MIQE 2.0](https://doi.org/10.1093/clinchem/hvaf043) - Reporting guidance for quantitative real-time PCR experiments, including experimental design, controls, and analysis.
- [Model Cards](https://doi.org/10.1145/3287560.3287596) - Structured documentation of machine learning models, intended uses, evaluation conditions, and limitations.
- [REMBI](https://doi.org/10.1038/s41592-021-01166-8) - Recommended metadata for biological images, linking image data to experimental and acquisition context.

## Scientific Metadata Schemas

*Models and exchange formats for scientific entities, experimental conditions, measurements, and results.*

### Across Disciplines

- [Allotrope Framework](https://docs.allotrope.org/) - Data formats, models, and ontologies for representing laboratory analytical data and processes.
- [ISA](https://isa-tools.org/format/specification) - Investigation, Study, and Assay model with ISA-Tab and ISA-JSON formats for experimental metadata.
- [SciSchema.org](https://scischema.org/) - Expert-annotated schemas for scientific process descriptions, published as JSON Schema and SHACL across multiple disciplines.

### Chemistry and Materials

- [CoreMeta4Cat](https://github.com/nfdi4cat/CoreMeta4Cat) - LinkML metadata reference collection for catalysis research.
- [Crystallographic Information Framework](https://www.iucr.org/resources/cif) - Exchange format and dictionaries for crystallographic structures, experiments, and results.
- [EnzymeML](https://enzymeml.github.io/) - Exchange format for enzyme reaction experiments, including reaction conditions and kinetic measurements.
- [NanoMine](https://pubs.aip.org/aip/apm/article/6/11/111108/121743/NanoMine-schema-An-extensible-data-representation) - Polymer nanocomposite data schema connecting composition, processing, characterization, and material properties.
- [NeXus](https://fairmat-nfdi.github.io/nexus_definitions/) - Definitions for organizing scientific measurements and associated metadata, including technique-specific application definitions.
- [NOMAD Metainfo](https://docs.nomad-lab.eu/reference/metainfo.html) - Extensible metadata framework for describing materials science calculations, experiments, and their results.
- [Open Reaction Database](https://github.com/open-reaction-database/ord-schema) - Reaction data model and tools for recording chemical inputs, conditions, procedures, and outcomes.
- [OPTIMADE](https://www.optimade.org/) - Common API specification and data structures for querying interoperable materials databases.

### Biology, Medicine, and Neuroscience

- [BIDS](https://bids-specification.readthedocs.io/en/stable/) - Conventions for organizing neuroimaging and related data with structured metadata and directory layouts.
- [CDISC](https://www.cdisc.org/standards) - Standards for representing and exchanging clinical research data from collection through analysis and submission.
- [DICOM](https://www.dicomstandard.org/current) - Standard for medical imaging information, including image objects, acquisition metadata, and exchange services.
- [MIxS](https://genomicsstandardsconsortium.github.io/mixs/) - Minimum information checklists and environmental extensions for describing sequence data and their sampling context.
- [NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/docs/packages/) - Attribute packages for describing biological source materials used in sequencing and other experiments.
- [Neurodata Without Borders](https://nwb.org/) - Data standard and software ecosystem for neurophysiology recordings and experimental metadata.
- [OME Data Model](https://docs.openmicroscopy.org/ome-model/6.3.1/) - Model for microscopy images, instruments, acquisition settings, and associated metadata.
- [OME-Zarr](https://ngff.openmicroscopy.org/) - Next-generation file format for multidimensional bioimaging data and metadata using Zarr storage.
- [openEHR](https://specifications.openehr.org/) - Specifications and archetype-based models for interoperable electronic health record information.
- [openMINDS](https://github.com/openMetadataInitiative/openMINDS) - Modular metadata schemas for neuroscience research products, specimens, activities, and their relationships.
- [SBML](https://sbml.org/) - Exchange format for computational models of biological processes, including reaction networks and model parameters.

### Earth and Environmental Sciences

- [CF Conventions](https://cfconventions.org/) - Climate and Forecast metadata conventions for interpreting variables, coordinates, and units in scientific datasets.
- [Darwin Core](https://dwc.tdwg.org/) - Standard terms for sharing biodiversity information about organisms, occurrences, sampling events, and related entities.
- [Ecological Metadata Language](https://eml.ecoinformatics.org/) - Metadata standard for describing ecological datasets, methods, coverage, entities, and attributes.

### Physics and Astronomy

- [Core Scientific Metadata Model](https://icatproject-contrib.github.io/CSMD/) - Model for facility science metadata linking investigations, samples, instruments, datasets, and data files.
- [EDM4hep](https://github.com/key4hep/EDM4hep) - Common event data model for high-energy physics simulation, reconstruction, and analysis.
- [FITS](https://fits.gsfc.nasa.gov/fits_standard.html) - Standard format for astronomical data with headers describing arrays, tables, and observations.
- [HEPData Submission Format](https://hepdata-submission.readthedocs.io/en/latest/) - YAML format for high-energy physics tables, variables, uncertainties, and associated submission metadata.
- [IVOA Standards](https://www.ivoa.net/documents/) - Specifications for interoperable astronomical data models, discovery, access, and exchange within the Virtual Observatory.

### Social and Behavioral Sciences

- [DDI](https://ddialliance.org/) - Standards for describing social science studies, instruments, variables, and research data across their lifecycle.
- [Psych-DS](https://psychds-docs.readthedocs.io/en/latest/) - Dataset organization and metadata specification for psychological research data.

## Ontologies and Scientific Vocabularies

*Shared terms and relationships for expressing scientific meaning.*

- [Chemical Methods Ontology](https://obofoundry.org/ontology/chmo.html) - Vocabulary for methods used to collect, prepare, and characterize chemical and material samples.
- [Cognitive Atlas](https://www.cognitiveatlas.org/) - Knowledge base connecting cognitive concepts to experimental tasks and their relationships.
- [EMMO](https://github.com/emmo-repo/EMMO) - Ontological framework for representing materials, physical phenomena, measurements, and modeling concepts.
- [HED](https://www.hedtags.org/hed-resources/hed-specification/01_Introduction.html) - Hierarchical Event Descriptors for machine-readable annotation of events in experimental data.
- [HED Task Models](https://www.hedtags.org/hed-task/) - Structured task descriptions connecting experimental designs, conditions, and cognitive processes.
- [Metadata4Ing](https://w3id.org/nfdi4ing/metadata4ing/) - Ontology for describing research data generation, investigated objects, methods, tools, and participants.
- [OBI](https://obi-ontology.org/) - Ontology for Biomedical Investigations covering study designs, assays, instruments, materials, and data.
- [PMD Core Ontology](https://w3id.org/pmd/co/) - Ontology for connecting materials, processes, equipment, and data in materials science and engineering.
- [SMART Protocols](https://pmc.ncbi.nlm.nih.gov/articles/PMC5683383/) - Ontology for representing experimental protocols, including steps, reagents, equipment, and sample information.
- [SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) - W3C ontologies for sensors, observations, sampling, actuators, and their scientific context.
- [The World Avatar](https://github.com/TheWorldAvatar) - Knowledge graph ecosystem with domain ontologies and agents, including chemistry and laboratory representations.

## Quantities and Measurement Units

*Vocabularies for stating what was measured and how its value is expressed.*

- [Ontology of Units of Measure](https://github.com/HajoRijgersberg/OM) - Ontology of quantities, units, dimensions, and measurement scales for scientific applications.
- [QUDT](https://www.qudt.org/) - Linked vocabularies of quantity kinds, units, dimension vectors, and conversion information.
- [UCUM](https://ucum.org/ucum) - Unified Code for Units of Measure for unambiguous machine communication of measurement units.

## Laboratory Protocols and Automation

*Representing procedures, recording laboratory work, and communicating with instruments.*

- [Autoprotocol](https://autoprotocol.org/) - Structured language for specifying experimental operations and their parameters for laboratory automation.
- [Chemotion](https://chemotion.net/) - Electronic laboratory notebook and repository for recording, managing, and sharing chemical experiments and analytical data.
- [LabOP](https://bioprotocols.github.io/labop/) - Laboratory Open Protocol language for representing protocol primitives, control flow, and protocol execution.
- [protocols.io](https://www.protocols.io/) - Platform for publishing, versioning, and sharing step-by-step research protocols.
- [SiLA 2](https://sila-standard.com/) - Communication standard for integrating laboratory instruments, services, and automation software.
- [XDL](https://pubmed.ncbi.nlm.nih.gov/33004517/) - Chemical Description Language for representing synthesis procedures in a form that supports automated execution.

## Computational Workflows

*Specifying and executing scientific analyses and simulations.*

- [AiiDA](https://www.aiida.net/) - Workflow infrastructure for automated computational science with persistent data provenance.
- [Common Workflow Language](https://www.commonwl.org/specification/) - Open specifications for describing command-line tools and portable computational workflows.
- [REANA](https://www.reana.io/) - Platform for running reproducible, containerized scientific analysis workflows.
- [SED-ML](https://sed-ml.org/) - Simulation Experiment Description Markup Language for specifying model simulations, analyses, and outputs.

## Provenance and Research Objects

*Recording what happened and packaging the artifacts needed to understand or reproduce it.*

- [BioCompute Objects](https://docs.biocomputeobject.org/) - Structured records of computational analyses, including execution, parameters, inputs, outputs, and provenance.
- [CERN Analysis Preservation](https://cernanalysispreservation.readthedocs.io/en/latest/) - Platform for preserving particle physics analyses with their documentation, software, datasets, and workflows.
- [COMBINE Archive](https://co.mbine.org/standards/) - Archive format for bundling computational biology models, simulation descriptions, and associated metadata.
- [Nanopublications](https://nanopub.net/) - Small, identifiable knowledge publications that package assertions with provenance and publication information.
- [PROV-O](https://www.w3.org/TR/prov-o/) - W3C ontology for expressing provenance through entities, activities, agents, and their relationships.
- [RO-Crate](https://www.researchobject.org/ro-crate/) - Lightweight packaging of research data, software, and contextual metadata using JSON-LD.
- [Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/) - RO-Crate profiles for describing workflow execution and linking inputs, outputs, tools, and provenance.

## Data Discovery and Citation

*Describing research resources so that people and services can find, interpret, and cite them.*

- [Bioschemas](https://bioschemas.org/) - Schema.org profiles and types for making life science resources discoverable through structured web metadata.
- [Croissant](https://mlcommons.org/working-groups/data/croissant/) - Machine-readable dataset descriptions for machine learning, including data resources, structure, and semantics.
- [DataCite Metadata Schema](https://schema.datacite.org/) - Metadata for identifying, citing, and connecting research outputs through persistent identifiers.
- [Data Tag Suite](https://doi.org/10.1038/sdata.2017.59) - DATS metadata model for describing datasets to support discovery across disciplines.
- [DCAT](https://www.w3.org/TR/vocab-dcat-3/) - W3C vocabulary for describing data catalogs, datasets, distributions, and data services.
- [Dublin Core Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) - General-purpose terms for resource description, including creators, subjects, rights, and relationships.
- [EarthChem](https://www.earthchem.org/) - Geochemical data infrastructure with data submission templates, vocabularies, and repository services.
- [Schema.org](https://schema.org/) - Shared web vocabulary with terms for datasets, research resources, actions, and measurements.
- [Science-on-Schema.org (SOSO)](https://github.com/ESIPFed/science-on-schema.org) - Community guidelines for describing scientific datasets and repositories using Schema.org.

## Schema Authoring and Validation

*Creating structured models, connecting them to vocabularies, and checking data against constraints.*

- [CEDAR](https://metadatacenter.org/) - Tools for building ontology-linked metadata templates and collecting structured research metadata.
- [JSON-LD](https://www.w3.org/TR/json-ld11/) - JSON-based format for expressing linked data and connecting data fields to shared identifiers.
- [JSON Schema](https://json-schema.org/) - Vocabulary for describing JSON data structures and validating types, required properties, and other constraints.
- [LinkML](https://linkml.io/linkml/) - Modeling framework for defining schemas in YAML and generating validation, documentation, and exchange artifacts.
- [NIST Materials Data Curation System](https://www.nist.gov/programs-projects/materials-data-curation-system) - Schema-driven infrastructure for collecting and sharing structured materials data.
- [ORKG Templates](https://orkg.org/) - Templates for structuring research contributions as comparable knowledge graph descriptions.
- [pySHACL](https://github.com/RDFLib/pySHACL) - Python implementation for validating RDF data graphs against SHACL shapes.
- [SchemaMiner](https://github.com/sciknoworg/schema-miner) - Scientific schema mining from literature with iterative refinement and human review.
- [SHACL](https://www.w3.org/TR/shacl/) - W3C language for defining and validating constraints over RDF graphs.

## Registries and Community Resources

*Finding standards, reusable terms, and the communities developing them.*

- [DCMI Metadata Standards Index](https://msi.dublincore.org/) - Index of metadata standards and related specifications for discovering reusable description approaches.
- [FAIRsharing](https://fairsharing.org/) - Registry connecting data and metadata standards with databases, policies, and research communities.
- [MatPortal](https://matportal.org/) - Portal for finding and exploring ontologies relevant to materials science.
- [NFDI-MatWerk](https://nfdi-matwerk.de/) - Research data infrastructure community for materials science and engineering.
- [NFDI4Cat](https://github.com/nfdi4cat) - Catalysis research data community developing infrastructure, standards, and interoperable data practices.
- [NFDI4Chem](https://www.nfdi4chem.de/) - Chemistry research data initiative providing standards guidance, tools, and infrastructure for FAIR data.
- [NFDI4Ing](https://nfdi4ing.de/) - Engineering research data community developing services, metadata approaches, and data management guidance.
- [OBO Foundry](https://obofoundry.org/) - Coordinated collection of interoperable ontologies for biological and biomedical research.
- [RDA Metadata Standards Catalog](https://rdamsc.bath.ac.uk/) - Catalog of disciplinary metadata standards and the tools and organizations supporting them.

## Contributing

Suggest additions or corrections through an [issue](https://github.com/scischema/awesome-machine-actionable-science/issues) or [pull request](https://github.com/scischema/awesome-machine-actionable-science/pulls). Include an authoritative public link, a short description of the resource's scientific use, and the most appropriate category. Prefer documented, reusable resources with a clear relationship to structured scientific information. Check for duplicates and keep descriptions factual, concise, and ending with a period.

## License

This list is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Linked resources retain their own licenses and access conditions.

## Acknowledgements

Maintained by the [SciSchema community](https://github.com/scischema). Initial organization and editing were assisted by [OpenAI Codex](https://openai.com/codex/); scientific corrections and community contributions are welcome.
