# Search and verification log

Curation date: **6 December 2026**. The first expansion used the 97-resource baseline at `423c2fa`; this follow-up used the 197-resource README at `709ac21`. Primary-source evidence for included entries is retained in `resource-audit.csv`. The current list contains 263 canonical resources.

## Method

1. Inspect actual entries, identities, explicit anchors, and the evidence register.
2. Use the supplied catalog, independent topic queries, standards registries, original papers, and selective citation chains for discovery. A survey mention alone does not establish a reusable artifact.
3. Follow candidates to author-maintained repositories, official specifications, institutional deposits, or documented interfaces. Check record examples, fields, distributions, and access conditions where available.
4. Distinguish scientific findings from publication metadata, vocabularies from host registries, conceptual models from executable validators, and proposed capabilities from implemented features.
5. Date and qualify legacy releases, closed projects, samples, beta interfaces, authentication, and licensing restrictions. A failed fetch is not proof that no resource exists.
6. Apply structure/link checks separately from editorial capability review. No accounts were created, access barriers bypassed, or authenticated APIs exercised.

The follow-up assessed all 67 prior lead rows, narrowing open-ended family leads to representative named artifacts. It was not an exhaustive census of every consortium output, language, citation network, or subfield. Candidate rejection notes are private and uncommitted; the public register documents included resources.

## Discovery and primary follow-up

| Area | Primary evidence used for included resources |
| --- | --- |
| Biomedical graphs | NLM SemMedDB final-release page, authors' GNBR deposit, SPOKE graph/access documentation |
| Materials and reactions | MekG CaltechDATA deposit, MultiCat-KG sample/code, MolKG data documentation, authors' solution and solid-state synthesis repositories, MatLitRecon records |
| Scholarly graphs and APIs | SemOpenAlex scripts, ScholarlyData dumps, AMiner release/record fields, Research Graph metamodel and closure notice, INSPIRE REST docs, SciX launch and ADS API |
| Surveys and statistics | CESSDA Variables-Relations SKOS, CMM deposit, EQB, catalogue API docs, GSIM 2.0 UML/glossary, GSBPM 5.2 reference model, ICPSR current exports/retirement notices, ESS beta API |
| Psychology and neuroimaging | ZPID current products/portal, metaBUS ontology, BrainMap account and coded-metadata docs, NeuroVault, current Neurostore/Compose source, NIMADS, APA/PsychArchives PRP-QUANT template |
| Software and workflows | SOMEF, ML-Schema, canonical MEX repository, OntoDM-core OWL, MLflow REST fields, RRID resolver formats, SWO, Dockstore TRS, Guix-HPC, Experiment Factory manifest/configs |
| Claims, publishing and provenance | Archived SWAN OWL, IAO, BEL, P-Plan, OPMW, RASH and NISO CRediT |
| Planning and FAIR assessment | DCC/CDL documentation, RDA Common maDMP API and SKG-IF artifacts, F-UJI API/source and FAIR Evaluator component deprecation notes |
| Mathematics | OMDoc schemas/examples, Mizar library/system distinctions, MathHub legacy layout plus current FLAMS source, MaRDI structured mathematical graph |
| Ecology and humanities | ETS CSV/OWL, EFI forecast formats/EML validator, CRMsoc model definitions, LiLa SPARQL, AO-Cat release |
| NFDI artifacts | NFDI4Health schema/FHIR profiles, NFDI4Earth RDF metadata hub, MaRDI graph; existing CoreMeta4Cat/Reac4Cat entries retained |

The first expansion also inspected official artifacts for CFF, CodeMeta, CMDI, SciER, SciFact, ITO, Hetionet, SDMX, UniProt RDF, Micropublications, OpenAIRE/Semantic Scholar, IIIF and Web Annotation. That work established 100 additions, retained all original resources, and clarified DDI, ORKG Templates and PMDco.

## Representative targeted queries

These are actual follow-up queries submitted in this review, not a claim of exhaustive coverage. Multi-query responses can have uneven coverage; missing results were not treated as negative evidence.

| Query / route | Purpose |
| --- | --- |
| `site github.com EcologicalTraitData ETS standard` | Locate term definitions and OWL release |
| `site github.com eco4cast forecast standards metadata schema` | Resolve forecasting to a concrete output/metadata standard |
| `site cidoc-crm.org crmsoc ontology` | Establish model identity, scope and definitions |
| `site lila-erc.eu knowledge base SPARQL` | Verify a linguistic graph and access mechanism |
| `site ariadne-infrastructure.eu AO-Cat ontology RDF` | Follow archaeological ontology artifacts |
| `site cdisc.org USDM JSON schema github` | Locate released study-definition model/API specification |
| `site nfdi4health.de metadata schema github` | Follow health model to machine-readable schema |
| `site nfdi4earth.de knowledge hub API` | Establish RDF resource-metadata scope |
| `site portal.mardi4nfdi.de SPARQL knowledge graph` | Check mathematical graph scope and interface docs |
| `site docs.dockstore.org TRS API workflows` | Distinguish registry descriptors from execution services |
| `site leibniz-psychology.org PsychPorta 2026 portal` | Check current portal against earlier plans |
| `site brainmap.org sleuth terms use database` | Verify coded study metadata access and account requirements |
| `site dmptool.org API machine actionable RDA JSON` | Find structured DMP interchange documentation |
| `site dmponline.dcc.ac.uk help_reference_api_v1` | Follow DCC-authorized API documentation |
| `MathHub FLAMS github KWARC formal libraries` | Resolve current implementation and legacy docs |

## Direct machine-readable checks

All checks below used public, read-only requests on the curation date without credentials. Software installation, extraction-pipeline execution, and graph-accuracy benchmarks were outside scope.

| Artifact / interface | Observation |
| --- | --- |
| [NFDI4Health JSON Schema](https://health-study-hub.de/api/MDS_latest_full.json) | HTTP 200; JSON with `$schema`, `$defs`, `allOf` |
| [Experiment Factory manifest](https://expfactory.github.io/experiments/library.json) | HTTP 200; experiment-record list |
| [RRID resolver](https://scicrunch.org/resolver/RRID:AB_90755.json) | HTTP 200; JSON resolver/hits structures |
| [Dockstore TRS](https://dockstore.org/api/ga4gh/trs/v2/tools?limit=1) | HTTP 200; parsed tool-record list |
| [NeuroVault collections](https://neurovault.org/api/collections/?limit=1) | HTTP 200; count/pagination/results structure |
| [NIMADS definitions](https://github.com/neurostuff/NIMADS/tree/main/nimads) | Public directory lists analysis/annotation YAML definitions |
| [OMDoc schemas](https://github.com/OMDoc/OMDoc/tree/master/schema) | Public directory lists DTD, compact Relax NG and Relax NG distributions |
| [Common maDMP API](https://github.com/RDA-DMP-Common/common-madmp-api) | Source repository/rendered specification identified; not a deployed planning-service test |
| [USDM API](https://github.com/cdisc-org/DDF-RA/blob/main/Deliverables/API/USDM_API.yaml) | OpenAPI 3.1 with versioned study-definition routes and referenced schemas |
| [MEX repository](https://github.com/mexplatform/mex-vocabulary) | Earlier AKSW/SmartDataAnalytics names redirect to this canonical identity |
| [FLAMS repository](https://github.com/FlexiFormal/FLAMS) | Former KWARC/FLAMS redirects here; current MathHub page is a JavaScript dashboard |

## Editorial source and navigation review

The subsequent clarity/layout pass inspected the README structures of [Awesome Python](https://github.com/vinta/awesome-python), [Awesome-Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted), and the maintainer's oral-history and scientific-peer-review lists. Functional grouping, short category introductions, subsection links, and consistent resource descriptions informed the revision; the existing single-README catalog and stable resource anchors were preserved.

Primary project pages for integrated research environments, metadata authoring, data curation, preservation, and evidence synthesis supported the distinction between Platform, Repository, and Tool. These are editorial role clarifications, not new resource endorsements, new access tests, or changes to the earlier private lead decisions. Public artifact URLs are unchanged, so the existing link sweep remains applicable.

## Limits and maintenance

HTTP reachability, primary documentation, actual response structure, unrestricted licensing, scientific accuracy, and long-term maintenance are separate questions. Preserve access notes when shortening descriptions. A model can remain reusable after its original group or service closes. No claim is made that every linked hosted service was tested operationally.

The domain index supplies 17 starting-point rows with cross-disciplinary resources throughout. English-language discovery dominates; language balance and exhaustive discipline × resource-type coverage are not established. Review future additions for a distinct artifact and scientific role, preserving the one-description/one-A–Z-pointer organization.
