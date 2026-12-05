# Awesome Machine-Actionable Science [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Scientific knowledge, experiments, and research data represented in forms that computers can interpret, validate, exchange, and execute.

A curated list of schemas, standards, vocabularies, protocols, and tools for describing experiments, exchanging scientific data, and supporting reproducible research.

**Choose your route:** [New to the topic?](#start-here) · [Browse by domain](#browse-by-domain) · [Find a resource by name](#a-z-index) · [Understand the tags](#legend).

<a id="contents"></a>

## 📑 Contents

🌱 [Start Here](#start-here)<br>
🧭 [Find Resources](#find-resources)<br>
📋 [Reporting Guidelines](#reporting-guidelines)<br>
🧩 [Scientific Data Models and Formats](#scientific-data-models-and-formats)<br>
🕸️ [Scientific Meaning and Measurement](#scientific-meaning-and-measurement)<br>
🧪 [Protocols, Workflows, and Laboratory Tools](#protocols-workflows-and-laboratory-tools)<br>
🔗 [Provenance and Research Objects](#provenance-and-research-objects)<br>
🔎 [Data Discovery and Citation](#data-discovery-and-citation)<br>
🛠️ [Schema Authoring and Validation](#schema-authoring-and-validation)<br>
🗂️ [Standards Registries and Communities](#standards-registries-and-communities)

<a id="browse-by-task"></a>
<a id="start-here"></a>

## 🌱 Start Here

Start with the question you need to answer. The examples illustrate complementary roles; choose resources that fit your discipline and data format. Each row links to examples and the full thematic section.

| Your question | Look for | Examples |
| --- | --- | --- |
| What should I report? | A reporting checklist for the experiment or study. | [MIQE 2.0](#resource-miqe-20) for qPCR; [MINSEQE](#resource-minseqe) for sequencing.<br>→ [📋 Reporting Guidelines](#reporting-guidelines) |
| How should I structure my records? | A data model defining scientific entities, fields, and relationships. | [ISA](#resource-isa) for experimental metadata; [SciSchema.org](#resource-scischemaorg) for scientific process descriptions; [Open Reaction Database](#resource-open-reaction-database) for reactions.<br>→ [🧩 Scientific Data Models and Formats](#scientific-data-models-and-formats) |
| How do I give fields shared meaning? | Vocabularies for scientific concepts, quantities, and units. | [OBI](#resource-obi) for investigations; [QUDT](#resource-qudt) for quantities and units.<br>→ [🕸️ Scientific Meaning and Measurement](#scientific-meaning-and-measurement) |
| How do I check that records follow a schema? | A constraint language and a validator for the data format. | [JSON Schema](#resource-json-schema) for JSON; [SHACL](#resource-shacl) for RDF; [pySHACL](#resource-pyshacl) to run SHACL validation.<br>→ [🛠️ Schema Authoring and Validation](#schema-authoring-and-validation) |
| How can I specify repeatable work? | A protocol or workflow language suited to the operations. | [LabOP](#resource-labop) for laboratory procedures; [CWL](#resource-common-workflow-language) for computational workflows.<br>→ [🧪 Protocols, Workflows, and Laboratory Tools](#protocols-workflows-and-laboratory-tools) |
| How do I trace and package the results? | Provenance records and research-object packaging. | [PROV-O](#resource-prov-o) for provenance; [RO-Crate](#resource-ro-crate) for packaging artifacts and metadata.<br>→ [🔗 Provenance and Research Objects](#provenance-and-research-objects) |
| How can others find and cite my data? | Metadata for publishing, indexing, and identifying research outputs. | [DataCite](#resource-datacite-metadata-schema) for citation metadata; [DCAT](#resource-dcat) for data catalogs.<br>→ [🔎 Data Discovery and Citation](#data-discovery-and-citation) |
| Where can I find standards and communities? | A registry of standards and vocabularies, or a disciplinary research data community. | [FAIRsharing](#resource-fairsharing) for standards; [NFDI4Chem](#resource-nfdi4chem) for chemistry research data.<br>→ [🗂️ Standards Registries and Communities](#standards-registries-and-communities) |

**How the pieces fit:** a reporting guideline identifies information to capture; a scientific data model structures it; a vocabulary supplies shared terms; a validator checks encoded constraints. Protocols, provenance, and discovery metadata support execution, traceability, and reuse.

**SciSchema.org’s role:** [SciSchema.org](#resource-scischemaorg) supplies expert-annotated schemas for describing specific scientific processes across disciplines, with JSON Schema and SHACL representations. These process schemas complement reporting guidelines, scientific vocabularies, and workflow languages.

<a id="find-resources"></a>

## 🧭 Find Resources

Open one of the three dropdown indexes below, or use the [thematic contents](#contents). Resource descriptions appear once; the indexes jump directly to those entries. Use **Ctrl+F** (**⌘F** on macOS) to search the page.

<a id="browse-by-domain"></a>

<details>
<summary><strong>🌍 Browse by scientific domain</strong> — reporting guidance, models, vocabularies, and tools</summary>

These are disciplinary starting points. Cross-disciplinary resources also apply, and a resource may be useful in several domains.

| Domain | Starting points |
| --- | --- |
| 🌐 Across disciplines | [ISA](#resource-isa) · [Allotrope Framework](#resource-allotrope-framework) · [Core Scientific Metadata Model (CSMD)](#resource-core-scientific-metadata-model) · [SciSchema.org](#resource-scischemaorg) · [FAIRsharing](#resource-fairsharing) |
| ⚗️ Chemistry and catalysis | [CoreMeta4Cat](#resource-coremeta4cat) · [EnzymeML](#resource-enzymeml) · [Open Reaction Database](#resource-open-reaction-database) · [Chemotion](#resource-chemotion) · [NFDI4Cat](#resource-nfdi4cat) · [NFDI4Chem](#resource-nfdi4chem) |
| 🧱 Materials science and engineering | [NOMAD Metainfo](#resource-nomad-metainfo) · [NeXus](#resource-nexus) · [NanoMine](#resource-nanomine) · [Metadata4Ing](#resource-metadata4ing) · [PMD Core Ontology (PMDco)](#resource-pmd-core-ontology) · [ASTM D4065](#resource-astm-d4065) · [NFDI-MatWerk](#resource-nfdi-matwerk) · [NFDI4Ing](#resource-nfdi4ing) |
| 🧬 Biology, agriculture, and genomics | [MIAPPE](#resource-miappe) · [MIxS](#resource-mixs) · [NCBI BioSample](#resource-ncbi-biosample) · [MIQE 2.0](#resource-miqe-20) · [MINSEQE](#resource-minseqe) · [SBML](#resource-sbml) · [OBI](#resource-obi) |
| 🩺 Medicine and clinical research | [CDISC](#resource-cdisc) · [DICOM](#resource-dicom) · [openEHR](#resource-openehr) |
| 🧠 Neuroscience and bioimaging | [BIDS](#resource-bids) · [Neurodata Without Borders (NWB)](#resource-neurodata-without-borders) · [openMINDS](#resource-openminds) · [OME Data Model](#resource-ome-data-model) · [OME-Zarr](#resource-ome-zarr) · [HED](#resource-hed) · [REMBI](#resource-rembi) |
| ⚛️ Physics and astronomy | [EDM4hep](#resource-edm4hep) · [FITS](#resource-fits) · [HEPData Submission Format](#resource-hepdata-submission-format) · [IVOA Standards](#resource-ivoa-standards) · [NeXus](#resource-nexus) |
| 🌍 Earth, ecology, and biodiversity | [CF Conventions](#resource-cf-conventions) · [Darwin Core](#resource-darwin-core) · [Ecological Metadata Language (EML)](#resource-ecological-metadata-language) · [EarthChem](#resource-earthchem) |
| 👥 Social and behavioral sciences | [APA JARS](#resource-apa-jars) · [DDI](#resource-ddi) · [Psych-DS](#resource-psych-ds) · [Cognitive Atlas](#resource-cognitive-atlas) · [HED Task Models](#resource-hed-task-models) |
| 🤖 Machine learning | [Model Cards](#resource-model-cards) · [Croissant](#resource-croissant) |

</details>

<a id="a-z-index"></a>

<details>
<summary><strong>🔤 A–Z resource index</strong> — all 97 resources</summary>

Full names and common abbreviations appear together. Each link opens the resource’s entry in this README.

| Initial | Resources |
| --- | --- |
| **A** | [AiiDA](#resource-aiida) · [Allotrope Framework](#resource-allotrope-framework) · [APA JARS](#resource-apa-jars) · [ASTM D4065](#resource-astm-d4065) · [Autoprotocol](#resource-autoprotocol) |
| **B** | [BIDS](#resource-bids) · [BioCompute Objects](#resource-biocompute-objects) · [Bioschemas](#resource-bioschemas) |
| **C** | [CDISC](#resource-cdisc) · [CEDAR](#resource-cedar) · [CERN Analysis Preservation](#resource-cern-analysis-preservation) · [CF Conventions](#resource-cf-conventions) · [Chemical Methods Ontology (CHMO)](#resource-chemical-methods-ontology) · [Chemotion](#resource-chemotion) · [Cognitive Atlas](#resource-cognitive-atlas) · [COMBINE Archive](#resource-combine-archive) · [Common Workflow Language (CWL)](#resource-common-workflow-language) · [Core Scientific Metadata Model (CSMD)](#resource-core-scientific-metadata-model) · [CoreMeta4Cat](#resource-coremeta4cat) · [Croissant](#resource-croissant) · [Crystallographic Information Framework (CIF)](#resource-crystallographic-information-framework) |
| **D** | [Darwin Core](#resource-darwin-core) · [Data Tag Suite (DATS)](#resource-data-tag-suite) · [DataCite Metadata Schema](#resource-datacite-metadata-schema) · [DCAT](#resource-dcat) · [DCMI Metadata Standards Index](#resource-dcmi-metadata-standards-index) · [DDI](#resource-ddi) · [DICOM](#resource-dicom) · [Dublin Core Terms](#resource-dublin-core-terms) |
| **E** | [EarthChem](#resource-earthchem) · [Ecological Metadata Language (EML)](#resource-ecological-metadata-language) · [EDM4hep](#resource-edm4hep) · [EMMO](#resource-emmo) · [EnzymeML](#resource-enzymeml) |
| **F** | [FAIRsharing](#resource-fairsharing) · [FITS](#resource-fits) |
| **H** | [HED](#resource-hed) · [HED Task Models](#resource-hed-task-models) · [HEPData Submission Format](#resource-hepdata-submission-format) |
| **I** | [ISA](#resource-isa) · [IVOA Standards](#resource-ivoa-standards) |
| **J** | [JSON Schema](#resource-json-schema) · [JSON-LD](#resource-json-ld) |
| **L** | [LabOP](#resource-labop) · [LinkML](#resource-linkml) |
| **M** | [MatPortal](#resource-matportal) · [Metadata4Ing](#resource-metadata4ing) · [MIAPPE](#resource-miappe) · [MINSEQE](#resource-minseqe) · [MIQE 2.0](#resource-miqe-20) · [MIxS](#resource-mixs) · [Model Cards](#resource-model-cards) |
| **N** | [NanoMine](#resource-nanomine) · [Nanopublications](#resource-nanopublications) · [NCBI BioSample](#resource-ncbi-biosample) · [Neurodata Without Borders (NWB)](#resource-neurodata-without-borders) · [NeXus](#resource-nexus) · [NFDI-MatWerk](#resource-nfdi-matwerk) · [NFDI4Cat](#resource-nfdi4cat) · [NFDI4Chem](#resource-nfdi4chem) · [NFDI4Ing](#resource-nfdi4ing) · [NIST Materials Data Curation System (MDCS)](#resource-nist-materials-data-curation-system) · [NOMAD Metainfo](#resource-nomad-metainfo) |
| **O** | [OBI](#resource-obi) · [OBO Foundry](#resource-obo-foundry) · [OME Data Model](#resource-ome-data-model) · [OME-Zarr](#resource-ome-zarr) · [Ontology of Units of Measure (OM)](#resource-ontology-of-units-of-measure) · [Open Reaction Database](#resource-open-reaction-database) · [openEHR](#resource-openehr) · [openMINDS](#resource-openminds) · [OPTIMADE](#resource-optimade) · [ORKG Templates](#resource-orkg-templates) |
| **P** | [PMD Core Ontology (PMDco)](#resource-pmd-core-ontology) · [protocols.io](#resource-protocolsio) · [PROV-O](#resource-prov-o) · [Psych-DS](#resource-psych-ds) · [pySHACL](#resource-pyshacl) |
| **Q** | [QUDT](#resource-qudt) |
| **R** | [RDA Metadata Standards Catalog](#resource-rda-metadata-standards-catalog) · [REANA](#resource-reana) · [REMBI](#resource-rembi) · [RO-Crate](#resource-ro-crate) |
| **S** | [SBML](#resource-sbml) · [Schema.org](#resource-schemaorg) · [SchemaMiner](#resource-schemaminer) · [Science-on-Schema.org (SOSO)](#resource-science-on-schemaorg-soso) · [SciSchema.org](#resource-scischemaorg) · [SED-ML](#resource-sed-ml) · [SHACL](#resource-shacl) · [SiLA 2](#resource-sila-2) · [SMART Protocols](#resource-smart-protocols) · [SOSA/SSN](#resource-sosassn) |
| **T** | [The World Avatar](#resource-the-world-avatar) |
| **U** | [UCUM](#resource-ucum) |
| **W** | [Workflow Run RO-Crate](#resource-workflow-run-ro-crate) |
| **X** | [XDL](#resource-xdl) |

</details>

<a id="legend"></a>

<details>
<summary><strong>🏷️ Resource-type legend</strong> — what each symbol means</summary>

Each entry has one or two type tags. Topic icons identify themes; scientific icons identify disciplinary subsections.

| Tag | Resource type |
| --- | --- |
| 📋 `Guideline` | Reporting recommendations, checklists, or documentation templates. |
| 🧩 `Specification` | Data models, schemas, exchange formats, APIs, or protocol and workflow languages. |
| 🕸️ `Vocabulary` | Ontologies, controlled terms, or quantity and unit vocabularies. |
| 🛠️ `Tool` | Software or hosted platforms for authoring, validation, execution, or data management. |
| 🗂️ `Registry` | Catalogs and portals for finding standards or ontologies. |
| 👥 `Community` | Initiatives coordinating disciplinary research data practices and infrastructure. |

</details>

<a id="reporting-guidelines"></a>

## 📋 Reporting Guidelines

Choose what to report about a study, experiment, or model.

- <a id="resource-apa-jars"></a>[APA JARS](https://apastyle.apa.org/jars) - Reporting standards for quantitative, qualitative, and mixed methods research in psychology. 📋 `Guideline`
- <a id="resource-astm-d4065"></a>[ASTM D4065](https://doi.org/10.1520/D4065-20) - Standard practice for determining and reporting the dynamic mechanical properties of plastics. Full standard requires access beyond the public scope. 📋 `Guideline`
- <a id="resource-miappe"></a>[MIAPPE](https://www.miappe.org/) - Minimum information checklist and metadata model for describing plant phenotyping experiments. 📋 `Guideline` 🧩 `Specification`
- <a id="resource-minseqe"></a>[MINSEQE](https://doi.org/10.5281/zenodo.5706412) - Minimum information recommendations for describing high-throughput nucleotide sequencing experiments. 📋 `Guideline`
- <a id="resource-miqe-20"></a>[MIQE 2.0](https://doi.org/10.1093/clinchem/hvaf043) - Reporting guidance for quantitative real-time PCR experiments, including experimental design, controls, and analysis. 📋 `Guideline`
- <a id="resource-model-cards"></a>[Model Cards](https://doi.org/10.1145/3287560.3287596) - Structured documentation of machine learning models, intended uses, evaluation conditions, and limitations. 📋 `Guideline`
- <a id="resource-rembi"></a>[REMBI](https://doi.org/10.1038/s41592-021-01166-8) - Recommended metadata for biological images, linking image data to experimental and acquisition context. 📋 `Guideline`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="scientific-metadata-schemas"></a>
<a id="scientific-data-models-and-formats"></a>

## 🧩 Scientific Data Models and Formats

Choose the fields, relationships, and exchange formats for a scientific record. The subsections group each resource by its principal application area.

<a id="across-disciplines"></a>

### 🌐 Across Disciplines

- <a id="resource-allotrope-framework"></a>[Allotrope Framework](https://docs.allotrope.org/) - Data formats, models, and ontologies for representing laboratory analytical data and processes. 🧩 `Specification` 🕸️ `Vocabulary`
- <a id="resource-core-scientific-metadata-model"></a>[Core Scientific Metadata Model (CSMD)](https://icatproject-contrib.github.io/CSMD/) - Model for facility science metadata linking investigations, samples, instruments, datasets, and data files. 🧩 `Specification`
- <a id="resource-isa"></a>[ISA](https://isa-tools.org/format/specification) - Investigation, Study, and Assay model with ISA-Tab and ISA-JSON formats for experimental metadata. 🧩 `Specification`
- <a id="resource-scischemaorg"></a>[SciSchema.org](https://scischema.org/) - Expert-annotated schemas for scientific process descriptions, published as JSON Schema and SHACL across multiple disciplines. 🧩 `Specification`

<a id="chemistry-and-materials"></a>

### ⚗️ Chemistry and Materials

- <a id="resource-coremeta4cat"></a>[CoreMeta4Cat](https://github.com/nfdi4cat/CoreMeta4Cat) - LinkML metadata reference collection for catalysis research. 🧩 `Specification`
- <a id="resource-crystallographic-information-framework"></a>[Crystallographic Information Framework (CIF)](https://www.iucr.org/resources/cif) - Exchange format and dictionaries for crystallographic structures, experiments, and results. 🧩 `Specification`
- <a id="resource-enzymeml"></a>[EnzymeML](https://enzymeml.github.io/) - Exchange format for enzyme reaction experiments, including reaction conditions and kinetic measurements. 🧩 `Specification`
- <a id="resource-nanomine"></a>[NanoMine](https://pubs.aip.org/aip/apm/article/6/11/111108/121743/NanoMine-schema-An-extensible-data-representation) - Polymer nanocomposite data schema connecting composition, processing, characterization, and material properties. 🧩 `Specification`
- <a id="resource-nexus"></a>[NeXus](https://fairmat-nfdi.github.io/nexus_definitions/) - Definitions for organizing scientific measurements and associated metadata, including technique-specific application definitions. 🧩 `Specification`
- <a id="resource-nomad-metainfo"></a>[NOMAD Metainfo](https://docs.nomad-lab.eu/reference/metainfo.html) - Extensible metadata framework for describing materials science calculations, experiments, and their results. 🧩 `Specification`
- <a id="resource-open-reaction-database"></a>[Open Reaction Database](https://github.com/open-reaction-database/ord-schema) - Reaction data model and tools for recording chemical inputs, conditions, procedures, and outcomes. 🧩 `Specification` 🛠️ `Tool`
- <a id="resource-optimade"></a>[OPTIMADE](https://www.optimade.org/) - Common API specification and data structures for querying interoperable materials databases. 🧩 `Specification`

<a id="biology-medicine-and-neuroscience"></a>

### 🧬 Biology, Medicine, and Neuroscience

- <a id="resource-bids"></a>[BIDS](https://bids-specification.readthedocs.io/en/stable/) - Conventions for organizing neuroimaging and related data with structured metadata and directory layouts. 🧩 `Specification`
- <a id="resource-cdisc"></a>[CDISC](https://www.cdisc.org/standards) - Standards for representing and exchanging clinical research data from collection through analysis and submission. 🧩 `Specification`
- <a id="resource-dicom"></a>[DICOM](https://www.dicomstandard.org/current) - Standard for medical imaging information, including image objects, acquisition metadata, and exchange services. 🧩 `Specification`
- <a id="resource-mixs"></a>[MIxS](https://genomicsstandardsconsortium.github.io/mixs/) - Minimum information checklists and environmental extensions for describing sequence data and their sampling context. 📋 `Guideline` 🧩 `Specification`
- <a id="resource-ncbi-biosample"></a>[NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/docs/packages/) - Attribute packages for describing biological source materials used in sequencing and other experiments. 🧩 `Specification`
- <a id="resource-neurodata-without-borders"></a>[Neurodata Without Borders (NWB)](https://nwb.org/) - Data standard and software ecosystem for neurophysiology recordings and experimental metadata. 🧩 `Specification`
- <a id="resource-ome-data-model"></a>[OME Data Model](https://docs.openmicroscopy.org/ome-model/6.3.1/) - Model for microscopy images, instruments, acquisition settings, and associated metadata. 🧩 `Specification`
- <a id="resource-ome-zarr"></a>[OME-Zarr](https://ngff.openmicroscopy.org/) - Next-generation file format for multidimensional bioimaging data and metadata using Zarr storage. 🧩 `Specification`
- <a id="resource-openehr"></a>[openEHR](https://specifications.openehr.org/) - Specifications and archetype-based models for interoperable electronic health record information. 🧩 `Specification`
- <a id="resource-openminds"></a>[openMINDS](https://github.com/openMetadataInitiative/openMINDS) - Modular metadata schemas for neuroscience research products, specimens, activities, and their relationships. 🧩 `Specification`
- <a id="resource-sbml"></a>[SBML](https://sbml.org/) - Exchange format for computational models of biological processes, including reaction networks and model parameters. 🧩 `Specification`

<a id="earth-and-environmental-sciences"></a>

### 🌍 Earth and Environmental Sciences

- <a id="resource-cf-conventions"></a>[CF Conventions](https://cfconventions.org/) - Climate and Forecast metadata conventions for interpreting variables, coordinates, and units in scientific datasets. 🧩 `Specification`
- <a id="resource-darwin-core"></a>[Darwin Core](https://dwc.tdwg.org/) - Standard terms for sharing biodiversity information about organisms, occurrences, sampling events, and related entities. 🕸️ `Vocabulary`
- <a id="resource-ecological-metadata-language"></a>[Ecological Metadata Language (EML)](https://eml.ecoinformatics.org/) - Metadata standard for describing ecological datasets, methods, coverage, entities, and attributes. 🧩 `Specification`

<a id="physics-and-astronomy"></a>

### ⚛️ Physics and Astronomy

- <a id="resource-edm4hep"></a>[EDM4hep](https://github.com/key4hep/EDM4hep) - Common event data model for high-energy physics simulation, reconstruction, and analysis. 🧩 `Specification`
- <a id="resource-fits"></a>[FITS](https://fits.gsfc.nasa.gov/fits_standard.html) - Standard format for astronomical data with headers describing arrays, tables, and observations. 🧩 `Specification`
- <a id="resource-hepdata-submission-format"></a>[HEPData Submission Format](https://hepdata-submission.readthedocs.io/en/latest/) - YAML format for high-energy physics tables, variables, uncertainties, and associated submission metadata. 🧩 `Specification`
- <a id="resource-ivoa-standards"></a>[IVOA Standards](https://www.ivoa.net/documents/) - Specifications for interoperable astronomical data models, discovery, access, and exchange within the Virtual Observatory. 🧩 `Specification`

<a id="social-and-behavioral-sciences"></a>

### 🧠 Social and Behavioral Sciences

- <a id="resource-ddi"></a>[DDI](https://ddialliance.org/) - Standards for describing social science studies, instruments, variables, and research data across their lifecycle. 🧩 `Specification`
- <a id="resource-psych-ds"></a>[Psych-DS](https://psychds-docs.readthedocs.io/en/latest/) - Dataset organization and metadata specification for psychological research data. 🧩 `Specification`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="scientific-meaning-and-measurement"></a>

## 🕸️ Scientific Meaning and Measurement

Connect records to shared scientific concepts, experimental context, quantity kinds, and units.

<a id="ontologies-and-scientific-vocabularies"></a>

### 🕸️ Ontologies and Scientific Vocabularies

Reuse terms and relationships for describing scientific entities, methods, and events.

- <a id="resource-chemical-methods-ontology"></a>[Chemical Methods Ontology (CHMO)](https://obofoundry.org/ontology/chmo.html) - Vocabulary for methods used to collect, prepare, and characterize chemical and material samples. 🕸️ `Vocabulary`
- <a id="resource-cognitive-atlas"></a>[Cognitive Atlas](https://www.cognitiveatlas.org/) - Knowledge base connecting cognitive concepts to experimental tasks and their relationships. 🕸️ `Vocabulary`
- <a id="resource-emmo"></a>[EMMO](https://github.com/emmo-repo/EMMO) - Ontological framework for representing materials, physical phenomena, measurements, and modeling concepts. 🕸️ `Vocabulary`
- <a id="resource-hed"></a>[HED](https://www.hedtags.org/hed-resources/hed-specification/01_Introduction.html) - Hierarchical Event Descriptors for machine-readable annotation of events in experimental data. 🕸️ `Vocabulary`
- <a id="resource-hed-task-models"></a>[HED Task Models](https://www.hedtags.org/hed-task/) - Structured task descriptions connecting experimental designs, conditions, and cognitive processes. 🧩 `Specification`
- <a id="resource-metadata4ing"></a>[Metadata4Ing](https://w3id.org/nfdi4ing/metadata4ing/) - Ontology for describing research data generation, investigated objects, methods, tools, and participants. 🕸️ `Vocabulary`
- <a id="resource-obi"></a>[OBI](https://obi-ontology.org/) - Ontology for Biomedical Investigations covering study designs, assays, instruments, materials, and data. 🕸️ `Vocabulary`
- <a id="resource-pmd-core-ontology"></a>[PMD Core Ontology (PMDco)](https://w3id.org/pmd/co/) - Ontology for connecting materials, processes, equipment, and data in materials science and engineering. 🕸️ `Vocabulary`
- <a id="resource-smart-protocols"></a>[SMART Protocols](https://pmc.ncbi.nlm.nih.gov/articles/PMC5683383/) - Ontology for representing experimental protocols, including steps, reagents, equipment, and sample information. 🕸️ `Vocabulary`
- <a id="resource-sosassn"></a>[SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) - W3C ontologies for sensors, observations, sampling, actuators, and their scientific context. 🕸️ `Vocabulary`
- <a id="resource-the-world-avatar"></a>[The World Avatar](https://github.com/TheWorldAvatar) - Knowledge graph ecosystem with domain ontologies and agents, including chemistry and laboratory representations. 🕸️ `Vocabulary` 🛠️ `Tool`

<a id="quantities-and-measurement-units"></a>

### 📐 Quantities and Measurement Units

Identify the quantity being measured and how its value is expressed.

- <a id="resource-ontology-of-units-of-measure"></a>[Ontology of Units of Measure (OM)](https://github.com/HajoRijgersberg/OM) - Ontology of quantities, units, dimensions, and measurement scales for scientific applications. 🕸️ `Vocabulary`
- <a id="resource-qudt"></a>[QUDT](https://www.qudt.org/) - Linked vocabularies of quantity kinds, units, dimension vectors, and conversion information. 🕸️ `Vocabulary`
- <a id="resource-ucum"></a>[UCUM](https://ucum.org/ucum) - Unified Code for Units of Measure for unambiguous machine communication of measurement units. 🧩 `Specification`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="protocols-workflows-and-laboratory-tools"></a>

## 🧪 Protocols, Workflows, and Laboratory Tools

Specify procedures, execute analyses, and document laboratory work.

<a id="laboratory-protocols-and-automation"></a>

### 🧪 Laboratory Protocols and Instrument Interfaces

Represent laboratory operations and communicate with instruments.

- <a id="resource-autoprotocol"></a>[Autoprotocol](https://autoprotocol.org/) - Structured language for specifying experimental operations and their parameters for laboratory automation. 🧩 `Specification`
- <a id="resource-labop"></a>[LabOP](https://bioprotocols.github.io/labop/) - Laboratory Open Protocol language for representing protocol primitives, control flow, and protocol execution. 🧩 `Specification` 🛠️ `Tool`
- <a id="resource-sila-2"></a>[SiLA 2](https://sila-standard.com/) - Communication standard for integrating laboratory instruments, services, and automation software. 🧩 `Specification`
- <a id="resource-xdl"></a>[XDL](https://pubmed.ncbi.nlm.nih.gov/33004517/) - Chemical Description Language for representing synthesis procedures in a form that supports automated execution. 🧩 `Specification`

<a id="computational-workflows"></a>

### ⚙️ Computational Workflows

Describe and run scientific analyses and simulations.

- <a id="resource-aiida"></a>[AiiDA](https://www.aiida.net/) - Workflow infrastructure for automated computational science with persistent data provenance. 🛠️ `Tool`
- <a id="resource-common-workflow-language"></a>[Common Workflow Language (CWL)](https://www.commonwl.org/specification/) - Open specifications for describing command-line tools and portable computational workflows. 🧩 `Specification`
- <a id="resource-reana"></a>[REANA](https://www.reana.io/) - Platform for running reproducible, containerized scientific analysis workflows. 🛠️ `Tool`
- <a id="resource-sed-ml"></a>[SED-ML](https://sed-ml.org/) - Simulation Experiment Description Markup Language for specifying model simulations, analyses, and outputs. 🧩 `Specification`

<a id="laboratory-records-and-protocol-sharing"></a>

### 📝 Laboratory Records and Protocol Sharing

Record experiments and publish reusable procedural descriptions.

- <a id="resource-chemotion"></a>[Chemotion](https://chemotion.net/) - Electronic laboratory notebook and repository for recording, managing, and sharing chemical experiments and analytical data. 🛠️ `Tool`
- <a id="resource-protocolsio"></a>[protocols.io](https://www.protocols.io/) - Platform for publishing, versioning, and sharing step-by-step research protocols. 🛠️ `Tool`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="provenance-and-research-objects"></a>

## 🔗 Provenance and Research Objects

Record how results were produced and package the artifacts needed to understand or reproduce them.

- <a id="resource-biocompute-objects"></a>[BioCompute Objects](https://docs.biocomputeobject.org/) - Structured records of computational analyses, including execution, parameters, inputs, outputs, and provenance. 🧩 `Specification`
- <a id="resource-cern-analysis-preservation"></a>[CERN Analysis Preservation](https://cernanalysispreservation.readthedocs.io/en/latest/) - Platform for preserving particle physics analyses with their documentation, software, datasets, and workflows. 🛠️ `Tool`
- <a id="resource-combine-archive"></a>[COMBINE Archive](https://co.mbine.org/standards/) - Archive format for bundling computational biology models, simulation descriptions, and associated metadata. 🧩 `Specification`
- <a id="resource-nanopublications"></a>[Nanopublications](https://nanopub.net/) - Small, identifiable knowledge publications that package assertions with provenance and publication information. 🧩 `Specification`
- <a id="resource-prov-o"></a>[PROV-O](https://www.w3.org/TR/prov-o/) - W3C ontology for expressing provenance through entities, activities, agents, and their relationships. 🕸️ `Vocabulary`
- <a id="resource-ro-crate"></a>[RO-Crate](https://www.researchobject.org/ro-crate/) - Lightweight packaging of research data, software, and contextual metadata using JSON-LD. 🧩 `Specification`
- <a id="resource-workflow-run-ro-crate"></a>[Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/) - RO-Crate profiles for describing workflow execution and linking inputs, outputs, tools, and provenance. 🧩 `Specification`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="data-discovery-and-citation"></a>

## 🔎 Data Discovery and Citation

Describe research outputs so that people and services can find, interpret, and cite them.

- <a id="resource-bioschemas"></a>[Bioschemas](https://bioschemas.org/) - Schema.org profiles and types for making life science resources discoverable through structured web metadata. 🧩 `Specification` 🕸️ `Vocabulary`
- <a id="resource-croissant"></a>[Croissant](https://mlcommons.org/working-groups/data/croissant/) - Machine-readable dataset descriptions for machine learning, including data resources, structure, and semantics. 🧩 `Specification`
- <a id="resource-data-tag-suite"></a>[Data Tag Suite (DATS)](https://doi.org/10.1038/sdata.2017.59) - DATS metadata model for describing datasets to support discovery across disciplines. 🧩 `Specification`
- <a id="resource-datacite-metadata-schema"></a>[DataCite Metadata Schema](https://schema.datacite.org/) - Metadata for identifying, citing, and connecting research outputs through persistent identifiers. 🧩 `Specification`
- <a id="resource-dcat"></a>[DCAT](https://www.w3.org/TR/vocab-dcat-3/) - W3C vocabulary for describing data catalogs, datasets, distributions, and data services. 🕸️ `Vocabulary`
- <a id="resource-dublin-core-terms"></a>[Dublin Core Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) - General-purpose terms for resource description, including creators, subjects, rights, and relationships. 🕸️ `Vocabulary`
- <a id="resource-earthchem"></a>[EarthChem](https://www.earthchem.org/) - Geochemical data infrastructure with data submission templates, vocabularies, and repository services. 🛠️ `Tool`
- <a id="resource-schemaorg"></a>[Schema.org](https://schema.org/) - Shared web vocabulary with terms for datasets, research resources, actions, and measurements. 🕸️ `Vocabulary`
- <a id="resource-science-on-schemaorg-soso"></a>[Science-on-Schema.org (SOSO)](https://github.com/ESIPFed/science-on-schema.org) - Community guidelines for describing scientific datasets and repositories using Schema.org. 🧩 `Specification`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="schema-authoring-and-validation"></a>

## 🛠️ Schema Authoring and Validation

Create models and templates, extract structured descriptions, and check records against machine-enforceable constraints.

- <a id="resource-cedar"></a>[CEDAR](https://metadatacenter.org/) - Tools for building ontology-linked metadata templates and collecting structured research metadata. 🛠️ `Tool`
- <a id="resource-json-schema"></a>[JSON Schema](https://json-schema.org/) - Vocabulary for describing JSON data structures and validating types, required properties, and other constraints. 🧩 `Specification`
- <a id="resource-json-ld"></a>[JSON-LD](https://www.w3.org/TR/json-ld11/) - JSON-based format for expressing linked data and connecting data fields to shared identifiers. 🧩 `Specification`
- <a id="resource-linkml"></a>[LinkML](https://linkml.io/linkml/) - Modeling framework for defining schemas in YAML and generating validation, documentation, and exchange artifacts. 🧩 `Specification` 🛠️ `Tool`
- <a id="resource-nist-materials-data-curation-system"></a>[NIST Materials Data Curation System (MDCS)](https://www.nist.gov/programs-projects/materials-data-curation-system) - Schema-driven infrastructure for collecting and sharing structured materials data. 🛠️ `Tool`
- <a id="resource-orkg-templates"></a>[ORKG Templates](https://orkg.org/) - Templates for structuring research contributions as comparable knowledge graph descriptions. 🛠️ `Tool`
- <a id="resource-pyshacl"></a>[pySHACL](https://github.com/RDFLib/pySHACL) - Python implementation for validating RDF data graphs against SHACL shapes. 🛠️ `Tool`
- <a id="resource-schemaminer"></a>[SchemaMiner](https://github.com/sciknoworg/schema-miner) - Scientific schema mining from literature with iterative refinement and human review. 🛠️ `Tool`
- <a id="resource-shacl"></a>[SHACL](https://www.w3.org/TR/shacl/) - W3C language for defining and validating constraints over RDF graphs. 🧩 `Specification`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="registries-and-community-resources"></a>
<a id="standards-registries-and-communities"></a>

## 🗂️ Standards Registries and Communities

Find established resources and the communities developing or coordinating them.

<a id="registries-and-ontology-portals"></a>

### 🗂️ Registries and Ontology Portals

- <a id="resource-dcmi-metadata-standards-index"></a>[DCMI Metadata Standards Index](https://msi.dublincore.org/) - Index of metadata standards and related specifications for discovering reusable description approaches. 🗂️ `Registry`
- <a id="resource-fairsharing"></a>[FAIRsharing](https://fairsharing.org/) - Registry connecting data and metadata standards with databases, policies, and research communities. 🗂️ `Registry`
- <a id="resource-matportal"></a>[MatPortal](https://matportal.org/) - Portal for finding and exploring ontologies relevant to materials science. 🗂️ `Registry`
- <a id="resource-obo-foundry"></a>[OBO Foundry](https://obofoundry.org/) - Coordinated collection of interoperable ontologies for biological and biomedical research. 🗂️ `Registry`
- <a id="resource-rda-metadata-standards-catalog"></a>[RDA Metadata Standards Catalog](https://rdamsc.bath.ac.uk/) - Catalog of disciplinary metadata standards and the tools and organizations supporting them. 🗂️ `Registry`

<a id="disciplinary-communities"></a>

### 👥 Disciplinary Communities

- <a id="resource-nfdi-matwerk"></a>[NFDI-MatWerk](https://nfdi-matwerk.de/) - Research data infrastructure community for materials science and engineering. 👥 `Community`
- <a id="resource-nfdi4cat"></a>[NFDI4Cat](https://github.com/nfdi4cat) - Catalysis research data community developing infrastructure, standards, and interoperable data practices. 👥 `Community`
- <a id="resource-nfdi4chem"></a>[NFDI4Chem](https://www.nfdi4chem.de/) - Chemistry research data initiative providing standards guidance, tools, and infrastructure for FAIR data. 👥 `Community`
- <a id="resource-nfdi4ing"></a>[NFDI4Ing](https://nfdi4ing.de/) - Engineering research data community developing services, metadata approaches, and data management guidance. 👥 `Community`

[↑ Contents](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="contributing"></a>

## 🤝 Contributing

Suggest additions or corrections through an [issue](https://github.com/scischema/awesome-machine-actionable-science/issues) or [pull request](https://github.com/scischema/awesome-machine-actionable-science/pulls). Include an authoritative public link, a concise description, and one primary thematic location. Choose up to two tags from the [legend](#legend). Add the resource to the A–Z index and, where useful, the domain guide. Keep entries alphabetical within their subsection and include common abbreviations with the full name.

<a id="license"></a>

## ⚖️ License

This list is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Linked resources retain their own licenses and access conditions.

<a id="acknowledgements"></a>

## ✨ Acknowledgements

Maintained by the [SciSchema community](https://github.com/scischema). Initial organization and editing were assisted by [OpenAI Codex](https://openai.com/codex/); scientific corrections and community contributions are welcome.
