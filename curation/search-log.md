# Search and coverage log

Curation date: **6 December 2026**. Baseline: commit `423c2fa5f77e17871cbca779d275f73bdd7bc496`, 97 canonical README entries. Searches and primary-source reads were performed for this expansion, not inferred from the supplied seed catalog. A failed fetch, JavaScript shell, or search without an artifact is not evidence that a resource does not exist.

## Procedure

1. Recount the actual local README and compare it with the public repository. Inspect repository files and contribution text (there were no existing scripts, tests, or separate guidelines).
2. Use the seed catalog, independent topic queries, standards documentation, and registry links to find candidates. Read original publications and official project documentation; inspect machine-readable examples or API specifications where accessible.
3. Follow citations selectively: the scientific-KG survey catalog led to MatKG/MGED-KG and reaction-graph leads; the scholarly-KG review led to SciERC and contribution-graph work; the CoDa paper led to CAMA and other synthesis resources; primary SciER publication metadata led to the authors’ actual repository. This is a bounded citation-chain audit, not a systematic review with exhaustive forward-citation enumeration.
4. Perform a second pass for ambiguous names, less-covered disciplines, predecessor/successor relationships, and artifact availability. Keep unresolved leads in the audit instead of converting names into endorsements.
5. Separate editorial capability verification from automated HTTP reachability. Public documentation does not establish an unrestricted download license or a functioning hosted API. No accounts were created and no APIs requiring credentials were exercised.

## Discipline × resource-type coverage

**D** = official documentation/artifact or original publication inspected; **Q** = targeted query used (see query log); **—** = no dedicated pass for that cell. M = models/schemas; V = ontologies/vocabularies; G = populated graphs; Datasets = structured/annotated records; W = protocols/software/interfaces; P = planning/reporting. A mark records search activity, not completeness. Multi-domain resources do not imply that every specialist subfield was searched.

| Discipline | M | V | G | Datasets | W | P | Representative evidence / residual gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Biology | D | D | D | D | D | — | GO, UniProt RDF, Reactome, EDAM; SemMedDB/GNBR terms pending |
| Medicine | D | D | D | D | D | — | OMOP, SEPIO, PrimeKG, SciFact; clinical protocol extensions pending |
| Chemistry | D | D | D | Q | — | — | PubChemRDF, Reac4Cat; ambiguous synthesis-graph names remain |
| Materials | — | D | D | Q | — | — | BattINFO, MatKG, MGED-KG; synthesis record deposits pending |
| Physics | D | D | Q | — | — | — | SPASE, PhySci; INSPIRE API pending |
| Astronomy | D | D | Q | — | — | — | SPASE, UAT; ADS/SciX naming/access pending |
| Earth sciences | D | D | — | — | — | — | SPASE, CRMsci, ENVO; specialist geoscience outputs incomplete |
| Ecology | — | D | D | D | — | Q | ENVO, OpenBiodiv, TreatmentBank; forecast hypotheses/evidence maps pending |
| Agriculture | — | D | Q | — | — | — | AGROVOC, AgroPortal; non-English/Japanese vocabulary leads queried |
| Engineering | D | D | D | — | D | — | FMI, Modelica, OEO/OEKG, DataDesc |
| Mathematics | D | D | D | D | D | — | OpenMath, MathML, MMLKG, Mathlib; OMDoc fetch failed |
| Computer science | D | D | D | D | D | — | CS-KG, ITO, SciERC/SciER, CodeMeta |
| Psychology | D | D | D | D | D | D | CogPO, CoDa, CAMA, neuroimaging synthesis, OSF |
| Sociology | D | D | D | D | D | — | DDI, ELSST, GESIS KG, IPUMS, Methods Hub |
| Political science | D | D | D | D | — | — | Survey/harmonization resources; specialist political claims graphs remain a gap |
| Economics | D | D | — | D | — | — | SDMX, DDI, ELSST, IPUMS; specialist macro/micro models not exhaustively searched |
| Education | D | D | — | D | Q | — | QTI, ELSST, ZIS; educational hypothesis/construct models remain a gap |
| Humanities | D | D | Q | — | — | — | TEI, Linked Art, CIDOC CRM; populated content graphs pending |
| Archaeology | D | D | — | — | — | — | CRMsci/CRMinf and CRMbase; specialist excavation datasets pending |
| Linguistics | D | — | Q | — | — | — | CMDI/TEI; specific linguistic KGs remain pending |
| Interdisciplinary | D | D | D | D | D | D | RDA DMP, OSF, scholarly graphs, CFF, SWHID; planning and publishing models |

## Queries actually submitted

Each query below was submitted on 2026-12-06. Combined multi-query calls sometimes returned uneven coverage; those results were not treated as negative evidence. “Pass 2” denotes targeted follow-up/gap work, not a complete repetition of every cell.

| # | Pass | Query |
| --- | --- | --- |
| 1 | 1 | `/C/S/-/K/G/ /2/./0/ /M/a/t/K/G/ /M/G/E/D/-/K/G/ /d/a/t/a/s/e/t/ /S/c/i/e/n/t/i/f/i/c/ /D/a/t/a/` |
| 2 | 1 | `/s/i/t/e/./d/a/t/a/./g/e/s/i/s/./o/r/g/ /G/E/S/I/S/ /K/G/ /S/o/f/t/w/a/r/e/K/G/ /S/o/M/e/S/c/i/` |
| 3 | 1 | `/C/o/o/p/e/r/a/t/i/o/n/ /D/a/t/a/b/a/n/k/ /P/s/y/c/h/O/p/e/n/ /C/A/M/A/ /o/n/t/o/l/o/g/y/ /d/a/t/a/` |
| 4 | 1 | `/O/p/e/n/A/l/e/x/ /O/p/e/n/A/I/R/E/ /G/r/a/p/h/ /O/p/e/n/C/i/t/a/t/i/o/n/s/ /S/e/m/a/n/t/i/c/ /S/c/h/o/l/a/r/ /A/P/I/ /d/o/c/u/m/e/n/t/a/t/i/o/n/` |
| 5 | 1 | `/M/a/t/K/G/ /M/G/E/D/-/K/G/ /g/i/t/h/u/b/ /d/a/t/a/ /m/a/t/e/r/i/a/l/s/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/` |
| 6 | 1 | `/I/T/O/ /I/n/t/e/l/l/i/g/e/n/c/e/ /T/a/s/k/ /O/n/t/o/l/o/g/y/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/ /g/i/t/h/u/b/` |
| 7 | 1 | `/M/M/L/K/G/ /M/i/z/a/r/ /M/a/t/h/e/m/a/t/i/c/a/l/ /L/i/b/r/a/r/y/ /K/n/o/w/l/e/d/g/e/ /G/r/a/p/h/ /d/a/t/a/s/e/t/` |
| 8 | 1 | `/O/p/e/n/B/i/o/d/i/v/ /O/p/e/n/B/i/o/d/i/v/-/O/ /d/a/t/a/ /g/i/t/h/u/b/` |
| 9 | 1 | `/s/i/t/e/:/c/e/s/s/d/a/./e/u/ /E/L/S/S/T/ /v/o/c/a/b/u/l/a/r/y/ /s/e/r/v/i/c/e/ /m/e/t/a/d/a/t/a/ /m/o/d/e/l/ /D/D/I/` |
| 10 | 1 | `/s/i/t/e/:/s/d/m/x/./o/r/g/ /s/t/a/n/d/a/r/d/s/ /G/S/I/M/ /G/S/B/P/M/ /s/t/a/t/i/s/t/i/c/a/l/ /m/e/t/a/d/a/t/a/` |
| 11 | 1 | `/s/i/t/e/:/c/i/d/o/c/-/c/r/m/./o/r/g/ /C/R/M/s/c/i/ /C/R/M/i/n/f/ /C/R/M/s/o/c/` |
| 12 | 1 | `/s/i/t/e/:/c/l/a/r/i/n/./e/u/ /C/M/D/I/ /T/E/I/ /l/i/n/g/u/i/s/t/i/c/ /m/e/t/a/d/a/t/a/` |
| 13 | 1 | `/s/i/t/e/:/s/d/m/x/./o/r/g/ /S/D/M/X/ /s/t/a/n/d/a/r/d/s/ /3/./1/ /i/n/f/o/r/m/a/t/i/o/n/ /m/o/d/e/l/` |
| 14 | 1 | `/s/i/t/e/:/c/e/s/s/d/a/./e/u/ /V/o/c/a/b/u/l/a/r/y/ /S/e/r/v/i/c/e/ /M/e/t/a/d/a/t/a/ /M/o/d/e/l/` |
| 15 | 1 | `/s/i/t/e/:/d/a/t/a/d/e/s/c/./o/r/g/ /s/o/f/t/w/a/r/e/ /i/n/t/e/r/f/a/c/e/ /s/c/h/e/m/a/ /g/i/t/h/u/b/` |
| 16 | 1 | `/s/i/t/e/:/o/p/e/n/e/n/e/r/g/y/p/l/a/t/f/o/r/m/./o/r/g/ /o/n/t/o/l/o/g/y/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/ /O/E/O/ /O/E/K/G/` |
| 17 | 1 | `/s/i/t/e/:/d/a/t/a/d/e/s/c/./o/r/g/ /D/a/t/a/D/e/s/c/ /i/n/t/e/r/f/a/c/e/ /m/e/t/a/d/a/t/a/` |
| 18 | 1 | `/s/i/t/e/:/c/e/s/s/d/a/./e/u/ /"/V/o/c/a/b/u/l/a/r/y/ /S/e/r/v/i/c/e/"/ /A/P/I/` |
| 19 | 1 | `/s/i/t/e/:/c/o/o/p/e/r/a/t/i/o/n/d/a/t/a/b/a/n/k/./o/r/g/ /o/n/t/o/l/o/g/y/ /d/a/t/a/` |
| 20 | 1 | `/s/i/t/e/:/m/e/t/h/o/d/s/h/u/b/./g/e/s/i/s/./o/r/g/ /r/e/p/r/o/d/u/c/i/b/l/e/ /e/n/v/i/r/o/n/m/e/n/t/` |
| 21 | 1 | `/C/o/o/p/e/r/a/t/i/o/n/ /D/a/t/a/b/a/n/k/ /o/n/t/o/l/o/g/y/ /g/i/t/h/u/b/ /C/o/D/a/ /d/a/t/a/` |
| 22 | 1 | `/s/i/t/e/:/m/e/t/h/o/d/s/h/u/b/./g/e/s/i/s/./o/r/g/ /a/b/o/u/t/ /m/e/t/h/o/d/s/ /e/n/v/i/r/o/n/m/e/n/t/s/` |
| 23 | 1 | `/M/i/c/r/o/p/u/b/l/i/c/a/t/i/o/n/s/ /s/c/i/e/n/t/i/f/i/c/ /c/l/a/i/m/s/ /o/n/t/o/l/o/g/y/ /g/i/t/h/u/b/` |
| 24 | 1 | `/S/c/i/A/T/L/A/S/ /a/r/x/i/v/ /2/6/0/5/./2/2/8/7/8/` |
| 25 | 1 | `/s/i/t/e/:/m/e/t/h/o/d/s/h/u/b/./g/e/s/i/s/./o/r/g/ /"/A/b/o/u/t/"/` |
| 26 | 1 | `/s/i/t/e/:/g/e/n/e/o/n/t/o/l/o/g/y/./o/r/g/ /d/o/w/n/l/o/a/d/s/ /a/n/n/o/t/a/t/i/o/n/s/ /e/v/i/d/e/n/c/e/` |
| 27 | 1 | `/s/i/t/e/:/p/u/b/c/h/e/m/./n/c/b/i/./n/l/m/./n/i/h/./g/o/v/ /R/D/F/ /s/p/e/c/i/f/i/c/a/t/i/o/n/` |
| 28 | 1 | `/s/i/t/e/:/s/e/m/a/n/t/i/c/s/c/h/o/l/a/r/./o/r/g/ /"/A/c/a/d/e/m/i/c/ /G/r/a/p/h/"/ /A/P/I/` |
| 29 | 2 | `/C/a/t/K/G/ /C/h/e/m/S/y/n/K/G/ /E/l/e/m/K/G/ /M/o/l/K/G/ /R/e/a/c/4/C/a/t/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/` |
| 30 | 2 | `/m/a/c/h/i/n/e/ /a/c/t/i/o/n/a/b/l/e/ /r/e/s/e/a/r/c/h/ /m/e/t/a/d/a/t/a/ /J/a/p/a/n/ /I/n/d/i/a/ /B/r/a/z/i/l/ /a/g/r/i/c/u/l/t/u/r/e/ /o/n/t/o/l/o/g/y/ /A/g/r/o/P/o/r/t/a/l/ /A/G/R/O/V/O/C/` |
| 31 | 2 | `/p/o/l/i/t/i/c/a/l/ /s/c/i/e/n/c/e/ /e/c/o/n/o/m/i/c/s/ /I/P/U/M/S/ /h/a/r/m/o/n/i/z/e/d/ /v/a/r/i/a/b/l/e/s/ /G/S/I/M/ /s/t/a/t/i/s/t/i/c/a/l/ /m/e/t/a/d/a/t/a/` |
| 32 | 2 | `/e/d/u/c/a/t/i/o/n/ /r/e/s/e/a/r/c/h/ /a/s/s/e/s/s/m/e/n/t/ /Q/T/I/ /x/A/P/I/ /L/e/a/r/n/i/n/g/ /R/e/g/i/s/t/r/y/ /s/t/r/u/c/t/u/r/e/d/ /e/v/i/d/e/n/c/e/` |
| 33 | 2 | `/s/i/t/e/:/m/e/t/h/o/d/s/h/u/b/./g/e/s/i/s/./o/r/g/ /r/e/p/r/o/d/u/c/i/b/i/l/i/t/y/` |
| 34 | 2 | `/s/i/t/e/:/g/i/t/h/u/b/./c/o/m/ /R/e/a/c/4/C/a/t/ /C/h/e/m/S/y/n/K/G/ /C/a/t/K/G/ /E/l/e/m/K/G/ /M/o/l/K/G/` |
| 35 | 2 | `/s/i/t/e/:/p/m/c/./n/c/b/i/./n/l/m/./n/i/h/./g/o/v/ /P/M/C/9/3/6/1/2/7/1/ /s/c/h/o/l/a/r/l/y/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/s/` |
| 36 | 2 | `/s/i/t/e/:/d/o/i/./o/r/g/ /1/0/./1/1/4/5///3/7/0/1/7/1/6/./3/7/1/5/4/8/3/` |
| 37 | 2 | `/s/i/t/e/:/a/c/l/a/n/t/h/o/l/o/g/y/./o/r/g/ /S/c/i/E/R/C/ /s/c/i/e/n/t/i/f/i/c/ /e/n/t/i/t/i/e/s/ /r/e/l/a/t/i/o/n/s/ /c/o/r/e/f/e/r/e/n/c/e/ /d/a/t/a/s/e/t/` |
| 38 | 2 | `/s/i/t/e/:/n/a/t/u/r/e/./c/o/m/ /"/s/o/l/u/t/i/o/n/-/b/a/s/e/d/"/ /"/s/y/n/t/h/e/s/i/s/"/ /"/0/1/3/1/7/"/` |
| 39 | 2 | `/"/R/e/a/c/4/C/a/t/"/ /k/n/o/w/l/e/d/g/e/ /g/r/a/p/h/` |
| 40 | 2 | `/"/P/h/y/S/c/i/"/ /p/h/y/s/i/c/s/ /o/n/t/o/l/o/g/y/ /g/i/t/h/u/b/` |
| 41 | 2 | `/"/S/c/i/E/R/"/ /"/g/i/t/h/u/b/./c/o/m/"/ /Z/h/a/n/g/ /C/h/e/n/ /P/a/n/` |
| 42 | 2 | `/"/F/A/I/R/4/R/S/"/ /"/0/1/7/1/0/"/` |
| 43 | 2 | `/"/M/a/t/K/G/"/ /"/f/i/g/s/h/a/r/e/"/ /0/3/0/3/9/` |
| 44 | 2 | `/"/S/e/m/a/n/t/i/c/s/c/i/e/n/c/e/"/ /"/B/E/L/"/ /s/c/i/e/n/t/i/f/i/c/ /s/t/a/t/e/m/e/n/t/s/ /O/p/e/n/B/E/L/ /l/a/n/g/u/a/g/e/` |

## Discovery sources and primary follow-up

- [SciKGs survey companion](https://github.com/HICAI-ZJU/SciKGs): inspected for chemical-reaction and materials graph leads; a survey entry alone did not qualify a resource. Reac4Cat resolved to a primary OWL repository; CatKG/ChemSynKG/ElemKG/MolKG remain pending.
- [Scholarly knowledge graph review](https://pmc.ncbi.nlm.nih.gov/articles/PMC9361271/): inspected for distinctions between publication metadata and scientific content, and original SciERC/ORKG leads. Historical descriptions were rechecked rather than copied as current status.
- [Research information systems and KGs review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13180881/): discovery-level examination; no capabilities were accepted solely from this review.
- [KG-Registry](https://kghub.org/kg-registry/), [CESSDA tools](https://www.cessda.eu/Tools), [AgroPortal](https://agroportal.eu/), and the [NFDI4Cat ontology guide](https://nfdi4cat.github.io/RDM-Onboarding-Website/modules/06-ontologies/) supplied further leads. Existing FAIRsharing/OBO/MatPortal entries remain without duplication. This was not a full export/audit of every registry record or NFDI consortium.
- The supplied ACM provenance/assertion/evidence survey, 2026 academic-paper KG mapping review, and several synthesis papers remain follow-up sources; their complete references were not enumerated in this run.
- Chinese–English MGED-KG, multilingual ELSST/AGROVOC, and a Japanese agricultural interoperability query broadened language/geographic discovery. English queries and accessible web sources still dominate; regional and language balance is not established.

## Representative machine-readable mechanisms inspected

| Resource | Evidence examined | Scope of verification |
| --- | --- | --- |
| CFF | [JSON Schema](https://github.com/citation-file-format/citation-file-format/blob/main/schema.json) and official YAML example | Citation fields and version declaration; not an installation test |
| CodeMeta | [JSON-LD context](https://github.com/codemeta/codemeta/blob/master/codemeta.jsonld) | Software metadata vocabulary/context |
| CMDI | [XML record example](https://www.clarin.eu/content/faq-metadata-basics) | Header, resource proxies, profile-based description |
| SciER | [Authors’ repository](https://github.com/edzq/SciER) | Entity/relation types and example record structure |
| SciFact | [JSONL file documentation](https://github.com/allenai/scifact) | Claims, corpus, and gold-label availability distinction |
| ITO | [OWL/JSON distribution documentation](https://github.com/OpenBioLink/ITO) | JSON hierarchy export excludes bulk benchmark results |
| Hetionet | [Graph distribution documentation](https://github.com/hetio/hetionet) | JSON/Neo4j retain properties omitted in TSV/matrix variants |
| SDMX | [XML schema index](https://xml.sdmx.org/) | Versioned exchange schema families; no data conversion executed |
| UniProt RDF | [SPARQL examples](https://sparql.uniprot.org/) | Named graph/query conventions; no benchmark of endpoint operations |
| Micropublications | [OWL example](https://github.com/dbmi-pitt/DIKB-Micropublication/blob/master/data/mp_1.18.owl) | Claims/support predicates and provenance model |
| OpenAIRE / Semantic Scholar | Official graph API specifications linked in audit | Entity/relationship scope; credentials and rate-limit behavior not tested |
| IIIF / Web Annotation | Normative JSON-LD examples | Manifest and annotation body/target conventions |

The audit records source-backed names and scoped descriptions, with release/maintainer notes only when established. It does not certify every latest release, license, download, or running service. Retained baseline entries received reachability checks, not a fresh full feature review. Restricted/bot-blocked/JavaScript-only pages and network failures are explicitly retained in `link-check.csv`. The 67 pending leads are not 67 absent resources; several are families or research topics requiring narrower artifact identification.

## Link-repair follow-up

After the first HTTP pass, two additional pass-2 queries were submitted on 2026-12-06: `site:github.com materialdigital core-ontology PMDco` and `site:edamontology.org EDAM ontology page`. The official PMDco release repository and EDAM HTML landing were checked successfully; original failed/negotiated URLs remain in the raw link observations.
