# Awesome Machine-Actionable Science [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![License](https://img.shields.io/github/license/scischema/awesome-machine-actionable-science?label=license)](LICENSE)
[![Checks](https://img.shields.io/github/actions/workflow/status/scischema/awesome-machine-actionable-science/contribution-checks.yml?branch=main&event=push&label=checks)](https://github.com/scischema/awesome-machine-actionable-science/actions/workflows/contribution-checks.yml)
[![Last update](https://img.shields.io/github/last-commit/scischema/awesome-machine-actionable-science/main?label=last%20update)](https://github.com/scischema/awesome-machine-actionable-science/commits/main)
[![Contributions welcome](https://img.shields.io/badge/contributions-welcome-brightgreen)](CONTRIBUTING.md)

![Animated overview of Awesome Machine-Actionable Science](assets/awesome-machine-actionable-science-branded.gif)

[▶ Watch the MP4 version](assets/awesome-machine-actionable-science-branded.mp4)

> Scientific knowledge, experiments, and research data represented in forms that computers can interpret, validate, exchange, and execute.

A curated reference to schemas, structured scientific knowledge, standards, protocols, and research software.

<a id="contents"></a>

**Choose your route:** [Start Here](#start-here) · [Browse by purpose](#browse-by-purpose) · [Domain matrix](#landscape-matrix) · [Find Resources](#find-resources) · [A–Z index](#a-z-index) · [Full resource list](#full-resource-list).

<a id="browse-by-task"></a>
<a id="start-here"></a>

## 🌱 Start Here

Start with the question you need to answer. Use the examples to find a starting point, then follow the section link for more resources.

| Your question | Look for | Examples |
| --- | --- | --- |
| What should I report? | A reporting checklist for the experiment or study. | [MIQE 2.0](#resource-miqe-20) for qPCR; [MINSEQE](#resource-minseqe) for sequencing.<br>→ [Reporting Guidelines](#reporting-guidelines) |
| How should I structure my records? | A data model defining scientific entities, fields, and relationships. | [ISA](#resource-isa) for experimental metadata; [SciSchema.org](#resource-scischemaorg) for scientific process descriptions; [Open Reaction Database](#resource-open-reaction-database) for reactions.<br>→ [Scientific Data Models and Formats](#scientific-data-models-and-formats) |
| How do I give fields shared meaning? | Vocabularies for scientific concepts, quantities, and units. | [OBI](#resource-obi) for investigations; [QUDT](#resource-qudt) for quantities and units.<br>→ [Scientific Meaning and Measurement](#scientific-meaning-and-measurement) |
| How do I check that records follow a schema? | A constraint language and a validator for the data format. | [JSON Schema](#resource-json-schema) for JSON; [SHACL](#resource-shacl) for RDF; [pySHACL](#resource-pyshacl) to run SHACL validation.<br>→ [Schema Authoring and Validation](#schema-authoring-and-validation) |
| How can I specify repeatable work? | A protocol or workflow language suited to the operations. | [LabOP](#resource-labop) for laboratory procedures; [CWL](#resource-common-workflow-language) for computational workflows.<br>→ [Protocols, Workflows, and Laboratory Tools](#protocols-workflows-and-laboratory-tools) |
| How do I trace and package the results? | Provenance records and research-object packaging. | [PROV-O](#resource-prov-o) for provenance; [RO-Crate](#resource-ro-crate) for packaging artifacts and metadata.<br>→ [Provenance and Research Objects](#provenance-and-research-objects) |
| How can others find and cite my data? | Metadata for publishing, indexing, and identifying research outputs. | [DataCite](#resource-datacite-metadata-schema) for citation metadata; [DCAT](#resource-dcat) for data catalogs.<br>→ [Data Discovery and Citation](#data-discovery-and-citation) |
| Where can I find standards and communities? | A registry of standards and vocabularies, or a disciplinary research data community. | [FAIRsharing](#resource-fairsharing) for standards; [NFDI4Chem](#resource-nfdi4chem) for chemistry research data.<br>→ [Standards Registries and Communities](#standards-registries-and-communities) |
| Where can I find structured scientific knowledge? | Content graphs and annotated records, with provenance and quality limitations. | [CS-KG](#resource-cs-kg) for research concepts; [ORKG](#resource-orkg) for contributions.<br>→ [Scientific Knowledge Graphs and Structured Findings](#scientific-knowledge-graphs-and-structured-findings) |
| How can I reuse findings across studies? | Coded study records and reproducible evidence synthesis. | [CoDa](#resource-cooperation-databank) for cooperation studies; [PsychOpen CAMA](#resource-psychopen-cama) for meta-analytic datasets.<br>→ [Structured Evidence Synthesis](#structured-evidence-synthesis) |
| How do I connect a claim to its evidence? | Models distinguishing assertions, evidence, and attribution. | [SEPIO](#resource-sepio) for evidence structures; [Micropublications](#resource-micropublications) for argumentation.<br>→ [Scientific Claims, Evidence, and Semantic Publishing](#claims-evidence-and-semantic-publishing) |
| How do I describe and reuse research software? | Software metadata, identity, interfaces, and reproducible environments. | [CodeMeta](#resource-codemeta) for metadata; [DataDesc](#resource-datadesc) for interfaces; [SWHID](#resource-swhid) for source identity.<br>→ [Research Software, Computational Methods, and Interfaces](#research-software-methods-and-interfaces) |
| How can I share a research plan? | Structured registration templates or interoperable data management plans. | [OSF Registrations](#resource-osf-registrations) for study intentions; [RDA DMP Common Standard](#resource-rda-dmp-common-standard) for stewardship records.<br>→ [Research Planning and Machine-Actionable Data Management](#research-planning-and-data-management) |

**How the pieces fit:** a reporting guideline identifies information to capture; a scientific data model structures it; a vocabulary supplies shared terms; a validator checks encoded constraints. Protocols, provenance, and discovery metadata support execution, traceability, and reuse.

<a id="landscape-map"></a>
<a id="browse-by-purpose"></a>

## 🎯 Browse by Purpose

Choose what you need to do. Each panel links to the relevant parts of the list.

| Describe and check records | Find, use, and share research |
| --- | --- |
| **Plan and describe research**<br>📋 [Reporting Guidelines](#reporting-guidelines)<br>🧩 [Scientific Data Models and Formats](#scientific-data-models-and-formats)<br>🗓️ [Research Planning and Machine-Actionable Data Management](#research-planning-and-data-management) | **Find structured scientific knowledge**<br>🌐 [Scientific Knowledge Graphs and Structured Findings](#scientific-knowledge-graphs-and-structured-findings)<br>💬 [Scientific Claims, Evidence, and Semantic Publishing](#claims-evidence-and-semantic-publishing) |
| **Define terms and units**<br>🕸️ [Scientific Meaning and Measurement](#scientific-meaning-and-measurement) | **Run and document research**<br>🧪 [Protocols, Workflows, and Laboratory Tools](#protocols-workflows-and-laboratory-tools)<br>💻 [Research Software, Computational Methods, and Interfaces](#research-software-methods-and-interfaces)<br>🔗 [Provenance and Research Objects](#provenance-and-research-objects) |
| **Check a record**<br>🛠️ [Schema Authoring and Validation](#schema-authoring-and-validation) | **Find and share research outputs**<br>🔎 [Data Discovery and Citation](#data-discovery-and-citation)<br>🗂️ [Standards Registries and Communities](#standards-registries-and-communities) |

<a id="landscape-matrix"></a>

## 📊 Domain × Function

<!-- domain-function-index:start -->
All **270 resources** are indexed below by their primary function. Resources with several documented domains can appear in more than one row; **Across disciplines** applies throughout. **—** marks an empty cell in this index.

**Jump to:** [Models, meaning, content, and methods](#matrix-research) · [Reporting, validation, provenance, and discovery](#matrix-support)

<a id="matrix-research"></a>

### Models, meaning, content, and methods

| Domain | [Models & formats](#scientific-data-models-and-formats) | [Meaning & units](#scientific-meaning-and-measurement) | [Structured content](#scientific-knowledge-graphs-and-structured-findings) | [Methods & software](#research-software-methods-and-interfaces) |
| --- | --- | --- | --- | --- |
| Across disciplines | [Allotrope Framework](#resource-allotrope-framework)<br>[CFF](#resource-citation-file-format)<br>[CodeMeta](#resource-codemeta)<br>[CSMD](#resource-core-scientific-metadata-model)<br>[DATS](#resource-data-tag-suite)<br>[DataCite Metadata Schema](#resource-datacite-metadata-schema)<br>[DCAT](#resource-dcat)<br>[Dublin Core Terms](#resource-dublin-core-terms)<br>[ISA](#resource-isa)<br>[JATS](#resource-jats)<br>[JSON-LD](#resource-json-ld)<br>[RASH](#resource-rash)<br>[Research Graph metamodel](#resource-research-graph-metamodel)<br>[Schema.org](#resource-schemaorg)<br>[SOSO](#resource-science-on-schemaorg-soso)<br>[SKG-IF](#resource-skg-if)<br>[SciSchema.org](#resource-scischemaorg)<br>[Web Annotation Data Model](#resource-web-annotation-data-model) | [CRediT](#resource-credit)<br>[CRMinf](#resource-crminf)<br>[IAO](#resource-iao)<br>[Micropublications](#resource-micropublications)<br>[OM](#resource-ontology-of-units-of-measure)<br>[QUDT](#resource-qudt)<br>[SEPIO](#resource-sepio)<br>[SIO](#resource-sio)<br>[SOSA/SSN](#resource-sosassn)<br>[SPAR Ontologies](#resource-spar-ontologies)<br>[The World Avatar](#resource-the-world-avatar)<br>[UCUM](#resource-ucum) | [ORKG](#resource-orkg)<br>[SciAtlas](#resource-sciatlas)<br>[SoMeSci](#resource-somesci) | [AiiDA](#resource-aiida)<br>[Autoprotocol](#resource-autoprotocol)<br>[Binder](#resource-binder)<br>[CWL](#resource-common-workflow-language)<br>[LabOP](#resource-labop)<br>[protocols.io](#resource-protocolsio)<br>[ReproZip](#resource-reprozip)<br>[SiLA 2](#resource-sila-2) |
| ⚗️ Chemistry & materials | [CoreMeta4Cat](#resource-coremeta4cat)<br>[CIF](#resource-crystallographic-information-framework)<br>[EnzymeML](#resource-enzymeml)<br>[NanoMine](#resource-nanomine)<br>[NeXus](#resource-nexus)<br>[Kinzoku data model](#resource-kinzoku-data-model)<br>[NOMAD Metainfo](#resource-nomad-metainfo)<br>[Open Reaction Database](#resource-open-reaction-database)<br>[OPTIMADE](#resource-optimade) | [BattINFO](#resource-battinfo)<br>[CHMO](#resource-chemical-methods-ontology)<br>[EMMO](#resource-emmo)<br>[PMDco](#resource-pmd-core-ontology)<br>[Reac4Cat](#resource-reac4cat) | [MekG](#resource-mekg)<br>[MatLitRecon](#resource-matlitrecon)<br>[MatKG](#resource-matkg)<br>[MGED-KG](#resource-mged-kg)<br>[MolKG](#resource-molkg)<br>[MultiCat-KG](#resource-multicat-kg)<br>[PubChemRDF](#resource-pubchemrdf)<br>[Solid-state synthesis dataset](#resource-solid-state-synthesis-dataset)<br>[Solution-synthesis dataset](#resource-solution-synthesis-dataset) | [Chemotion](#resource-chemotion)<br>[XDL](#resource-xdl) |
| ⚙️ Engineering & energy | [DataDesc](#resource-datadesc)<br>[FMI](#resource-functional-mock-up-interface)<br>[Modelica](#resource-modelica)<br>[Kinzoku data model](#resource-kinzoku-data-model) | [BattINFO](#resource-battinfo)<br>[EMMO](#resource-emmo)<br>[Metadata4Ing](#resource-metadata4ing)<br>[OEO](#resource-open-energy-ontology)<br>[PMDco](#resource-pmd-core-ontology)<br>[Reac4Cat](#resource-reac4cat) | [OEKG](#resource-open-energy-knowledge-graph) | — |
| 🧬 Life & health sciences | [BEL](#resource-bel)<br>[Bioschemas](#resource-bioschemas)<br>[biotoolsSchema](#resource-biotoolsschema)<br>[CDISC](#resource-cdisc)<br>[Darwin Core](#resource-darwin-core)<br>[DICOM](#resource-dicom)<br>[MIxS](#resource-mixs)<br>[NCBI BioSample](#resource-ncbi-biosample)<br>[NFDI4Health schema](#resource-nfdi4health-metadata-schema)<br>[OME Data Model](#resource-ome-data-model)<br>[OME-Zarr](#resource-ome-zarr)<br>[OMOP Common Data Model](#resource-omop-common-data-model)<br>[openEHR](#resource-openehr)<br>[SBML](#resource-sbml)<br>[USDM](#resource-usdm) | [AGROVOC](#resource-agrovoc)<br>[EDAM](#resource-edam)<br>[ENVO](#resource-envo)<br>[ECO](#resource-evidence-and-conclusion-ontology)<br>[OBI](#resource-obi)<br>[SMART Protocols](#resource-smart-protocols)<br>[SWO](#resource-software-ontology)<br>[SWAN](#resource-swan) | [Gene Ontology and annotations](#resource-gene-ontology-and-annotations)<br>[GNBR](#resource-gnbr)<br>[Hetionet](#resource-hetionet)<br>[INDRA CoGEx](#resource-indra-cogex)<br>[Monarch Initiative](#resource-monarch-initiative)<br>[OpenBiodiv](#resource-openbiodiv)<br>[PrimeKG](#resource-primekg)<br>[PubChemRDF](#resource-pubchemrdf)<br>[Reactome](#resource-reactome)<br>[SciFact](#resource-scifact)<br>[SemMedDB](#resource-semmeddb)<br>[SoftwareKG](#resource-softwarekg)<br>[SPOKE](#resource-spoke)<br>[TreatmentBank](#resource-treatmentbank)<br>[UniProt RDF](#resource-uniprot-rdf) | [Dockstore](#resource-dockstore)<br>[GA4GH execution and registry APIs](#resource-ga4gh-apis)<br>[SED-ML](#resource-sed-ml) |
| 🧠 Psychology & neuroscience | [BIDS](#resource-bids)<br>[DDI](#resource-ddi)<br>[NWB](#resource-neurodata-without-borders)<br>[NIMADS](#resource-nimads)<br>[openMINDS](#resource-openminds)<br>[Psych-DS](#resource-psych-ds)<br>[QTI](#resource-question-and-test-interoperability) | [Cognitive Atlas](#resource-cognitive-atlas)<br>[CogPO](#resource-cognitive-paradigm-ontology)<br>[HED](#resource-hed)<br>[HED Task Models](#resource-hed-task-models)<br>[metaBUS taxonomy](#resource-metabus-taxonomy) | [BrainMap](#resource-brainmap)<br>[CoDa](#resource-cooperation-databank)<br>[NeuroQuery](#resource-neuroquery)<br>[Neurosynth](#resource-neurosynth)<br>[NeuroVault](#resource-neurovault)<br>[PsychOpen CAMA](#resource-psychopen-cama)<br>[ZIS](#resource-zis) | [Experiment Factory Library](#resource-experiment-factory-library)<br>[Neurostore / Compose](#resource-neurostore)<br>[NiMARE](#resource-nimare) |
| ⚛️ Physics & astronomy | [EDM4hep](#resource-edm4hep)<br>[FITS](#resource-fits)<br>[HEPData Submission Format](#resource-hepdata-submission-format)<br>[IceCube Open Data Format](#resource-icecube-open-data-format)<br>[IVOA Standards](#resource-ivoa-standards)<br>[NeXus](#resource-nexus)<br>[SPASE](#resource-spase) | [PhySci](#resource-physci)<br>[UAT](#resource-unified-astronomy-thesaurus) | — | [REANA](#resource-reana) |
| 🌍 Earth, ecology & biodiversity | [CF Conventions](#resource-cf-conventions)<br>[Darwin Core](#resource-darwin-core)<br>[EML](#resource-ecological-metadata-language)<br>[EFI Forecast Standards](#resource-efi-forecast-standards)<br>[MIxS](#resource-mixs)<br>[SPASE](#resource-spase) | [AGROVOC](#resource-agrovoc)<br>[CRMsci](#resource-crmsci)<br>[ETS](#resource-ecological-traitdata-standard)<br>[ENVO](#resource-envo) | [OpenBiodiv](#resource-openbiodiv)<br>[TreatmentBank](#resource-treatmentbank) | — |
| 👥 Social & statistical sciences | [CMM](#resource-cessda-metadata-model)<br>[DDI](#resource-ddi)<br>[GSIM](#resource-gsim)<br>[SDMX](#resource-sdmx) | [CRMsoc](#resource-crmsoc)<br>[ELSST](#resource-elsst)<br>[Variables Relations vocabulary](#resource-gesis-variables-relations) | [CoDa](#resource-cooperation-databank)<br>[EQB](#resource-european-question-bank)<br>[ESS](#resource-european-social-survey)<br>[GESIS KG](#resource-gesis-kg)<br>[IPUMS International](#resource-ipums-international)<br>[MISSY](#resource-missy)<br>[QuestionLink](#resource-questionlink)<br>[SoftwareKG](#resource-softwarekg)<br>[ZIS](#resource-zis) | — |
| 🎓 Education & measurement | [DDI](#resource-ddi)<br>[QTI](#resource-question-and-test-interoperability) | [ELSST](#resource-elsst) | [GESIS KG](#resource-gesis-kg)<br>[ZIS](#resource-zis) | — |
| ∑ Mathematics | [MathML](#resource-mathml)<br>[OMDoc](#resource-omdoc)<br>[OpenMath](#resource-openmath) | — | [MaRDI Knowledge Graph](#resource-mardi-knowledge-graph)<br>[MathHub](#resource-mathhub)<br>[Mathlib](#resource-mathlib)<br>[MML](#resource-mizar-mathematical-library)<br>[MMLKG](#resource-mmlkg) | — |
| 🏛️ Humanities & linguistics | [CLARIN CMDI](#resource-clarin-cmdi)<br>[IIIF Presentation API](#resource-iiif-presentation-api)<br>[Linked Art](#resource-linked-art)<br>[TEI](#resource-tei) | [AO-Cat](#resource-ao-cat)<br>[CIDOC CRM](#resource-cidoc-crm)<br>[CRMsci](#resource-crmsci)<br>[CRMsoc](#resource-crmsoc) | [LiLa: Linking Latin](#resource-lila) | — |
| 💻 Computing & machine learning | [biotoolsSchema](#resource-biotoolsschema)<br>[Croissant](#resource-croissant)<br>[DataDesc](#resource-datadesc) | [EDAM](#resource-edam)<br>[MLSO](#resource-machine-learning-sailor-ontology)<br>[MEX](#resource-mex)<br>[ML-Schema](#resource-ml-schema)<br>[OntoDM-core](#resource-ontodm-core)<br>[SWO](#resource-software-ontology) | [CS-KG](#resource-cs-kg)<br>[ITO](#resource-intelligence-task-ontology-and-knowledge-graph)<br>[MaRDI Knowledge Graph](#resource-mardi-knowledge-graph)<br>[Mathlib](#resource-mathlib)<br>[MolKG](#resource-molkg)<br>[SciER](#resource-scier)<br>[SciERC](#resource-scierc)<br>[SciFact](#resource-scifact)<br>[SoftwareKG](#resource-softwarekg) | [Dockstore](#resource-dockstore)<br>[GA4GH execution and registry APIs](#resource-ga4gh-apis)<br>[Guix-HPC](#resource-guix-hpc)<br>[MLflow Tracking](#resource-mlflow-tracking) |

<a id="matrix-support"></a>

### Reporting, validation, provenance, and discovery

| Domain | [Reporting](#reporting-guidelines) & [planning](#research-planning-and-data-management) | [Authoring & validation](#schema-authoring-and-validation) | [Provenance & packaging](#provenance-and-research-objects) | [Discovery](#data-discovery-and-citation) & [communities](#standards-registries-and-communities) |
| --- | --- | --- | --- | --- |
| Across disciplines | [Common maDMP API](#resource-common-madmp-api)<br>[Data Stewardship Wizard](#resource-data-stewardship-wizard)<br>[DMPonline](#resource-dmponline)<br>[DMPTool](#resource-dmptool)<br>[FAIR4RS Principles](#resource-fair4rs-principles)<br>[OSF Registrations](#resource-osf-registrations)<br>[RDA DMP Common Standard](#resource-rda-dmp-common-standard) | [CEDAR](#resource-cedar)<br>[F-UJI](#resource-fuji)<br>[FAIR Evaluator](#resource-fair-evaluator)<br>[JSON Schema](#resource-json-schema)<br>[LinkML](#resource-linkml)<br>[OntoGen](#resource-ontogen)<br>[ORKG Templates](#resource-orkg-templates)<br>[pySHACL](#resource-pyshacl)<br>[SchemaMiner](#resource-schemaminer)<br>[SHACL](#resource-shacl) | [Nanopublications](#resource-nanopublications)<br>[OPMW](#resource-opmw)<br>[P-Plan](#resource-p-plan)<br>[PROV-O](#resource-prov-o)<br>[RO-Crate](#resource-ro-crate)<br>[Workflow Run RO-Crate](#resource-workflow-run-ro-crate) | [DataCite PID Graph](#resource-datacite-pid-graph)<br>[DCMI Metadata Standards Index](#resource-dcmi-metadata-standards-index)<br>[FAIRsharing](#resource-fairsharing)<br>[KG-Registry](#resource-kg-registry)<br>[OpenAIRE Graph](#resource-openaire-graph)<br>[OpenAlex](#resource-openalex)<br>[OpenCitations](#resource-opencitations)<br>[ORCID](#resource-orcid)<br>[RDA Metadata Standards Catalog](#resource-rda-metadata-standards-catalog)<br>[ROR](#resource-research-organization-registry)<br>[RRID](#resource-rrid)<br>[Research Software Directory](#resource-research-software-directory)<br>[Scholia](#resource-scholia)<br>[Scholix / ScholeXplorer](#resource-scholix-scholexplorer)<br>[Semantic Scholar Academic Graph](#resource-semantic-scholar-academic-graph)<br>[SemOpenAlex](#resource-semopenalex)<br>[Software Heritage](#resource-software-heritage)<br>[SWHID](#resource-swhid)<br>[WorkflowHub](#resource-workflowhub) |
| ⚗️ Chemistry & materials | [ASTM D4065](#resource-astm-d4065) | [MDCS](#resource-nist-materials-data-curation-system) | — | [MatPortal](#resource-matportal)<br>[NFDI-MatWerk](#resource-nfdi-matwerk)<br>[NFDI4Cat](#resource-nfdi4cat)<br>[NFDI4Chem](#resource-nfdi4chem) |
| ⚙️ Engineering & energy | [ASTM D4065](#resource-astm-d4065)<br>[Electrical cell stimulation guidance](#resource-electrical-cell-stimulation-documentation-requirements) | — | — | [NFDI-MatWerk](#resource-nfdi-matwerk)<br>[NFDI4Ing](#resource-nfdi4ing) |
| 🧬 Life & health sciences | [dMIQE 2020](#resource-dmiqe-2020)<br>[Electrical cell stimulation guidance](#resource-electrical-cell-stimulation-documentation-requirements)<br>[ENCODE bulk RNA-seq](#resource-encode-bulk-rna-seq-data-standards)<br>[Genome-editing reporting (BREW)](#resource-genome-editing-reporting-recommendations)<br>[MIAPPE](#resource-miappe)<br>[MICEE](#resource-micee)<br>[MINSEQE](#resource-minseqe)<br>[MIQE 2.0](#resource-miqe-20)<br>[REMBI](#resource-rembi) | — | [BioCompute Objects](#resource-biocompute-objects)<br>[COMBINE Archive](#resource-combine-archive) | [AgroPortal](#resource-agroportal)<br>[bio.tools](#resource-bio-tools)<br>[OBO Foundry](#resource-obo-foundry)<br>[PubMed Knowledge Graph 2.0](#resource-pubmed-knowledge-graph-2-0) |
| 🧠 Psychology & neuroscience | [APA JARS](#resource-apa-jars)<br>[PRP-QUANT](#resource-prp-quant) | — | — | [PsychArchives](#resource-psycharchives)<br>[PsychPorta](#resource-psychporta)<br>[ZPID Vocabularies](#resource-zpid-vocabularies) |
| ⚛️ Physics & astronomy | — | — | [CERN Analysis Preservation](#resource-cern-analysis-preservation) | [INSPIRE-HEP API](#resource-inspire-hep-api)<br>[SciX/ADS](#resource-scix-ads) |
| 🌍 Earth, ecology & biodiversity | — | — | — | [AgroPortal](#resource-agroportal)<br>[EarthChem](#resource-earthchem)<br>[NFDI4Earth Knowledge Hub](#resource-nfdi4earth-knowledge-hub)<br>[SciX/ADS](#resource-scix-ads) |
| 👥 Social & statistical sciences | [GSBPM](#resource-gsbpm) | — | — | [CESSDA Data Catalogue](#resource-cessda-data-catalogue)<br>[CESSDA Vocabulary Service](#resource-cessda-vocabulary-service)<br>[GESIS Methods Hub](#resource-gesis-methods-hub)<br>[ICPSR Metadata Exports](#resource-icpsr-metadata-exports)<br>[PsychArchives](#resource-psycharchives) |
| 🎓 Education & measurement | — | — | — | [CESSDA Vocabulary Service](#resource-cessda-vocabulary-service) |
| ∑ Mathematics | — | — | — | — |
| 🏛️ Humanities & linguistics | — | — | — | — |
| 💻 Computing & machine learning | [Model Cards](#resource-model-cards) | — | — | [AMiner Citation Networks](#resource-aminer-citation-networks)<br>[bio.tools](#resource-bio-tools)<br>[GESIS Methods Hub](#resource-gesis-methods-hub)<br>[OpenML](#resource-openml)<br>[ScholarlyData](#resource-scholarlydata)<br>[SOMEF](#resource-somef) |

Full entries describe additional roles; names link to the resource descriptions below.
<!-- domain-function-index:end -->

<a id="find-resources"></a>

## 🧭 Find Resources

Open one of the three dropdown indexes below, or [browse by purpose](#browse-by-purpose). Resource descriptions appear once; the indexes jump directly to those entries. Use **Ctrl+F** (**⌘F** on macOS) to search the page.

<a id="browse-by-domain"></a>

<details>
<summary><strong>Browse by scientific domain</strong> — reporting guidance, models, vocabularies, and tools</summary>

These are disciplinary starting points. Cross-disciplinary resources also apply, and a resource may be useful in several domains.

| Domain | Starting points |
| --- | --- |
| Across disciplines | [ISA](#resource-isa) · [SciSchema.org](#resource-scischemaorg) · [ORKG](#resource-orkg) · [OpenAlex](#resource-openalex) · [RO-Crate](#resource-ro-crate) · [RDA DMP Common Standard](#resource-rda-dmp-common-standard) · [FAIRsharing](#resource-fairsharing) |
| ⚗️ Chemistry and catalysis | [CoreMeta4Cat](#resource-coremeta4cat) · [Open Reaction Database](#resource-open-reaction-database) · [PubChemRDF](#resource-pubchemrdf) · [Reac4Cat](#resource-reac4cat) · [Chemotion](#resource-chemotion) · [NFDI4Chem](#resource-nfdi4chem) · [MultiCat-KG](#resource-multicat-kg) |
| 🧱 Materials science | [NOMAD Metainfo](#resource-nomad-metainfo) · [NeXus](#resource-nexus) · [MatKG](#resource-matkg) · [MGED-KG](#resource-mged-kg) · [BattINFO](#resource-battinfo) · [PMD Core Ontology (PMDco)](#resource-pmd-core-ontology) · [MekG](#resource-mekg) · [Synthesis datasets](#resource-solid-state-synthesis-dataset) · [Kinzoku model](#resource-kinzoku-data-model) |
| ⚙️ Engineering and energy | [Functional Mock-up Interface (FMI)](#resource-functional-mock-up-interface) · [Modelica](#resource-modelica) · [Open Energy Ontology (OEO)](#resource-open-energy-ontology) · [Open Energy Knowledge Graph (OEKG)](#resource-open-energy-knowledge-graph) · [DataDesc](#resource-datadesc) · [Metadata4Ing](#resource-metadata4ing) · [NFDI4Ing](#resource-nfdi4ing) · [Kinzoku model](#resource-kinzoku-data-model) |
| 🧬 Biology, agriculture, and genomics | [MIAPPE](#resource-miappe) · [MIxS](#resource-mixs) · [Gene Ontology and annotations](#resource-gene-ontology-and-annotations) · [UniProt RDF](#resource-uniprot-rdf) · [Reactome](#resource-reactome) · [AGROVOC](#resource-agrovoc) · [AgroPortal](#resource-agroportal) · [dMIQE 2020](#resource-dmiqe-2020) · [ENCODE RNA-seq standards](#resource-encode-bulk-rna-seq-data-standards) · [Genome-editing reporting](#resource-genome-editing-reporting-recommendations) |
| 🩺 Medicine and clinical research | [CDISC](#resource-cdisc) · [OMOP Common Data Model](#resource-omop-common-data-model) · [DICOM](#resource-dicom) · [INDRA CoGEx](#resource-indra-cogex) · [PrimeKG](#resource-primekg) · [Monarch Initiative](#resource-monarch-initiative) · [USDM](#resource-usdm) · [MICEE](#resource-micee) · [Electrical stimulation guidance](#resource-electrical-cell-stimulation-documentation-requirements) |
| 🧠 Neuroscience and bioimaging | [BIDS](#resource-bids) · [Neurodata Without Borders (NWB)](#resource-neurodata-without-borders) · [openMINDS](#resource-openminds) · [OME-Zarr](#resource-ome-zarr) · [Neurosynth](#resource-neurosynth) · [NeuroQuery](#resource-neuroquery) · [NiMARE](#resource-nimare) · [Neurostore / Compose](#resource-neurostore) |
| ⚛️ Physics and astronomy | [EDM4hep](#resource-edm4hep) · [FITS](#resource-fits) · [HEPData Submission Format](#resource-hepdata-submission-format) · [IVOA Standards](#resource-ivoa-standards) · [SPASE](#resource-spase) · [PhySci](#resource-physci) · [Unified Astronomy Thesaurus (UAT)](#resource-unified-astronomy-thesaurus) · [INSPIRE-HEP](#resource-inspire-hep-api) · [SciX/ADS](#resource-scix-ads) · [IceCube format](#resource-icecube-open-data-format) · [NeXus tomography](#resource-nexus) |
| 🌍 Earth, ecology, and biodiversity | [CF Conventions](#resource-cf-conventions) · [Darwin Core](#resource-darwin-core) · [Ecological Metadata Language (EML)](#resource-ecological-metadata-language) · [ENVO](#resource-envo) · [OpenBiodiv](#resource-openbiodiv) · [TreatmentBank](#resource-treatmentbank) · [CRMsci](#resource-crmsci) · [ETS](#resource-ecological-traitdata-standard) · [EFI Forecast Standards](#resource-efi-forecast-standards) |
| 👥 Social science and political science | [DDI](#resource-ddi) · [GESIS KG](#resource-gesis-kg) · [ELSST](#resource-elsst) · [QuestionLink](#resource-questionlink) · [MISSY](#resource-missy) · [SoftwareKG](#resource-softwarekg) · [CESSDA Data Catalogue](#resource-cessda-data-catalogue) · [EQB](#resource-european-question-bank) |
| 🧠 Psychology and behavioral science | [APA JARS](#resource-apa-jars) · [Psych-DS](#resource-psych-ds) · [Cognitive Atlas](#resource-cognitive-atlas) · [Cognitive Paradigm Ontology (CogPO)](#resource-cognitive-paradigm-ontology) · [HED Task Models](#resource-hed-task-models) · [Cooperation Databank (CoDa)](#resource-cooperation-databank) · [PsychOpen CAMA](#resource-psychopen-cama) · [ZPID Vocabularies](#resource-zpid-vocabularies) · [PsychPorta](#resource-psychporta) · [Experiment Factory](#resource-experiment-factory-library) |
| 📈 Economics and statistics | [SDMX](#resource-sdmx) · [IPUMS International](#resource-ipums-international) · [DDI](#resource-ddi) · [ELSST](#resource-elsst) · [Cooperation Databank (CoDa)](#resource-cooperation-databank) · [GSIM](#resource-gsim) · [GSBPM](#resource-gsbpm) |
| 🎓 Education and measurement | [Question and Test Interoperability (QTI)](#resource-question-and-test-interoperability) · [ZIS](#resource-zis) · [ELSST](#resource-elsst) · [DDI](#resource-ddi) |
| ∑ Mathematics | [Mathlib](#resource-mathlib) · [MMLKG](#resource-mmlkg) · [MathML](#resource-mathml) · [OpenMath](#resource-openmath) · [MaRDI](#resource-mardi-knowledge-graph) · [Mizar MML](#resource-mizar-mathematical-library) |
| 🏛️ Humanities, archaeology, and linguistics | [CIDOC CRM](#resource-cidoc-crm) · [CRMsci](#resource-crmsci) · [CRMinf](#resource-crminf) · [TEI](#resource-tei) · [CLARIN CMDI](#resource-clarin-cmdi) · [Linked Art](#resource-linked-art) · [IIIF Presentation API](#resource-iiif-presentation-api) · [LiLa](#resource-lila) · [AO-Cat](#resource-ao-cat) |
| 💻 Computer science and research software | [CS-KG](#resource-cs-kg) · [SciERC](#resource-scierc) · [SciER](#resource-scier) · [SoMeSci](#resource-somesci) · [CodeMeta](#resource-codemeta) · [Citation File Format (CFF)](#resource-citation-file-format) · [DataDesc](#resource-datadesc) · [Software Heritage](#resource-software-heritage) |
| 🤖 Machine learning | [Model Cards](#resource-model-cards) · [Croissant](#resource-croissant) · [Intelligence Task Ontology and Knowledge Graph (ITO)](#resource-intelligence-task-ontology-and-knowledge-graph) · [Machine Learning Sailor Ontology (MLSO)](#resource-machine-learning-sailor-ontology) · [OpenML](#resource-openml) · [MLflow Tracking](#resource-mlflow-tracking) · [MEX](#resource-mex) |

</details>

<a id="a-z-index"></a>

<details>
<summary><strong>🔤 A–Z resource index</strong> — all 270 resources</summary>

Full names and common abbreviations appear together. Each link opens the resource’s entry in this README. Historical names and grouped components appear in the aliases row.

**Jump to:** [A](#index-a) · [B](#index-b) · [C](#index-c) · [D](#index-d) · [E](#index-e) · [F](#index-f) · [G](#index-g) · [H](#index-h) · [I](#index-i) · [J](#index-j) · [K](#index-k) · [L](#index-l) · [M](#index-m) · [N](#index-n) · [O](#index-o) · [P](#index-p) · [Q](#index-q) · [R](#index-r) · [S](#index-s) · [T](#index-t) · [U](#index-u) · [W](#index-w) · [X](#index-x) · [Z](#index-z)

| Initial | Resources |
| --- | --- |
| <a id="index-a"></a>**A** | [AgroPortal](#resource-agroportal) · [AGROVOC](#resource-agrovoc) · [AiiDA](#resource-aiida) · [Allotrope Framework](#resource-allotrope-framework) · [AMiner Citation Networks](#resource-aminer-citation-networks) · [APA JARS](#resource-apa-jars) · [ARIADNE Ontology (AO-Cat)](#resource-ao-cat) · [ASTM D4065](#resource-astm-d4065) · [Autoprotocol](#resource-autoprotocol) |
| <a id="index-b"></a>**B** | [BattINFO](#resource-battinfo) · [BIDS](#resource-bids) · [Binder](#resource-binder) · [bio.tools](#resource-bio-tools) · [BioCompute Objects](#resource-biocompute-objects) · [Biological Expression Language (BEL)](#resource-bel) · [Bioschemas](#resource-bioschemas) · [biotoolsSchema](#resource-biotoolsschema) · [BrainMap](#resource-brainmap) |
| <a id="index-c"></a>**C** | [CDISC](#resource-cdisc) · [CEDAR](#resource-cedar) · [CERN Analysis Preservation](#resource-cern-analysis-preservation) · [CESSDA Data Catalogue](#resource-cessda-data-catalogue) · [CESSDA Metadata Model (CMM)](#resource-cessda-metadata-model) · [CESSDA Vocabulary Service](#resource-cessda-vocabulary-service) · [CF Conventions](#resource-cf-conventions) · [Chemical Methods Ontology (CHMO)](#resource-chemical-methods-ontology) · [Chemotion](#resource-chemotion) · [CIDOC CRM](#resource-cidoc-crm) · [Citation File Format (CFF)](#resource-citation-file-format) · [CLARIN CMDI](#resource-clarin-cmdi) · [CodeMeta](#resource-codemeta) · [Cognitive Atlas](#resource-cognitive-atlas) · [Cognitive Paradigm Ontology (CogPO)](#resource-cognitive-paradigm-ontology) · [COMBINE Archive](#resource-combine-archive) · [Common API for machine-actionable DMPs](#resource-common-madmp-api) · [Common Workflow Language (CWL)](#resource-common-workflow-language) · [Contributor Roles Taxonomy (CRediT)](#resource-credit) · [Cooperation Databank (CoDa)](#resource-cooperation-databank) · [Core Scientific Metadata Model (CSMD)](#resource-core-scientific-metadata-model) · [CoreMeta4Cat](#resource-coremeta4cat) · [CRMinf](#resource-crminf) · [CRMsci](#resource-crmsci) · [CRMsoc](#resource-crmsoc) · [Croissant](#resource-croissant) · [Crystallographic Information Framework (CIF)](#resource-crystallographic-information-framework) · [CS-KG](#resource-cs-kg) |
| <a id="index-d"></a>**D** | [Darwin Core](#resource-darwin-core) · [Data Stewardship Wizard](#resource-data-stewardship-wizard) · [Data Tag Suite (DATS)](#resource-data-tag-suite) · [DataCite Metadata Schema](#resource-datacite-metadata-schema) · [DataCite PID Graph](#resource-datacite-pid-graph) · [DataDesc](#resource-datadesc) · [DCAT](#resource-dcat) · [DCMI Metadata Standards Index](#resource-dcmi-metadata-standards-index) · [DDI](#resource-ddi) · [DICOM](#resource-dicom) · [dMIQE 2020](#resource-dmiqe-2020) · [DMPonline](#resource-dmponline) · [DMPTool](#resource-dmptool) · [Dockstore](#resource-dockstore) · [Dublin Core Terms](#resource-dublin-core-terms) |
| <a id="index-e"></a>**E** | [EarthChem](#resource-earthchem) · [Ecological Metadata Language (EML)](#resource-ecological-metadata-language) · [Ecological Traitdata Standard (ETS)](#resource-ecological-traitdata-standard) · [EDAM](#resource-edam) · [EDM4hep](#resource-edm4hep) · [EFI Forecast Standards](#resource-efi-forecast-standards) · [Electrical Cell Stimulation Documentation Requirements](#resource-electrical-cell-stimulation-documentation-requirements) · [ELSST](#resource-elsst) · [EMMO](#resource-emmo) · [ENCODE Bulk RNA-seq Data Standards](#resource-encode-bulk-rna-seq-data-standards) · [ENVO](#resource-envo) · [EnzymeML](#resource-enzymeml) · [European Question Bank (EQB)](#resource-european-question-bank) · [European Social Survey (ESS)](#resource-european-social-survey) · [Evidence and Conclusion Ontology (ECO)](#resource-evidence-and-conclusion-ontology) · [Experiment Factory Library](#resource-experiment-factory-library) |
| <a id="index-f"></a>**F** | [F-UJI](#resource-fuji) · [FAIR Evaluator](#resource-fair-evaluator) · [FAIR4RS Principles](#resource-fair4rs-principles) · [FAIRsharing](#resource-fairsharing) · [FITS](#resource-fits) · [Functional Mock-up Interface (FMI)](#resource-functional-mock-up-interface) |
| <a id="index-g"></a>**G** | [GA4GH execution and registry APIs](#resource-ga4gh-apis) · [Gene Ontology and annotations](#resource-gene-ontology-and-annotations) · [Generic Statistical Business Process Model (GSBPM)](#resource-gsbpm) · [Generic Statistical Information Model (GSIM)](#resource-gsim) · [Genome Editing Reporting Recommendations (BREW)](#resource-genome-editing-reporting-recommendations) · [GESIS KG](#resource-gesis-kg) · [GESIS Methods Hub](#resource-gesis-methods-hub) · [GESIS Variables Relations vocabulary](#resource-gesis-variables-relations) · [Global Network of Biomedical Relationships (GNBR)](#resource-gnbr) · [Guix-HPC](#resource-guix-hpc) |
| <a id="index-h"></a>**H** | [HED](#resource-hed) · [HED Task Models](#resource-hed-task-models) · [HEPData Submission Format](#resource-hepdata-submission-format) · [Hetionet](#resource-hetionet) |
| <a id="index-i"></a>**I** | [IceCube Open Data Format](#resource-icecube-open-data-format) · [ICPSR Metadata Exports](#resource-icpsr-metadata-exports) · [IIIF Presentation API](#resource-iiif-presentation-api) · [INDRA CoGEx](#resource-indra-cogex) · [Information Artifact Ontology (IAO)](#resource-iao) · [INSPIRE-HEP API](#resource-inspire-hep-api) · [Intelligence Task Ontology and Knowledge Graph (ITO)](#resource-intelligence-task-ontology-and-knowledge-graph) · [IPUMS International](#resource-ipums-international) · [ISA](#resource-isa) · [IVOA Standards](#resource-ivoa-standards) |
| <a id="index-j"></a>**J** | [JATS](#resource-jats) · [JSON Schema](#resource-json-schema) · [JSON-LD](#resource-json-ld) |
| <a id="index-k"></a>**K** | [KG-Registry](#resource-kg-registry) |
| <a id="index-l"></a>**L** | [LabOP](#resource-labop) · [LiLa: Linking Latin](#resource-lila) · [Linked Art](#resource-linked-art) · [LinkML](#resource-linkml) |
| <a id="index-m"></a>**M** | [Machine Learning Sailor Ontology (MLSO)](#resource-machine-learning-sailor-ontology) · [MaRDI Knowledge Graph](#resource-mardi-knowledge-graph) · [Materials Experiment Knowledge Graph (MekG)](#resource-mekg) · [Materials Literature Reconstruction (MatLitRecon)](#resource-matlitrecon) · [MathHub](#resource-mathhub) · [Mathlib](#resource-mathlib) · [MathML](#resource-mathml) · [MatKG](#resource-matkg) · [MatPortal](#resource-matportal) · [metaBUS taxonomy](#resource-metabus-taxonomy) · [Metadata4Ing](#resource-metadata4ing) · [MEX](#resource-mex) · [MGED-KG](#resource-mged-kg) · [MIAPPE](#resource-miappe) · [MICEE](#resource-micee) · [Micropublications](#resource-micropublications) · [MINSEQE](#resource-minseqe) · [MIQE 2.0](#resource-miqe-20) · [MISSY](#resource-missy) · [MIxS](#resource-mixs) · [Mizar Mathematical Library (MML)](#resource-mizar-mathematical-library) · [ML-Schema](#resource-ml-schema) · [MLflow Tracking](#resource-mlflow-tracking) · [MMLKG](#resource-mmlkg) · [Model Cards](#resource-model-cards) · [Modelica](#resource-modelica) · [MolKG](#resource-molkg) · [Monarch Initiative](#resource-monarch-initiative) · [MultiCat-KG](#resource-multicat-kg) |
| <a id="index-n"></a>**N** | [NanoMine](#resource-nanomine) · [Nanopublications](#resource-nanopublications) · [NCBI BioSample](#resource-ncbi-biosample) · [Neurodata Without Borders (NWB)](#resource-neurodata-without-borders) · [Neuroimaging Meta-Analysis Data Structure (NIMADS)](#resource-nimads) · [NeuroQuery](#resource-neuroquery) · [Neurostore / Neurosynth Compose](#resource-neurostore) · [Neurosynth](#resource-neurosynth) · [NeuroVault](#resource-neurovault) · [NeXus](#resource-nexus) · [NFDI-MatWerk](#resource-nfdi-matwerk) · [NFDI4Cat](#resource-nfdi4cat) · [NFDI4Chem](#resource-nfdi4chem) · [NFDI4Earth Knowledge Hub](#resource-nfdi4earth-knowledge-hub) · [NFDI4Health Metadata Schema](#resource-nfdi4health-metadata-schema) · [NFDI4Ing](#resource-nfdi4ing) · [NiMARE](#resource-nimare) · [NIMS Metallic Materials Reliability Data Model (Kinzoku)](#resource-kinzoku-data-model) · [NIST Materials Data Curation System (MDCS)](#resource-nist-materials-data-curation-system) · [NOMAD Metainfo](#resource-nomad-metainfo) |
| <a id="index-o"></a>**O** | [OBI](#resource-obi) · [OBO Foundry](#resource-obo-foundry) · [OMDoc](#resource-omdoc) · [OME Data Model](#resource-ome-data-model) · [OME-Zarr](#resource-ome-zarr) · [OMOP Common Data Model](#resource-omop-common-data-model) · [OntoDM-core](#resource-ontodm-core) · [OntoGen](#resource-ontogen) · [Ontology of Units of Measure (OM)](#resource-ontology-of-units-of-measure) · [Open Energy Knowledge Graph (OEKG)](#resource-open-energy-knowledge-graph) · [Open Energy Ontology (OEO)](#resource-open-energy-ontology) · [Open Provenance Model for Workflows (OPMW)](#resource-opmw) · [Open Reaction Database](#resource-open-reaction-database) · [OpenAIRE Graph](#resource-openaire-graph) · [OpenAlex](#resource-openalex) · [OpenBiodiv](#resource-openbiodiv) · [OpenCitations](#resource-opencitations) · [openEHR](#resource-openehr) · [OpenMath](#resource-openmath) · [openMINDS](#resource-openminds) · [OpenML](#resource-openml) · [OPTIMADE](#resource-optimade) · [ORCID](#resource-orcid) · [ORKG](#resource-orkg) · [ORKG Templates](#resource-orkg-templates) · [OSF Registrations](#resource-osf-registrations) |
| <a id="index-p"></a>**P** | [P-Plan](#resource-p-plan) · [PhySci](#resource-physci) · [PMD Core Ontology (PMDco)](#resource-pmd-core-ontology) · [PrimeKG](#resource-primekg) · [protocols.io](#resource-protocolsio) · [PROV-O](#resource-prov-o) · [Psych-DS](#resource-psych-ds) · [PsychArchives](#resource-psycharchives) · [Psychological Research Preregistration–Quantitative (PRP-QUANT)](#resource-prp-quant) · [PsychOpen CAMA](#resource-psychopen-cama) · [PsychPorta](#resource-psychporta) · [PubChemRDF](#resource-pubchemrdf) · [PubMed Knowledge Graph 2.0](#resource-pubmed-knowledge-graph-2-0) · [pySHACL](#resource-pyshacl) |
| <a id="index-q"></a>**Q** | [QUDT](#resource-qudt) · [Question and Test Interoperability (QTI)](#resource-question-and-test-interoperability) · [QuestionLink](#resource-questionlink) |
| <a id="index-r"></a>**R** | [RDA DMP Common Standard](#resource-rda-dmp-common-standard) · [RDA Metadata Standards Catalog](#resource-rda-metadata-standards-catalog) · [Reac4Cat](#resource-reac4cat) · [Reactome](#resource-reactome) · [REANA](#resource-reana) · [REMBI](#resource-rembi) · [ReproZip](#resource-reprozip) · [Research Articles in Simplified HTML (RASH)](#resource-rash) · [Research Graph metamodel](#resource-research-graph-metamodel) · [Research Organization Registry (ROR)](#resource-research-organization-registry) · [Research Resource Identifiers (RRID)](#resource-rrid) · [Research Software Directory](#resource-research-software-directory) · [RO-Crate](#resource-ro-crate) |
| <a id="index-s"></a>**S** | [SBML](#resource-sbml) · [Schema.org](#resource-schemaorg) · [SchemaMiner](#resource-schemaminer) · [ScholarlyData](#resource-scholarlydata) · [Scholia](#resource-scholia) · [Scholix / ScholeXplorer](#resource-scholix-scholexplorer) · [SciAtlas](#resource-sciatlas) · [Science Explorer (SciX/ADS)](#resource-scix-ads) · [Science-on-Schema.org (SOSO)](#resource-science-on-schemaorg-soso) · [Scientific Knowledge Graphs Interoperability Framework (SKG-IF)](#resource-skg-if) · [SciER](#resource-scier) · [SciERC](#resource-scierc) · [SciFact](#resource-scifact) · [SciSchema.org](#resource-scischemaorg) · [SDMX](#resource-sdmx) · [SED-ML](#resource-sed-ml) · [Semantic Scholar Academic Graph](#resource-semantic-scholar-academic-graph) · [SemMedDB](#resource-semmeddb) · [SemOpenAlex](#resource-semopenalex) · [SEPIO](#resource-sepio) · [SHACL](#resource-shacl) · [SiLA 2](#resource-sila-2) · [SIO](#resource-sio) · [SMART Protocols](#resource-smart-protocols) · [Software Heritage](#resource-software-heritage) · [Software Ontology (SWO)](#resource-software-ontology) · [SoftwareKG](#resource-softwarekg) · [Solid-state Synthesis Dataset](#resource-solid-state-synthesis-dataset) · [Solution-based Inorganic Synthesis Dataset](#resource-solution-synthesis-dataset) · [SOMEF](#resource-somef) · [SoMeSci](#resource-somesci) · [SOSA/SSN](#resource-sosassn) · [SPAR Ontologies](#resource-spar-ontologies) · [SPASE](#resource-spase) · [SPOKE](#resource-spoke) · [SWAN](#resource-swan) · [SWHID](#resource-swhid) |
| <a id="index-t"></a>**T** | [TEI](#resource-tei) · [The World Avatar](#resource-the-world-avatar) · [TreatmentBank](#resource-treatmentbank) |
| <a id="index-u"></a>**U** | [UCUM](#resource-ucum) · [Unified Astronomy Thesaurus (UAT)](#resource-unified-astronomy-thesaurus) · [Unified Study Definitions Model (USDM)](#resource-usdm) · [UniProt RDF](#resource-uniprot-rdf) |
| <a id="index-w"></a>**W** | [Web Annotation Data Model](#resource-web-annotation-data-model) · [Workflow Run RO-Crate](#resource-workflow-run-ro-crate) · [WorkflowHub](#resource-workflowhub) |
| <a id="index-x"></a>**X** | [XDL](#resource-xdl) |
| <a id="index-z"></a>**Z** | [ZIS](#resource-zis) · [ZPID Vocabularies](#resource-zpid-vocabularies) |
| **Aliases / components** | [AI-KG → CS-KG](#resource-cs-kg) · [CS-KG 2.0 → CS-KG](#resource-cs-kg) · [SoftwareKG Social / SoftwareKG PubMed → SoftwareKG](#resource-softwarekg) · [OpenBiodiv-O → OpenBiodiv](#resource-openbiodiv) · [DDI-Codebook / DDI-Lifecycle / DDI-CDI → DDI](#resource-ddi) · [TRS / WES / TES / DRS → GA4GH execution and registry APIs](#resource-ga4gh-apis) |

</details>

<a id="legend"></a>

<details>
<summary><strong>🏷️ Resource-type legend</strong> — what each symbol means</summary>

Subheading icons identify scientific domains, resource types, or specific contexts; navigation icons identify routes through the list. The icon–label pairs below apply to resource-type tags. Tags appear only when they add information beyond the heading. They describe function, not access conditions or quality.

| Tag | Resource type |
| --- | --- |
| 📋 `Guideline` | Reporting recommendations, checklists, or documentation templates. |
| 🧩 `Specification` | Data models, schemas, exchange formats, APIs, or protocol and workflow languages. |
| 🕸️ `Vocabulary` | Ontologies, controlled terms, or quantity and unit vocabularies. |
| 🛠️ `Tool` | Software for focused tasks such as extraction, conversion, validation, or analysis. |
| 🖥️ `Platform` | Integrated environments for creating, curating, sharing, or running research. |
| 🗄️ `Repository` | Archives and repositories that preserve and distribute research artifacts. |
| 🗂️ `Registry` | Catalogs and portals for finding standards, data, software, or workflows. |
| 👥 `Community` | Initiatives coordinating disciplinary research data practices and infrastructure. |
| 🌐 `Knowledge graph` | Populated, linked scientific content or scholarly metadata; not an ontology alone. |
| 📦 `Dataset` | Reusable structured records, annotations, findings, or formal knowledge collections. |

</details>

---

<a id="full-resource-list"></a>

## 📚 Full Resource List

<a id="reporting-guidelines"></a>

## Reporting Guidelines

Choose what to report about a study, experiment, or model.

- <a id="resource-apa-jars"></a>[APA JARS](https://apastyle.apa.org/jars) - Reporting standards for quantitative, qualitative, and mixed methods research in psychology.
- <a id="resource-astm-d4065"></a>[ASTM D4065](https://doi.org/10.1520/D4065-20) - Standard practice for determining and reporting the dynamic mechanical properties of plastics. Full standard requires access beyond the public scope.
- <a id="resource-dmiqe-2020"></a>[dMIQE 2020](https://doi.org/10.1093/clinchem/hvaa125) - Reporting checklist for quantitative digital PCR experiments, covering specimens, assay design, controls, analysis, and results.
- <a id="resource-electrical-cell-stimulation-documentation-requirements"></a>[Electrical Cell Stimulation Documentation Requirements](https://pubmed.ncbi.nlm.nih.gov/31946082/) - Proposed documentation requirements for electrical cell stimulation, covering devices, setup, applied stimuli, and experimental context for replication and numerical modeling.
- <a id="resource-encode-bulk-rna-seq-data-standards"></a>[ENCODE Bulk RNA-seq Data Standards](https://www.encodeproject.org/data-standards/rna-seq/long-rnas/) - Experimental and quality-control requirements for bulk RNA sequencing, including replication, read depth, replicate concordance, and metadata audits.
- <a id="resource-fair4rs-principles"></a>[FAIR4RS Principles](https://github.com/force11/FAIR4RS) - Principles for making research software findable, accessible, interoperable, and reusable; guidance rather than a validation schema.
- <a id="resource-genome-editing-reporting-recommendations"></a>[Genome Editing Reporting Recommendations (BREW)](https://doi.org/10.1021/acs.biochem.2c00431) - Recommendations in a genome-editing perspective for reporting formulations, reagent quantities, stoichiometry, delivery, and performance assessments.
- <a id="resource-miappe"></a>[MIAPPE](https://www.miappe.org/) - Minimum information checklist and metadata model for describing plant phenotyping experiments. 🧩 `Specification`
- <a id="resource-micee"></a>[MICEE](https://pmc.ncbi.nlm.nih.gov/articles/PMC3190048/) - Proposed minimum-information guidance for documenting cardiac electrophysiology experiments to support reproducibility, modeling, and data sharing.
- <a id="resource-minseqe"></a>[MINSEQE](https://doi.org/10.5281/zenodo.5706412) - Minimum information recommendations for describing high-throughput nucleotide sequencing experiments.
- <a id="resource-miqe-20"></a>[MIQE 2.0](https://doi.org/10.1093/clinchem/hvaf043) - Reporting guidance for quantitative real-time PCR experiments, including experimental design, controls, and analysis.
- <a id="resource-model-cards"></a>[Model Cards](https://doi.org/10.1145/3287560.3287596) - Structured documentation of machine learning models, intended uses, evaluation conditions, and limitations.
- <a id="resource-rembi"></a>[REMBI](https://doi.org/10.1038/s41592-021-01166-8) - Recommended metadata for biological images, linking image data to experimental and acquisition context.

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="scientific-metadata-schemas"></a>
<a id="scientific-data-models-and-formats"></a>

## Scientific Data Models and Formats

Choose the fields, relationships, and exchange formats for a scientific record. The subsections group each resource by its principal application area.

**Jump to:** [Across disciplines](#across-disciplines) · [Chemistry & materials](#chemistry-and-materials) · [Life & health sciences](#biology-medicine-and-neuroscience) · [Earth & environment](#earth-and-environmental-sciences) · [Physics & astronomy](#physics-and-astronomy) · [Social & behavioral sciences](#social-and-behavioral-sciences) · [Engineering](#engineering-and-simulation) · [Mathematics](#mathematics-and-formal-models) · [Humanities & linguistics](#humanities-and-linguistics)

<a id="across-disciplines"></a>

### Across Disciplines

- <a id="resource-allotrope-framework"></a>[Allotrope Framework](https://docs.allotrope.org/) - Data formats, models, and ontologies for representing laboratory analytical data and processes. 🕸️ `Vocabulary`
- <a id="resource-core-scientific-metadata-model"></a>[Core Scientific Metadata Model (CSMD)](https://icatproject-contrib.github.io/CSMD/) - Model for facility science metadata linking investigations, samples, instruments, datasets, and data files.
- <a id="resource-isa"></a>[ISA](https://isa-tools.org/format/specification) - Investigation, Study, and Assay model with ISA-Tab and ISA-JSON formats for experimental metadata.
- <a id="resource-research-graph-metamodel"></a>[Research Graph metamodel](https://researchgraph.org/schema/) - Entity and property model linking researchers, publications, datasets, grants, and organizations; its former Augment API project is closed.
- <a id="resource-scischemaorg"></a>[SciSchema.org](https://scischema.org/) - Expert-annotated schemas for scientific process descriptions, published as JSON Schema and SHACL across multiple disciplines.

<a id="chemistry-and-materials"></a>

### ⚗️ Chemistry and Materials

- <a id="resource-coremeta4cat"></a>[CoreMeta4Cat](https://github.com/nfdi4cat/CoreMeta4Cat) - LinkML metadata collection for catalysis, including a [catalytic reaction profile](https://github.com/nfdi4cat/CoreMeta4Cat/blob/main/src/coremeta4cat/schema/coremeta4cat_reaction_ap.yaml) and [chemical-reaction model](https://github.com/nfdi4cat/CoreMeta4Cat/blob/main/src/coremeta4cat/schema/chemical_reaction_ap.yaml) for participants, reactors, conditions, and yields.
- <a id="resource-crystallographic-information-framework"></a>[Crystallographic Information Framework (CIF)](https://www.iucr.org/resources/cif) - Exchange format and dictionaries for crystallographic structures, experiments, and results.
- <a id="resource-enzymeml"></a>[EnzymeML](https://enzymeml.github.io/) - Exchange format for enzyme reaction experiments, including reaction conditions and kinetic measurements.
- <a id="resource-nanomine"></a>[NanoMine](https://pubs.aip.org/aip/apm/article/6/11/111108/121743/NanoMine-schema-An-extensible-data-representation) - Polymer nanocomposite schema linking composition, processing, characterization, and properties; see the [MaterialsMine platform](https://materialsmine.org/) and [solution-processing XML elements](https://github.com/Duke-MatSci/nanomine/blob/master/src/jobs/XMLCONV/code_src/PNC_schema_081218.xsd#L144).
- <a id="resource-nexus"></a>[NeXus](https://fairmat-nfdi.github.io/nexus_definitions/) - Definitions for scientific measurement data, including [NXtomo](https://manual.nexusformat.org/classes/applications/NXtomo.html) for raw tomography and [NXtomoproc](https://manual.nexusformat.org/classes/applications/NXtomoproc.html) for reconstructed volumes and processing provenance.
- <a id="resource-kinzoku-data-model"></a>[NIMS Metallic Materials Reliability Data Model (Kinzoku)](https://doi.org/10.1080/27660400.2025.2518745) - Unified model for metallic-material reliability, including fatigue and creep, with [supplementary column specifications](https://mdr.nims.go.jp/datasets/1fdb3913-67e7-4f57-aa76-f1ae7fc16538) and a [registration-based database](https://metallicmaterials.nims.go.jp/en/).
- <a id="resource-nomad-metainfo"></a>[NOMAD Metainfo](https://docs.nomad-lab.eu/reference/metainfo.html) - Extensible metadata framework for describing materials science calculations, experiments, and their results.
- <a id="resource-open-reaction-database"></a>[Open Reaction Database](https://github.com/open-reaction-database/ord-schema) - Reaction data model and tools for recording chemical inputs, conditions, procedures, and outcomes. 🛠️ `Tool`
- <a id="resource-optimade"></a>[OPTIMADE](https://www.optimade.org/) - Common API specification and data structures for querying interoperable materials databases.

<a id="biology-medicine-and-neuroscience"></a>

### 🧬 Biology, Medicine, and Neuroscience

- <a id="resource-bids"></a>[BIDS](https://bids-specification.readthedocs.io/en/stable/) - Conventions for organizing neuroimaging and related data with structured metadata and directory layouts.
- <a id="resource-cdisc"></a>[CDISC](https://www.cdisc.org/standards) - Standards for representing and exchanging clinical research data from collection through analysis and submission.
- <a id="resource-dicom"></a>[DICOM](https://www.dicomstandard.org/current) - Standard for medical imaging information, including image objects, acquisition metadata, and exchange services.
- <a id="resource-mixs"></a>[MIxS](https://genomicsstandardsconsortium.github.io/mixs/) - Minimum information checklists and environmental extensions for describing sequence data and their sampling context. 📋 `Guideline`
- <a id="resource-ncbi-biosample"></a>[NCBI BioSample](https://www.ncbi.nlm.nih.gov/biosample/docs/packages/) - Attribute packages for describing biological source materials used in sequencing and other experiments.
- <a id="resource-neurodata-without-borders"></a>[Neurodata Without Borders (NWB)](https://nwb.org/) - Data standard and software ecosystem for neurophysiology recordings and metadata, with [extracellular](https://nwb-schema.readthedocs.io/en/stable/format.html#extracellular-electrophysiology) and [intracellular](https://nwb-schema.readthedocs.io/en/stable/format.html#intracellular-electrophysiology) schema specifications.
- <a id="resource-nimads"></a>[Neuroimaging Meta-Analysis Data Structure (NIMADS)](https://github.com/neurostuff/NIMADS) - JSON data structure and schemas for exchanging neuroimaging meta-analysis studies, analyses, coordinates, and annotations.
- <a id="resource-nfdi4health-metadata-schema"></a>[NFDI4Health Metadata Schema](https://www.nfdi4health.de/en/service/metadata-schema.html) - Modular health-study metadata model with ART-DECOR definitions, FHIR profiles, and JSON Schema used by the Health Study Hub.
- <a id="resource-ome-data-model"></a>[OME Data Model](https://docs.openmicroscopy.org/ome-model/6.3.1/) - Model for microscopy images, instruments, acquisition settings, and associated metadata.
- <a id="resource-ome-zarr"></a>[OME-Zarr](https://ngff.openmicroscopy.org/) - Next-generation file format for multidimensional bioimaging data and metadata using Zarr storage.
- <a id="resource-omop-common-data-model"></a>[OMOP Common Data Model](https://ohdsi.github.io/CommonDataModel/) - Standardized tables, fields, and vocabulary conventions for reusable analysis of observational health data.
- <a id="resource-openehr"></a>[openEHR](https://specifications.openehr.org/) - Specifications and archetype-based models for interoperable electronic health record information.
- <a id="resource-openminds"></a>[openMINDS](https://github.com/openMetadataInitiative/openMINDS) - Modular neuroscience metadata schemas for research products and activities, including versioned [electrophysiology](https://github.com/openMetadataInitiative/openMINDS/tree/main/schemas/v4.0/ephys) and [electrode-array](https://github.com/openMetadataInitiative/openMINDS/blob/main/schemas/v4.0/ephys/device/electrodeArray.schema.omi.json) models.
- <a id="resource-sbml"></a>[SBML](https://sbml.org/) - Exchange format for computational models of biological processes, including reaction networks and model parameters.
- <a id="resource-usdm"></a>[Unified Study Definitions Model (USDM)](https://www.cdisc.org/ddf) - CDISC/TransCelerate model for structured clinical-study definitions and protocol information, with released API schemas, terminology, and conformance guidance.

<a id="earth-and-environmental-sciences"></a>

### 🌍 Earth and Environmental Sciences

- <a id="resource-cf-conventions"></a>[CF Conventions](https://cfconventions.org/) - Climate and Forecast metadata conventions for interpreting variables, coordinates, and units in scientific datasets.
- <a id="resource-darwin-core"></a>[Darwin Core](https://dwc.tdwg.org/) - Standard terms for sharing biodiversity information about organisms, occurrences, sampling events, and related entities. 🕸️ `Vocabulary`
- <a id="resource-ecological-metadata-language"></a>[Ecological Metadata Language (EML)](https://eml.ecoinformatics.org/) - Metadata standard for describing ecological datasets, methods, coverage, entities, and attributes.
- <a id="resource-ecological-traitdata-standard"></a>[Ecological Traitdata Standard (ETS)](https://github.com/EcologicalTraitData/ETS) - Vocabulary and tabular field conventions for quantitative and qualitative ecological traits, with CSV term definitions and an OWL release. 🕸️ `Vocabulary`
- <a id="resource-efi-forecast-standards"></a>[EFI Forecast Standards](https://github.com/eco4cast/EFIstandards) - Community ecological-forecast output conventions, forecast-specific EML metadata, examples, and an R metadata validator; development is ongoing. 🛠️ `Tool`

<a id="physics-and-astronomy"></a>

### ⚛️ Physics and Astronomy

- <a id="resource-edm4hep"></a>[EDM4hep](https://github.com/key4hep/EDM4hep) - Common event data model for high-energy physics simulation, reconstruction, and analysis.
- <a id="resource-fits"></a>[FITS](https://fits.gsfc.nasa.gov/fits_standard.html) - Standard format for astronomical data with headers describing arrays, tables, and observations.
- <a id="resource-hepdata-submission-format"></a>[HEPData Submission Format](https://hepdata-submission.readthedocs.io/en/latest/) - YAML format for high-energy physics tables, variables, uncertainties, and associated submission metadata.
- <a id="resource-icecube-open-data-format"></a>[IceCube Open Data Format](https://icecube.umd.edu/PublicData/) - Legacy binary event format for calibrated IceCube detector hits and triggers, with byte-layout documentation and Python reader tools; distinct from newer analysis-specific releases.
- <a id="resource-ivoa-standards"></a>[IVOA Standards](https://www.ivoa.net/documents/) - Specifications for interoperable astronomical data models, discovery, access, and exchange within the Virtual Observatory.
- <a id="resource-spase"></a>[SPASE](https://spase-group.org/) - Information model and XML schemas describing heliophysics observatories, instruments, data products, and simulations.

<a id="social-and-behavioral-sciences"></a>

### 👥 Social and Behavioral Sciences

- <a id="resource-cessda-metadata-model"></a>[CESSDA Metadata Model (CMM)](https://www.cessda.eu/Metadata-Office) - DDI-based metadata model and field guidance for describing and discovering quantitative social-science studies across archives.
- <a id="resource-ddi"></a>[DDI](https://ddialliance.org/) - Family of metadata standards: [Codebook](https://ddialliance.org/ddi-codebook) for datasets, [Lifecycle](https://ddialliance.org/ddi-lifecycle) for research processes, and [CDI](https://ddialliance.org/ddi-cdi) for cross-domain integration.
- <a id="resource-gsim"></a>[Generic Statistical Information Model (GSIM)](https://unece.org/statistics/modernstats/gsim) - Conceptual information model for statistical production inputs and outputs, with a UML model and definitions; distinct from record-level validation.
- <a id="resource-psych-ds"></a>[Psych-DS](https://psychds-docs.readthedocs.io/en/latest/) - Dataset organization and metadata specification for psychological research data.
- <a id="resource-question-and-test-interoperability"></a>[Question and Test Interoperability (QTI)](https://www.1edtech.org/standards/qti) - Exchange model for assessment items, tests, and response interactions, useful for sharing educational measurement instruments.
- <a id="resource-sdmx"></a>[SDMX](https://docs.sdmx.org/latest/) - Information model, exchange formats, and APIs for statistical observations, dimensions, code lists, and reference metadata.

<a id="engineering-and-simulation"></a>

### ⚙️ Engineering and Simulation

- <a id="resource-functional-mock-up-interface"></a>[Functional Mock-up Interface (FMI)](https://fmi-standard.org/) - Interface and package specification for exchanging dynamic simulation models and connecting co-simulations.
- <a id="resource-modelica"></a>[Modelica](https://specification.modelica.org/) - Equation-based modeling language for multi-domain physical systems and executable scientific and engineering simulations.

<a id="mathematics-and-formal-models"></a>

### ∑ Mathematics and Formal Models

- <a id="resource-mathml"></a>[MathML](https://www.w3.org/TR/MathML3/) - Markup for mathematical expressions; Content MathML represents mathematical structure, while Presentation MathML describes notation.
- <a id="resource-omdoc"></a>[OMDoc](https://github.com/OMDoc/OMDoc) - XML-based representation of mathematical documents, statements, proofs, and theories, with schemas and examples.
- <a id="resource-openmath"></a>[OpenMath](https://openmath.org/about/) - Standard for exchanging mathematical objects with explicit semantics defined through reusable content dictionaries.

<a id="humanities-and-linguistics"></a>

### 🏛️ Humanities and Linguistics

- <a id="resource-ao-cat"></a>[ARIADNE Ontology (AO-Cat)](https://zenodo.org/records/15268835) - Formal ontology for archaeological resources and research-infrastructure catalogues, with versioned machine-readable releases. 🕸️ `Vocabulary`
- <a id="resource-clarin-cmdi"></a>[CLARIN CMDI](https://www.clarin.eu/content/cmdi-component-metadata-infrastructure) - Reusable metadata components and profiles for describing language resources and linking fields to shared concepts.
- <a id="resource-iiif-presentation-api"></a>[IIIF Presentation API](https://iiif.io/api/presentation/3.0/) - JSON-LD manifests for arranging and annotating digitized research sources such as manuscripts, images, and audiovisual material.
- <a id="resource-linked-art"></a>[Linked Art](https://linked.art/) - CIDOC CRM-based data model and JSON-LD API for cultural-heritage objects, events, provenance, and assertions.
- <a id="resource-tei"></a>[TEI](https://tei-c.org/guidelines/) - Modular XML schemas for encoding research texts, primary sources, linguistic features, and associated scholarly annotations.

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="scientific-meaning-and-measurement"></a>

## Scientific Meaning and Measurement

Connect records to shared scientific concepts, experimental context, quantity kinds, and units.

**Jump to:** [Ontologies & vocabularies](#ontologies-and-scientific-vocabularies) · [Quantities & units](#quantities-and-measurement-units)

<a id="ontologies-and-scientific-vocabularies"></a>

### 🕸️ Ontologies and Scientific Vocabularies

Reuse terms and relationships for describing scientific entities, methods, and events.

- <a id="resource-agrovoc"></a>[AGROVOC](https://www.fao.org/agrovoc/) - Multilingual linked vocabulary for food, agriculture, forestry, and related research concepts.
- <a id="resource-battinfo"></a>[BattINFO](https://github.com/BIG-MAP/BattINFO) - EMMO-based ontology for describing batteries, their materials, interfaces, and electrochemical measurements.
- <a id="resource-chemical-methods-ontology"></a>[Chemical Methods Ontology (CHMO)](https://obofoundry.org/ontology/chmo.html) - Vocabulary for methods used to collect, prepare, and characterize chemical and material samples.
- <a id="resource-cidoc-crm"></a>[CIDOC CRM](https://cidoc-crm.org/) - Formal ontology for integrating cultural-heritage entities, events, and documentation across collections.
- <a id="resource-cognitive-atlas"></a>[Cognitive Atlas](https://www.cognitiveatlas.org/) - Knowledge base connecting cognitive concepts to experimental tasks and their relationships.
- <a id="resource-cognitive-paradigm-ontology"></a>[Cognitive Paradigm Ontology (CogPO)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3682219/) - Ontology for describing behavioral experimental paradigms through stimuli, instructions, and responses.
- <a id="resource-crmsci"></a>[CRMsci](https://cidoc-crm.org/crmsci) - CIDOC CRM extension for scientific observations, measurements, sampling, and processed data across empirical sciences.
- <a id="resource-crmsoc"></a>[CRMsoc](https://cidoc-crm.org/crmsoc) - CIDOC CRM extension for documentary evidence about social relationships, rights, economic activities, plans, and evaluations.
- <a id="resource-edam"></a>[EDAM](https://edamontology.org/page) - Ontology of data-analysis operations, topics, data types, and formats used in life-science software descriptions.
- <a id="resource-elsst"></a>[ELSST](https://elsst.cessda.eu/) - Multilingual social-science thesaurus covering areas including politics, economics, education, and population research.
- <a id="resource-emmo"></a>[EMMO](https://github.com/emmo-repo/EMMO) - Ontological framework for representing materials, physical phenomena, measurements, and modeling concepts.
- <a id="resource-envo"></a>[ENVO](https://github.com/EnvironmentOntology/envo) - Community ontology for describing environmental entities and contexts of biological and ecological observations.
- <a id="resource-gesis-variables-relations"></a>[GESIS Variables Relations vocabulary](https://vocabularies.cessda.eu/vocabulary/Variables-Relations) - SKOS vocabulary for describing relationships and changes between survey variables, including cross-wave and cross-survey comparisons.
- <a id="resource-hed"></a>[HED](https://www.hedtags.org/hed-resources/hed-specification/01_Introduction.html) - Hierarchical Event Descriptors for machine-readable annotation of events in experimental data.
- <a id="resource-hed-task-models"></a>[HED Task Models](https://www.hedtags.org/hed-task/) - Structured task models linking experimental designs, conditions, and cognitive processes; the [task catalog](https://www.hedtags.org/hed-task/tasks/tasks_alphabetically.html) includes a [Stroop Color-Word representation](https://www.hedtags.org/hed-task/tasks/hedtsk_stroop_color_word.html). 🧩 `Specification`
- <a id="resource-iao"></a>[Information Artifact Ontology (IAO)](https://github.com/information-artifact-ontology/IAO) - OWL vocabulary for information entities, data items, and what they are about, providing reusable foundations for scientific information models.
- <a id="resource-machine-learning-sailor-ontology"></a>[Machine Learning Sailor Ontology (MLSO)](https://dtai-kg.github.io/MLSO/) - Ontology linking machine-learning datasets, tasks, pipelines, experiments, software, and publications; extends ML-Schema.
- <a id="resource-metabus-taxonomy"></a>[metaBUS taxonomy](https://bioportal.bioontology.org/ontologies/METABUS) - OWL taxonomy of psychological constructs for organizing research findings; this alpha ontology release is separate from access to the metaBUS databank.
- <a id="resource-metadata4ing"></a>[Metadata4Ing](https://w3id.org/nfdi4ing/metadata4ing/) - Ontology for describing research data generation, investigated objects, methods, tools, and participants.
- <a id="resource-mex"></a>[MEX](https://github.com/mexplatform/mex-vocabulary) - PROV-based vocabulary for machine-learning experiment configurations, algorithms, executions, and performance measures.
- <a id="resource-ml-schema"></a>[ML-Schema](https://github.com/ML-Schema/core) - Reusable RDF schema and examples for machine-learning tasks, datasets, algorithms, and experiments; the W3C community group is closed.
- <a id="resource-obi"></a>[OBI](https://obi-ontology.org/) - Ontology for Biomedical Investigations covering study designs, assays, instruments, materials, and data.
- <a id="resource-ontodm-core"></a>[OntoDM-core](https://github.com/panovp/ontodm-core) - Ontology of core data-mining entities, including datasets, tasks, algorithms, and implementations, with reusable OWL definitions.
- <a id="resource-open-energy-ontology"></a>[Open Energy Ontology (OEO)](https://github.com/OpenEnergyPlatform/ontology) - Ontology for interpreting and connecting energy-system models, data, scenarios, and assumptions.
- <a id="resource-physci"></a>[PhySci](https://aysegulsay.github.io/PhySci.html) - Research ontology relating physics publications to problems, methods, theories, equations, and experimental context.
- <a id="resource-pmd-core-ontology"></a>[PMD Core Ontology (PMDco)](https://github.com/materialdigital/core-ontology) - Ontology for connecting materials, processes, equipment, and data in materials science and engineering.
- <a id="resource-reac4cat"></a>[Reac4Cat](https://github.com/AleSteB/Reac4Cat) - Catalytic-reaction ontology with example laboratory and simulation records for description-logic classification and inference.
- <a id="resource-sio"></a>[SIO](https://github.com/MaastrichtU-IDS/semanticscience) - Integrated ontology of objects, processes, attributes, and relations for linking scientific descriptions and measurements.
- <a id="resource-smart-protocols"></a>[SMART Protocols](https://pmc.ncbi.nlm.nih.gov/articles/PMC5683383/) - Ontology for protocol documents and workflows, including [PCR protocol, amplification, and thermal-cycling representations](https://github.com/oxgiraldo/SMART-Protocols/blob/master/SP_ontology_V4.0/SP_doc_wf_UC_V4.0.owl#L6410).
- <a id="resource-software-ontology"></a>[Software Ontology (SWO)](https://github.com/allysonlister/swo) - Ontology for describing software, tasks, versions, licenses, and related data and provenance in scientific workflows.
- <a id="resource-sosassn"></a>[SOSA/SSN](https://www.w3.org/TR/vocab-ssn/) - W3C ontologies for sensors, observations, sampling, actuators, and their scientific context.
- <a id="resource-the-world-avatar"></a>[The World Avatar](https://github.com/TheWorldAvatar) - Knowledge graph platform combining domain ontologies with software agents for scientific data integration and computational services. 🖥️ `Platform`
- <a id="resource-unified-astronomy-thesaurus"></a>[Unified Astronomy Thesaurus (UAT)](https://astrothesaurus.org/) - Controlled astronomical concepts and relationships with downloadable releases and a vocabulary API.

<a id="quantities-and-measurement-units"></a>

### 📐 Quantities and Measurement Units

Identify the quantity being measured and how its value is expressed.

- <a id="resource-ontology-of-units-of-measure"></a>[Ontology of Units of Measure (OM)](https://github.com/HajoRijgersberg/OM) - Ontology of quantities, units, dimensions, and measurement scales for scientific applications. 🕸️ `Vocabulary`
- <a id="resource-qudt"></a>[QUDT](https://www.qudt.org/) - Linked vocabularies of quantity kinds, units, dimension vectors, and conversion information. 🕸️ `Vocabulary`
- <a id="resource-ucum"></a>[UCUM](https://ucum.org/ucum) - Unified Code for Units of Measure for unambiguous machine communication of measurement units. 🧩 `Specification`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="scientific-knowledge-graphs-and-structured-findings"></a>

## Scientific Knowledge Graphs and Structured Findings

Explore structured scientific knowledge, extracted relations, curated records, and reusable findings.

**Jump to:** [Literature-derived graphs](#literature-derived-graphs) · [Curated & integrated graphs](#curated-and-integrated-graphs) · [Evidence synthesis](#structured-evidence-synthesis) · [Annotated corpora](#annotated-scientific-corpora) · [Structured records](#structured-research-datasets) · [Formal mathematics](#formal-mathematical-knowledge)

<a id="literature-derived-graphs"></a>

### 🌐 Literature-Derived Knowledge Graphs

Explore scientific entities and relationships extracted from publications, with links to their evidence.

- <a id="resource-cs-kg"></a>[CS-KG](https://scholkg.kmi.open.ac.uk/) - Literature-derived computer-science entities and relations, including tasks, methods, materials, and metrics; supersedes AI-KG.
- <a id="resource-gnbr"></a>[Global Network of Biomedical Relationships (GNBR)](https://zenodo.org/records/3346007) - Versioned biomedical relation networks with entity identifiers, relation themes, weights, and PubMed evidence; consult the release warning about missing citations.
- <a id="resource-indra-cogex"></a>[INDRA CoGEx](https://discovery.indra.bio/) - Biomedical mechanism and context graph integrating literature-derived causal statements with ontologies and structured databases.
- <a id="resource-matlitrecon"></a>[Materials Literature Reconstruction (MatLitRecon)](https://github.com/Shaoruisun/LLMs-MatLitRecon) - Released materials-literature extraction records, synthesis information, graph-relation tables, and reconstruction code. 📦 `Dataset`
- <a id="resource-matkg"></a>[MatKG](https://doi.org/10.1038/s41597-024-03039-z) - Materials entities and relations extracted from research abstracts and captions, with RDF/CSV data and publication links.
- <a id="resource-mged-kg"></a>[MGED-KG](https://zenodo.org/records/11315713) - Chinese–English materials-terminology graph with term explanations and hierarchical category labels extracted from text.
- <a id="resource-multicat-kg"></a>[MultiCat-KG](https://github.com/chenggroup/catkg) - Catalysis literature extraction and normalization pipeline with reaction tables and a sample Neo4j graph; the released sample is smaller than the reported full graph. 🛠️ `Tool`
- <a id="resource-openbiodiv"></a>[OpenBiodiv](https://biodiversityknowledgehub.eu/fair-data-place/explore-linked-data/) - Biodiversity graph from taxonomic literature and treatments, using the associated OpenBiodiv-O ontology. 🕸️ `Vocabulary`
- <a id="resource-sciatlas"></a>[SciAtlas](https://github.com/zjunlp/SciAtlas) - Multidisciplinary scientific graph retrieval interfaces for literature and research concepts; hosted API requires registration and a token. 🛠️ `Tool`
- <a id="resource-semmeddb"></a>[SemMedDB](https://lhncbc.nlm.nih.gov/temp/SemRep_SemMedDB_SKR/SemMedDB_download.html) - SemRep-extracted biomedical predications with publication identifiers and downloadable tables; the final release requires a UTS account.

<a id="curated-and-integrated-graphs"></a>

### 🌐 Curated and Integrated Knowledge Graphs

Explore linked scientific records assembled through expert curation or integration of existing datasets.

- <a id="resource-gene-ontology-and-annotations"></a>[Gene Ontology and annotations](https://geneontology.org/) - Ontology of gene-product functions together with separately released, evidence-attributed annotations; use matched releases. 🕸️ `Vocabulary` 📦 `Dataset`
- <a id="resource-gesis-kg"></a>[GESIS KG](https://data.gesis.org/gesiskg/site/) - Linked social-science metadata connecting datasets, publications, variables, instruments, and methods through RDF and public APIs.
- <a id="resource-hetionet"></a>[Hetionet](https://github.com/hetio/hetionet) - Integrated biomedical network relating diseases, drugs, genes, and other entities, with downloadable typed nodes and edges.
- <a id="resource-intelligence-task-ontology-and-knowledge-graph"></a>[Intelligence Task Ontology and Knowledge Graph (ITO)](https://github.com/OpenBioLink/ITO) - Curated AI task and metric hierarchies with benchmark results, available as OWL and smaller JSON hierarchy exports. 🕸️ `Vocabulary`
- <a id="resource-lila"></a>[LiLa: Linking Latin](https://lila-erc.eu/about/) - Latin linguistic knowledge base linking lemmas, lexical resources, and annotated corpora through shared identifiers and SPARQL access.
- <a id="resource-mardi-knowledge-graph"></a>[MaRDI Knowledge Graph](https://www.mardi4nfdi.de/portal/portal) - Wikibase graph connecting mathematical research data, publications, software, algorithms, and models through the MaRDI Portal.
- <a id="resource-mekg"></a>[Materials Experiment Knowledge Graph (MekG)](https://data.caltech.edu/records/h88fq-dk449) - Downloadable Neo4j graph linking materials samples, experimental operations, results, and provenance from high-throughput experimentation.
- <a id="resource-molkg"></a>[MolKG](https://github.com/pat-jj/Gode) - Molecular knowledge graph distributed with the GODE research code, including processed chemical relations and graph-construction scripts.
- <a id="resource-monarch-initiative"></a>[Monarch Initiative](https://monarchinitiative.org/) - Integrated genotype–phenotype knowledge with cross-species links and programmatic graph access for biomedical research.
- <a id="resource-open-energy-knowledge-graph"></a>[Open Energy Knowledge Graph (OEKG)](https://openenergyplatform.github.io/organisation/family_members/knowledge-representation/oekg/) - RDF knowledge graph connecting energy-system scenarios, studies, and assumptions using the Open Energy Ontology.
- <a id="resource-orkg"></a>[ORKG](https://orkg.org/about) - Platform for describing, curating, and comparing research contributions in a knowledge graph. 🖥️ `Platform`
- <a id="resource-primekg"></a>[PrimeKG](https://zitniklab.hms.harvard.edu/projects/PrimeKG/) - Precision-medicine graph integrating biomedical resources across diseases, genes, drugs, pathways, and phenotypes.
- <a id="resource-pubchemrdf"></a>[PubChemRDF](https://pubchem.ncbi.nlm.nih.gov/docs/rdf) - RDF representation linking chemical compounds, substances, bioassays, and related biological knowledge.
- <a id="resource-reactome"></a>[Reactome](https://reactome.org/ContentService/) - Curated biological pathway and reaction knowledge with a documented data model, graph downloads, and content API.
- <a id="resource-spoke"></a>[SPOKE](https://spoke.ucsf.edu/) - Integrated biomedical graph connecting molecular, clinical, and environmental entities; full graph access is subject to licensing arrangements.
- <a id="resource-uniprot-rdf"></a>[UniProt RDF](https://www.uniprot.org/help/sparql) - Linked protein knowledge represented in RDF for federated SPARQL queries and integration with other biological resources.

<a id="structured-evidence-synthesis"></a>

### 📊 Structured Evidence Synthesis

Compare coded study findings using meta-analytic datasets and synthesis software.

- <a id="resource-brainmap"></a>[BrainMap](https://brainmap.org/sleuth/) - Curated neuroimaging experiments, coordinates, and coded study metadata for meta-analysis; querying through Sleuth requires a BrainMap account. 📦 `Dataset`
- <a id="resource-cooperation-databank"></a>[Cooperation Databank (CoDa)](https://cooperationdatabank.org/about-coda/) - Ontology-backed records of human-cooperation studies and findings supporting queryable, on-demand research synthesis. 🌐 `Knowledge graph` 📦 `Dataset`
- <a id="resource-neuroquery"></a>[NeuroQuery](https://github.com/neuroquery/neuroquery) - Literature-trained predictive brain mapping with reusable data and software; predictive synthesis rather than conventional statistical meta-analysis. 🛠️ `Tool` 📦 `Dataset`
- <a id="resource-neurostore"></a>[Neurostore / Neurosynth Compose](https://github.com/neurostuff/neurostore) - Neuroimaging study-data and meta-analysis platform combining Neurostore metadata APIs with Neurosynth Compose curation and analysis workflows. 🖥️ `Platform`
- <a id="resource-neurosynth"></a>[Neurosynth](https://www.neurosynth.org/) - Literature-derived fMRI activation records and automated synthesis; links to the newer Neurosynth Compose workflow. 📦 `Dataset` 🛠️ `Tool`
- <a id="resource-neurovault"></a>[NeuroVault](https://neurovault.org/api-docs/) - Repository of unthresholded neuroimaging statistical maps with JSON APIs for images, collections, and atlases. 📦 `Dataset` 🗄️ `Repository`
- <a id="resource-nimare"></a>[NiMARE](https://nimare.readthedocs.io/en/stable/) - Neuroimaging synthesis software with structured study data for coordinate- and image-based meta-analysis. 🛠️ `Tool`
- <a id="resource-psychopen-cama"></a>[PsychOpen CAMA](https://cama.psychopen.eu/) - Platform for sharing meta-analytic datasets, reproducing analyses, and collaboratively updating psychological evidence. 📦 `Dataset` 🖥️ `Platform`

<a id="annotated-scientific-corpora"></a>

### 📦 Annotated Scientific Corpora

Find annotated corpora for extracting scientific entities, relationships, and evidence.

- <a id="resource-scier"></a>[SciER](https://github.com/edzq/SciER) - Annotated full-text scientific documents identifying datasets, methods, tasks, and their relations for information-extraction research.
- <a id="resource-scierc"></a>[SciERC](https://nlp.cs.washington.edu/sciIE/) - Scientific abstract annotations for entities, relations, and coreference, supporting evaluation of knowledge-graph construction.
- <a id="resource-scifact"></a>[SciFact](https://github.com/allenai/scifact) - Scientific claims paired with evidence documents, rationales, and support/refutation labels; public test claims omit gold labels.
- <a id="resource-somesci"></a>[SoMeSci](https://data.gesis.org/somesci/) - Manually annotated software mentions and contextual information in scientific papers, for software-mention extraction and linking.

<a id="structured-research-datasets"></a>

### 📦 Structured Research Records and Harmonization

Reuse structured measurements, experimental records, and survey-variable correspondences.

- <a id="resource-european-question-bank"></a>[European Question Bank (EQB)](https://www.cessda.eu/Tools/EQB) - DDI-based discovery of survey questions and associated study metadata from European social-science archives. 🗂️ `Registry`
- <a id="resource-european-social-survey"></a>[European Social Survey (ESS)](https://api.ess.sikt.no/docs) - Cross-national survey data and variable documentation, with a beta DOI-based data-file download API requiring a registered user identifier.
- <a id="resource-ipums-international"></a>[IPUMS International](https://international.ipums.org/international-action/faq) - Harmonized census microdata with documented variables and recoding provenance; data access requires approval and terms.
- <a id="resource-missy"></a>[MISSY](https://www.gesis.org/en/missy/general-information) - Structured, DDI-based documentation for official microdata, supporting comparison of variables and survey implementations.
- <a id="resource-questionlink"></a>[QuestionLink](https://www.gesis.org/en/services/processing-and-analyzing-data/data-harmonization/question-link) - Documented survey measurement correspondences and recoding scripts for selected concepts across instruments. 🛠️ `Tool`
- <a id="resource-solid-state-synthesis-dataset"></a>[Solid-state Synthesis Dataset](https://github.com/CederGroupHub/text-mined-synthesis_public) - Downloadable literature-mined inorganic synthesis recipes with targets, precursors, operations, and conditions in structured JSON.
- <a id="resource-solution-synthesis-dataset"></a>[Solution-based Inorganic Synthesis Dataset](https://github.com/CederGroupHub/text-mined-solution-synthesis_public) - Literature-mined JSON recipes recording inorganic synthesis targets, precursors, quantities, operations, and reaction information.
- <a id="resource-treatmentbank"></a>[TreatmentBank](https://plazi.org/treatmentbank/) - Taxonomic treatments and associated specimen, citation, and figure records extracted and linked from biodiversity publications.
- <a id="resource-zis"></a>[ZIS](https://zis.gesis.org/) - Documented survey items, scales, questionnaires, tests, and indices; reusable instruments rather than machine-enforced validation rules.

<a id="formal-mathematical-knowledge"></a>

### ∑ Formal Mathematical Knowledge

Explore formal definitions, theorems, proofs, and their linked representations.

- <a id="resource-mathhub"></a>[MathHub](https://docs.mathhub.info/legacy/libraries) - Mathematical archive conventions and libraries of formal or semiformal documents; the current portal uses FLAMS, while these library-layout docs are legacy. 🗂️ `Registry`
- <a id="resource-mathlib"></a>[Mathlib](https://mathlib.org/) - Community library of mathematical definitions and machine-checked proofs in Lean, reusable through formal imports. 📦 `Dataset`
- <a id="resource-mizar-mathematical-library"></a>[Mizar Mathematical Library (MML)](https://mizar.uwb.edu.pl/project/) - Library of formally checked mathematical definitions, theorems, and proofs in Mizar; library and system distributions have separate reuse terms. 📦 `Dataset`
- <a id="resource-mmlkg"></a>[MMLKG](https://www.nature.com/articles/s41597-023-02681-3) - GraphML representation of Mizar definitions, statements, proofs, and their relationships, with accompanying RDF links. 🌐 `Knowledge graph`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="claims-evidence-and-semantic-publishing"></a>

## Scientific Claims, Evidence, and Semantic Publishing

Represent scientific assertions, their supporting evidence, and their communication in research publications.

**Jump to:** [Claims & evidence models](#claims-and-evidence-models) · [Semantic publishing](#semantic-publishing)

<a id="claims-and-evidence-models"></a>

### 💬 Claims and Evidence Models

- <a id="resource-bel"></a>[Biological Expression Language (BEL)](https://openbel.org/) - Language for causal and correlative biological statements with supporting publications and experimental context. 🧩 `Specification`
- <a id="resource-crminf"></a>[CRMinf](https://cidoc-crm.org/crminf) - CIDOC CRM extension for representing premises, beliefs, conclusions, and inference-making in evidence-based research. 🕸️ `Vocabulary`
- <a id="resource-evidence-and-conclusion-ontology"></a>[Evidence and Conclusion Ontology (ECO)](https://evidenceontology.org/) - Vocabulary of evidence types and assertion methods for documenting the support behind biological annotations. 🕸️ `Vocabulary`
- <a id="resource-micropublications"></a>[Micropublications](https://pmc.ncbi.nlm.nih.gov/articles/PMC4530550/) - Semantic model linking scientific claims to supporting evidence, arguments, annotations, and attribution. 🕸️ `Vocabulary`
- <a id="resource-sepio"></a>[SEPIO](https://github.com/monarch-initiative/SEPIO-ontology) - OWL model for the evidence and provenance supporting scientific assertions, extensible with domain-specific evidence structures. 🕸️ `Vocabulary`
- <a id="resource-swan"></a>[SWAN](https://github.com/pav-ontology/swan-ontology) - Archived OWL ontology for scientific discourse, hypotheses, claims, and supporting relationships; useful as a historical semantic-publishing model. 🕸️ `Vocabulary`

<a id="semantic-publishing"></a>

### 📄 Semantic Publishing and Annotation

- <a id="resource-credit"></a>[Contributor Roles Taxonomy (CRediT)](https://credit.niso.org/) - NISO taxonomy of contributor roles for recording structured research contributions, with implementation guidance for publishing systems. 🕸️ `Vocabulary`
- <a id="resource-jats"></a>[JATS](https://www.niso.org/standards-committees/jats) - XML tag suites and schemas for exchanging journal-article content, including structured sections, references, and metadata. 🧩 `Specification`
- <a id="resource-rash"></a>[Research Articles in Simplified HTML (RASH)](https://rash-framework.github.io/) - HTML-based research-article format and tools supporting semantic annotation with RDFa. 🧩 `Specification`
- <a id="resource-spar-ontologies"></a>[SPAR Ontologies](https://sparontologies.github.io/) - Modular publishing ontologies including CiTO, FaBiO, and DoCO for citations, bibliographic entities, and document structure. 🕸️ `Vocabulary`
- <a id="resource-web-annotation-data-model"></a>[Web Annotation Data Model](https://www.w3.org/TR/annotation-model/) - JSON-LD model linking annotations to whole resources or selected fragments, enabling exchange of research annotations. 🧩 `Specification`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="protocols-workflows-and-laboratory-tools"></a>

## Protocols, Workflows, and Laboratory Tools

Specify procedures, execute analyses, and document laboratory work.

**Jump to:** [Protocols & instruments](#laboratory-protocols-and-automation) · [Computational workflows](#computational-workflows) · [Records & protocol sharing](#laboratory-records-and-protocol-sharing)

<a id="laboratory-protocols-and-automation"></a>

### 🧪 Laboratory Protocols and Instrument Interfaces

Represent laboratory operations and communicate with instruments.

- <a id="resource-autoprotocol"></a>[Autoprotocol](https://autoprotocol.org/) - Structured language for specifying experimental operations and their parameters for laboratory automation.
- <a id="resource-labop"></a>[LabOP](https://bioprotocols.github.io/labop/) - Laboratory Open Protocol language for representing protocol primitives, control flow, and protocol execution. 🛠️ `Tool`
- <a id="resource-sila-2"></a>[SiLA 2](https://sila-standard.com/) - Communication standard for integrating laboratory instruments, services, and automation software.
- <a id="resource-xdl"></a>[XDL](https://pubmed.ncbi.nlm.nih.gov/33004517/) - Chemical Description Language for representing synthesis procedures in a form that supports automated execution.

<a id="computational-workflows"></a>

### Computational Workflows

Describe and run scientific analyses and simulations.

- <a id="resource-aiida"></a>[AiiDA](https://www.aiida.net/) - Workflow infrastructure for automated computational science with persistent data provenance. 🛠️ `Tool`
- <a id="resource-common-workflow-language"></a>[Common Workflow Language (CWL)](https://www.commonwl.org/specification/) - Open specifications for describing command-line tools and portable computational workflows. 🧩 `Specification`
- <a id="resource-dockstore"></a>[Dockstore](https://docs.dockstore.org/en/stable/dictionary.html) - Registry of computational tools and workflows with descriptor files and a GA4GH Tool Registry Service interface. 🗂️ `Registry`
- <a id="resource-reana"></a>[REANA](https://www.reana.io/) - Platform for running reproducible, containerized scientific analysis workflows. 🖥️ `Platform`
- <a id="resource-sed-ml"></a>[SED-ML](https://sed-ml.org/) - Simulation Experiment Description Markup Language for specifying model simulations, analyses, and outputs. 🧩 `Specification`

<a id="laboratory-records-and-protocol-sharing"></a>

### 📝 Laboratory Records and Protocol Sharing

Record experiments and publish reusable procedural descriptions.

- <a id="resource-chemotion"></a>[Chemotion](https://chemotion.net/) - Electronic laboratory notebook and repository platform for recording, managing, and sharing chemical experiments and analytical data. 🖥️ `Platform`
- <a id="resource-experiment-factory-library"></a>[Experiment Factory Library](https://github.com/expfactory/experiments) - Reusable behavioral experiments with JSON configuration files, a machine-readable library manifest, and standardized result conventions. 🛠️ `Tool`
- <a id="resource-protocolsio"></a>[protocols.io](https://www.protocols.io/) - Platform for publishing, versioning, and sharing step-by-step research protocols. 🖥️ `Platform`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="research-software-methods-and-interfaces"></a>

## Research Software, Computational Methods, and Interfaces

Describe, discover, identify, and reuse computational research artifacts and reproducible execution environments.

**Jump to:** [Software metadata](#software-metadata) · [Execution APIs](#software-interfaces) · [Discovery](#software-discovery) · [Identity & preservation](#software-preservation) · [Reproducible environments](#reproducible-environments)

<a id="software-metadata"></a>

### 🧩 Software Metadata and Interface Models

- <a id="resource-biotoolsschema"></a>[biotoolsSchema](https://biotoolsschema.readthedocs.io/en/latest/) - Schema for describing bioinformatics software, including functions, data formats, access, publications, and credits.
- <a id="resource-citation-file-format"></a>[Citation File Format (CFF)](https://citation-file-format.github.io/) - YAML citation metadata for software and datasets, with a JSON Schema and support in repository services.
- <a id="resource-codemeta"></a>[CodeMeta](https://codemeta.github.io/) - JSON-LD software metadata vocabulary and crosswalks connecting repository, archive, and citation descriptions. 🕸️ `Vocabulary`
- <a id="resource-datadesc"></a>[DataDesc](https://datadesc.org/about) - Schema and tools for describing research-software interface inputs, outputs, structures, formats, and value ranges. 🛠️ `Tool`
- <a id="resource-mlflow-tracking"></a>[MLflow Tracking](https://mlflow.org/docs/latest/tracking/) - Experiment-run tracking with structured parameters, metrics, tags, and artifact references exposed through a documented REST API. 🛠️ `Tool`

<a id="software-interfaces"></a>

### 🧩 Interoperable Execution APIs

- <a id="resource-ga4gh-apis"></a>[GA4GH execution and registry APIs](https://www.ga4gh.org/product/tool-registry-service-trs/) - Interoperable APIs for tool discovery (TRS), workflow execution (WES), task execution (TES), and data retrieval (DRS).

<a id="software-discovery"></a>

### 🔎 Software and Method Discovery

- <a id="resource-bio-tools"></a>[bio.tools](https://bio.tools/) - Life-science software registry with structured descriptions of operations, inputs, outputs, and EDAM annotations. 🗂️ `Registry`
- <a id="resource-gesis-methods-hub"></a>[GESIS Methods Hub](https://methodshub.gesis.org/about/) - Curated computational social-science methods with open code, reproducible workflows, and interactive execution environments. 🗂️ `Registry` 🛠️ `Tool`
- <a id="resource-openml"></a>[OpenML](https://www.openml.org/) - Structured machine-learning datasets, tasks, flows, and experimental runs accessible through APIs for reproducible comparison. 🗂️ `Registry` 📦 `Dataset`
- <a id="resource-research-software-directory"></a>[Research Software Directory](https://research-software.dev/) - Software metadata and research-output links for discovery, citation, and reuse, with openly shared metadata. 🗂️ `Registry`
- <a id="resource-softwarekg"></a>[SoftwareKG](https://data.gesis.org/softwarekg/) - Software-mention graphs from social-science and PubMed Central papers, including contextual software metadata extracted from literature. 🌐 `Knowledge graph`
- <a id="resource-somef"></a>[SOMEF](https://github.com/KnowledgeCaptureAndDiscovery/somef) - Extracts research-software metadata from documentation into structured JSON and CodeMeta-compatible outputs for discovery and knowledge-graph construction. 🛠️ `Tool`
- <a id="resource-workflowhub"></a>[WorkflowHub](https://workflowhub.org/) - Workflow registry using RO-Crate, Bioschemas, and TRS interfaces for interoperable workflow discovery and reuse. 🗂️ `Registry`

<a id="software-preservation"></a>

### 🔗 Software Identity and Preservation

- <a id="resource-rrid"></a>[Research Resource Identifiers (RRID)](https://scicrunch.org/resources) - Persistent identifiers for research resources such as software, antibodies, and instruments, with resolver metadata in JSON and XML. 🗂️ `Registry`
- <a id="resource-software-heritage"></a>[Software Heritage](https://www.softwareheritage.org/) - Source-code archive and retrieval infrastructure preserving research software histories; archived objects can be referenced with SWHIDs. 🗄️ `Repository`
- <a id="resource-swhid"></a>[SWHID](https://www.swhid.org/) - Intrinsic identifiers for software source objects, with optional contextual qualifiers for precise provenance and citation. 🧩 `Specification`

<a id="reproducible-environments"></a>

### 🛠️ Reproducible Execution Environments

- <a id="resource-binder"></a>[Binder](https://mybinder.readthedocs.io/en/latest/) - Builds executable research environments from repository configuration files for interactive reuse.
- <a id="resource-guix-hpc"></a>[Guix-HPC](https://hpc.guix.info/) - Guix-based reproducible software deployment for scientific computing, using declarative environments and pinned channel revisions.
- <a id="resource-reprozip"></a>[ReproZip](https://reprozip.readthedocs.io/en/latest/) - Captures dependencies and execution configuration to package computational experiments for reuse on other systems.

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="provenance-and-research-objects"></a>

## Provenance and Research Objects

Record how results were produced and package the artifacts needed to understand or reproduce them.

- <a id="resource-biocompute-objects"></a>[BioCompute Objects](https://docs.biocomputeobject.org/) - Structured computational-analysis records for execution, parameters, inputs, outputs, and provenance; formalized in [IEEE 2791-2020](https://standards.ieee.org/ieee/2791/7337/), whose full text requires purchase or subscription. 🧩 `Specification`
- <a id="resource-cern-analysis-preservation"></a>[CERN Analysis Preservation](https://cernanalysispreservation.readthedocs.io/en/latest/) - Platform for preserving particle physics analyses with their documentation, software, datasets, and workflows. 🖥️ `Platform`
- <a id="resource-combine-archive"></a>[COMBINE Archive](https://co.mbine.org/standards/) - Archive format for bundling computational biology models, simulation descriptions, and associated metadata. 🧩 `Specification`
- <a id="resource-nanopublications"></a>[Nanopublications](https://nanopub.net/) - Small, identifiable knowledge publications that package assertions with provenance and publication information. 🧩 `Specification`
- <a id="resource-opmw"></a>[Open Provenance Model for Workflows (OPMW)](https://www.opmw.org/) - Ontology for abstract scientific workflow templates and execution traces, extending Open Provenance Model and PROV concepts. 🕸️ `Vocabulary`
- <a id="resource-p-plan"></a>[P-Plan](https://www.opmw.org/model/p-plan/) - PROV extension linking planned steps and variables to the activities and entities recorded during execution. 🕸️ `Vocabulary`
- <a id="resource-prov-o"></a>[PROV-O](https://www.w3.org/TR/prov-o/) - W3C ontology for expressing provenance through entities, activities, agents, and their relationships. 🕸️ `Vocabulary`
- <a id="resource-ro-crate"></a>[RO-Crate](https://www.researchobject.org/ro-crate/) - Lightweight packaging of research data, software, and contextual metadata using JSON-LD. 🧩 `Specification`
- <a id="resource-workflow-run-ro-crate"></a>[Workflow Run RO-Crate](https://www.researchobject.org/workflow-run-crate/) - RO-Crate profiles for describing workflow execution and linking inputs, outputs, tools, and provenance. 🧩 `Specification`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="data-discovery-and-citation"></a>

## Data Discovery and Citation

Describe research outputs so that people and services can find, interpret, and cite them.

- <a id="resource-bioschemas"></a>[Bioschemas](https://bioschemas.org/) - Schema.org profiles and types for making life science resources discoverable through structured web metadata. 🧩 `Specification` 🕸️ `Vocabulary`
- <a id="resource-cessda-data-catalogue"></a>[CESSDA Data Catalogue](https://datacatalogue.cessda.eu/documentation/) - European social-science study metadata with REST and OAI-PMH interfaces; catalogue access does not imply access to the underlying microdata. 🗂️ `Registry`
- <a id="resource-croissant"></a>[Croissant](https://mlcommons.org/working-groups/data/croissant/) - Machine-readable dataset descriptions for machine learning, including data resources, structure, and semantics. 🧩 `Specification`
- <a id="resource-data-tag-suite"></a>[Data Tag Suite (DATS)](https://doi.org/10.1038/sdata.2017.59) - DATS metadata model for describing datasets to support discovery across disciplines. 🧩 `Specification`
- <a id="resource-datacite-metadata-schema"></a>[DataCite Metadata Schema](https://schema.datacite.org/) - Metadata for identifying, citing, and connecting research outputs through persistent identifiers. 🧩 `Specification`
- <a id="resource-dcat"></a>[DCAT](https://www.w3.org/TR/vocab-dcat-3/) - W3C vocabulary for describing data catalogs, datasets, distributions, and data services. 🕸️ `Vocabulary`
- <a id="resource-dublin-core-terms"></a>[Dublin Core Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) - General-purpose terms for resource description, including creators, subjects, rights, and relationships. 🕸️ `Vocabulary`
- <a id="resource-earthchem"></a>[EarthChem](https://www.earthchem.org/) - Geochemical data infrastructure with data submission templates, vocabularies, and repository services. 🛠️ `Tool`
- <a id="resource-icpsr-metadata-exports"></a>[ICPSR Metadata Exports](https://www.icpsr.umich.edu/sites/icpsr/about/repository-operations/accessing-metadata) - Study-level DDI Codebook and Dublin Core metadata exports from a social-science archive; older harvesting endpoints have been retired. 🛠️ `Tool`
- <a id="resource-nfdi4earth-knowledge-hub"></a>[NFDI4Earth Knowledge Hub](https://knowledgehub.nfdi4earth.de/) - Earth-system research-resource metadata represented in RDF, with harvesting pipelines, an ontology, and a documented SPARQL interface. 🌐 `Knowledge graph`
- <a id="resource-psycharchives"></a>[PsychArchives](https://www.psycharchives.org/en/about) - Psychology repository linking research-object types with structured metadata; individual objects can carry access restrictions. 🗄️ `Repository`
- <a id="resource-schemaorg"></a>[Schema.org](https://schema.org/) - Shared web vocabulary with terms for datasets, research resources, actions, and measurements. 🕸️ `Vocabulary`
- <a id="resource-science-on-schemaorg-soso"></a>[Science-on-Schema.org (SOSO)](https://github.com/ESIPFed/science-on-schema.org) - Community guidelines for describing scientific datasets and repositories using Schema.org. 🧩 `Specification`

<a id="scholarly-graphs-and-artifact-links"></a>

### 🌐 Scholarly Graphs and Research Artifact Links

Find metadata linking publications, people, organizations, datasets, software, and funding.

- <a id="resource-aminer-citation-networks"></a>[AMiner Citation Networks](https://www.aminer.cn/aboutus/en-US/articles/655db2202ab17a072284bc0c) - Versioned ACM and DBLP citation datasets with structured publication, author, venue, and reference records; fields vary by release. 📦 `Dataset`
- <a id="resource-datacite-pid-graph"></a>[DataCite PID Graph](https://support.datacite.org/docs/datacite-graphql-api-guide) - GraphQL access to relationships among research outputs, people, organizations, and funding through persistent identifiers.
- <a id="resource-inspire-hep-api"></a>[INSPIRE-HEP API](https://github.com/inspirehep/rest-api-doc) - JSON search and record APIs for high-energy-physics literature and researchers, with documented metadata schemas and citation fields. 🧩 `Specification`
- <a id="resource-openaire-graph"></a>[OpenAIRE Graph](https://graph.openaire.eu/docs/) - Scholarly graph linking research products, organizations, projects, people, and data sources, with APIs and bulk data.
- <a id="resource-openalex"></a>[OpenAlex](https://help.openalex.org/api/) - Connected scholarly metadata for works, authors, sources, institutions, and topics through a REST API and data releases.
- <a id="resource-opencitations"></a>[OpenCitations](https://opencitations.net/) - Open bibliographic and citation data represented with Semantic Web models and exposed through APIs and downloads.
- <a id="resource-orcid"></a>[ORCID](https://info.orcid.org/what-is-orcid/services/public-api/) - Researcher identifiers and public record APIs linking people to affiliations, works, and other research activities. 🗂️ `Registry`
- <a id="resource-psychporta"></a>[PsychPorta](https://psychporta.org/) - Psychology graph-backed search integrating PSYNDEX literature and test references, researcher profiles, and PsychArchives research objects.
- <a id="resource-pubmed-knowledge-graph-2-0"></a>[PubMed Knowledge Graph 2.0](https://pmc.ncbi.nlm.nih.gov/articles/PMC12174349/) - Linked biomedical publication, patent, and clinical-trial metadata enriched with entity annotations and relationships.
- <a id="resource-research-organization-registry"></a>[Research Organization Registry (ROR)](https://ror.readme.io/docs/rest-api) - Open organization identifiers and structured affiliation metadata through a REST API and versioned data releases. 🗂️ `Registry`
- <a id="resource-scholarlydata"></a>[ScholarlyData](https://www.scholarlydata.org/) - Conference, event, and participant metadata using a conference ontology, with RDF dumps, alignments, and SPARQL access.
- <a id="resource-scholia"></a>[Scholia](https://scholia.toolforge.org/) - SPARQL-based scholarly profiles and topic views over Wikidata; an interface to Wikidata rather than a separate source graph. 🛠️ `Tool`
- <a id="resource-scholix-scholexplorer"></a>[Scholix / ScholeXplorer](https://scholexplorer.openaire.eu/) - Scholix-format links between literature and research data, aggregated for programmatic discovery of related artifacts. 🧩 `Specification`
- <a id="resource-scix-ads"></a>[Science Explorer (SciX/ADS)](https://ui.adsabs.harvard.edu/blog/scix-launch) - Scientific literature discovery extending ADS into NASA science domains, with citation and artifact metadata APIs; API access requires a registered token. 🖥️ `Platform`
- <a id="resource-skg-if"></a>[Scientific Knowledge Graphs Interoperability Framework (SKG-IF)](https://skg-if.github.io/) - Shared scholarly-graph data model, JSON-LD context, examples, and API specifications; extensions have separate development status. 🧩 `Specification`
- <a id="resource-semantic-scholar-academic-graph"></a>[Semantic Scholar Academic Graph](https://api.semanticscholar.org/api-docs) - Paper, author, citation, and reference records through a documented graph API and dataset releases; access limits apply.
- <a id="resource-semopenalex"></a>[SemOpenAlex](https://github.com/metaphacts/semopenalex) - RDF representation of OpenAlex scholarly metadata, with snapshot-to-TriG conversion scripts for regenerating the graph.

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="schema-authoring-and-validation"></a>

## Schema Authoring and Validation

Create models and templates, extract structured descriptions, and check records against machine-enforceable constraints.

- <a id="resource-cedar"></a>[CEDAR](https://metadatacenter.org/) - Platform for designing ontology-linked metadata templates and collecting structured research metadata. 🖥️ `Platform`
- <a id="resource-fuji"></a>[F-UJI](https://github.com/pangaea-data-publisher/fuji) - Automated FAIR-data assessment with a documented API and structured results; assesses FAIR indicators rather than scientific validity. 🛠️ `Tool`
- <a id="resource-fair-evaluator"></a>[FAIR Evaluator](https://github.com/FAIRMetrics/Metrics/tree/master/MetricsEvaluatorCode) - Reference implementation of machine-readable FAIR maturity-indicator tests and evaluation; inspect component deprecations before reuse. 🛠️ `Tool`
- <a id="resource-json-schema"></a>[JSON Schema](https://json-schema.org/) - Vocabulary for describing JSON data structures and validating types, required properties, and other constraints. 🧩 `Specification`
- <a id="resource-json-ld"></a>[JSON-LD](https://www.w3.org/TR/json-ld11/) - JSON-based format for expressing linked data and connecting data fields to shared identifiers. 🧩 `Specification`
- <a id="resource-linkml"></a>[LinkML](https://linkml.io/linkml/) - Modeling framework for defining schemas in YAML and generating validation, documentation, and exchange artifacts. 🧩 `Specification` 🛠️ `Tool`
- <a id="resource-nist-materials-data-curation-system"></a>[NIST Materials Data Curation System (MDCS)](https://www.nist.gov/programs-projects/materials-data-curation-system) - Schema-driven platform for collecting, searching, and sharing structured materials data. 🖥️ `Platform`
- <a id="resource-ontogen"></a>[OntoGen](https://github.com/schwallergroup/ontorag/tree/main/src/OntoGen) - Scientific-literature term, definition, and relationship extraction with taxonomy generation; generated structures require expert review. 🛠️ `Tool`
- <a id="resource-orkg-templates"></a>[ORKG Templates](https://orkg.org/) - Reusable data-capture templates for structuring research descriptions in the [ORKG](#resource-orkg) platform. 🧩 `Specification`
- <a id="resource-pyshacl"></a>[pySHACL](https://github.com/RDFLib/pySHACL) - Python implementation for validating RDF data graphs against SHACL shapes. 🛠️ `Tool`
- <a id="resource-schemaminer"></a>[SchemaMiner](https://github.com/sciknoworg/schema-miner) - Scientific schema mining from literature with iterative refinement and human review. 🛠️ `Tool`
- <a id="resource-shacl"></a>[SHACL](https://www.w3.org/TR/shacl/) - W3C language for defining and validating constraints over RDF graphs. 🧩 `Specification`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="research-planning-and-data-management"></a>

## Research Planning and Machine-Actionable Data Management

Record study intentions and exchange data-management plans using structured templates, models, and services.

- <a id="resource-common-madmp-api"></a>[Common API for machine-actionable DMPs](https://rda-dmp-common.github.io/common-madmp-api/) - API specification for exchanging machine-actionable data management plans using the RDA DMP Common Standard. 🧩 `Specification`
- <a id="resource-data-stewardship-wizard"></a>[Data Stewardship Wizard](https://ds-wizard.org/) - Collaborative data-management planning platform with reusable knowledge models, questionnaires, templates, and machine-actionable exports. 🖥️ `Platform`
- <a id="resource-dmponline"></a>[DMPonline](https://dmponline.dcc.ac.uk/) - DCC data-management planning service built on DMP Roadmap, with documented authenticated APIs for exchanging structured plans. 🖥️ `Platform`
- <a id="resource-dmptool"></a>[DMPTool](https://github.com/CDLUC3/dmptool) - Research data-management planning application with structured plan exports and documented RDA Common Standard API integration; programmatic access requires authorization. 🖥️ `Platform`
- <a id="resource-gsbpm"></a>[Generic Statistical Business Process Model (GSBPM)](https://unece.org/statistics/gsbpm-v5.2) - Reference framework for describing statistical production activities and their relationships; supports process documentation rather than workflow execution. 📋 `Guideline`
- <a id="resource-osf-registrations"></a>[OSF Registrations](https://help.osf.io/article/330-registrations) - Registration platform for sharing research plans through structured questionnaires and API records. 🖥️ `Platform`
- <a id="resource-prp-quant"></a>[Psychological Research Preregistration–Quantitative (PRP-QUANT)](https://www.apa.org/pubs/journals/resources/preregistration) - Jointly developed preregistration template for quantitative psychology, with downloadable structured planning prompts; does not execute or validate a study. 📋 `Guideline`
- <a id="resource-rda-dmp-common-standard"></a>[RDA DMP Common Standard](https://rda-dmp-common.github.io/RDA-DMP-Common-Standard/) - Metadata application profile, JSON Schema, and examples for exchanging machine-actionable data management plans. 🧩 `Specification`

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="registries-and-community-resources"></a>
<a id="standards-registries-and-communities"></a>

## Standards Registries and Communities

Find established resources and the communities developing or coordinating them.

**Jump to:** [Registries & portals](#registries-and-ontology-portals) · [Communities](#disciplinary-communities)

<a id="registries-and-ontology-portals"></a>

### 🗂️ Registries and Ontology Portals

- <a id="resource-agroportal"></a>[AgroPortal](https://agroportal.eu/) - Portal for agricultural ontologies and vocabularies, with term search, mappings, and programmatic access.
- <a id="resource-cessda-vocabulary-service"></a>[CESSDA Vocabulary Service](https://vocabularies.cessda.eu/) - Multilingual controlled-vocabulary service with SKOS downloads and REST APIs, including DDI vocabularies.
- <a id="resource-dcmi-metadata-standards-index"></a>[DCMI Metadata Standards Index](https://msi.dublincore.org/) - Index of metadata standards and related specifications for discovering reusable description approaches.
- <a id="resource-fairsharing"></a>[FAIRsharing](https://fairsharing.org/) - Registry connecting data and metadata standards with databases, policies, and research communities.
- <a id="resource-kg-registry"></a>[KG-Registry](https://kghub.org/kg-registry/) - Machine-readable catalog of knowledge graphs, component datasets, schemas, access routes, and activity status.
- <a id="resource-matportal"></a>[MatPortal](https://matportal.org/) - Portal for finding and exploring ontologies relevant to materials science.
- <a id="resource-obo-foundry"></a>[OBO Foundry](https://obofoundry.org/) - Coordinated collection of interoperable ontologies for biological and biomedical research.
- <a id="resource-rda-metadata-standards-catalog"></a>[RDA Metadata Standards Catalog](https://rdamsc.bath.ac.uk/) - Catalog of disciplinary metadata standards and the tools and organizations supporting them.
- <a id="resource-zpid-vocabularies"></a>[ZPID Vocabularies](https://vocabs.leibniz-psychology.org/) - Psychology vocabulary portal for controlled terminology, with SKOS-based browsing and programmatic interfaces.

<a id="disciplinary-communities"></a>

### 👥 Disciplinary Communities

- <a id="resource-nfdi-matwerk"></a>[NFDI-MatWerk](https://nfdi-matwerk.de/) - Research data infrastructure community for materials science and engineering.
- <a id="resource-nfdi4cat"></a>[NFDI4Cat](https://github.com/nfdi4cat) - Catalysis research data community developing infrastructure, standards, and interoperable data practices.
- <a id="resource-nfdi4chem"></a>[NFDI4Chem](https://www.nfdi4chem.de/) - Chemistry research data initiative providing standards guidance, tools, and infrastructure for FAIR data.
- <a id="resource-nfdi4ing"></a>[NFDI4Ing](https://nfdi4ing.de/) - Engineering research data community developing services, metadata approaches, and data management guidance.

[↑ Navigation](#contents) · [Domain guide](#browse-by-domain) · [A–Z index](#a-z-index)

<a id="contributing"></a>

## 🤝 Contributing

See the [contributing guide](CONTRIBUTING.md) for selection criteria, entry style, evidence requirements, and validation commands. Suggest a resource or correction through an [issue](https://github.com/scischema/awesome-machine-actionable-science/issues) or [pull request](https://github.com/scischema/awesome-machine-actionable-science/pulls).

<a id="license"></a>

## ⚖️ License

This list is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/); see the [LICENSE](LICENSE) file. Linked resources retain their own licenses and access conditions.

<a id="acknowledgements"></a>

## Acknowledgements

Maintained by the [SciSchema community](https://github.com/scischema). Initial organization and editing were assisted by [OpenAI Codex](https://openai.com/codex/); scientific corrections and community contributions are welcome.
