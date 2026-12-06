# Expansion summary and maintenance notes

Prepared on **6 December 2026** on branch `expand-machine-actionable-landscape`, based on public commit `423c2fa5f77e17871cbca779d275f73bdd7bc496`. Following local review, the maintainer authorized a commit attributed to `Codex <codex@openai.com>` and publication to the repository. Consult Git history for the release commit.

## Counts and scope

| Measure | Before | After |
| --- | ---: | ---: |
| Canonical resource descriptions | 97 | 197 |
| Disciplinary starting-point rows | 10 | 17 |
| Start Here questions | 8 | 13 |
| Main resource themes | 8 | 12 |
| Resource-type legend entries | 6 | 8 |

All 97 baseline identities and all 130 explicit baseline anchors remain. License and acknowledgement text are unchanged. Additions are grouped by their principal function; domain pointers and aliases do not count as extra resources. The list is curated and extensible, not an exhaustive catalog or a ranking of competitors to SciSchema.org.

## Organization and substantive changes

- Added four main themes: scientific knowledge graphs/structured findings; scientific claims/evidence/semantic publishing; research software/methods/interfaces; and research planning/machine-actionable data management.
- Added scholarly graphs/artifact links under Data Discovery and Citation. Kept document-level metadata distinct from scientific claims and experimental findings.
- Added model subsections for engineering/simulation, mathematics, and humanities/linguistics. Preserved the original major sections, existing entry anchors, icon-based contents, and three closed dropdown indexes.
- Added Knowledge graph and Dataset types. Shared types remain implicit in clear headings; item tags distinguish additional roles and mixed resource types, with no more than two per entry.
- Extended the Start Here guide with graph discovery, reusable synthesis, claims/evidence, software, and planning questions. SciSchema.org remains alongside ISA in the record-structuring route and retains its explicit landscape description.
- Regenerated the A–Z index for all 197 canonical resources, with an additional aliases/components row. CS-KG absorbs the historical AI-KG name; SoftwareKG Social/PubMed and the GA4GH API family are grouped components, not separately counted entries.

Three baseline entries were updated: **DDI** now identifies Codebook/Lifecycle/CDI; **ORKG Templates** cross-references the distinct populated ORKG; **PMDco** now links to its official release repository because the original w3id redirect returned 404. Other baseline descriptions remain intact. EDAM’s added entry uses its explicit HTML landing page to avoid an HTTP 300 content-negotiation response.

## Audit decisions and limitations

| Decision | Rows | Meaning |
| --- | ---: | --- |
| existing | 94 | Baseline entry retained; reachability checked, without a new full feature review |
| update | 3 | Baseline entry clarified or landing link repaired |
| add | 100 | New scoped entry supported by primary documentation/publications |
| merge | 1 | AI-KG retained as a CS-KG alias, not a second canonical resource |
| pending | 67 | Unresolved leads, some of which are families/topics rather than individual resources |
| exclude | 2 | MAG without verified archival access, plus the generic out-of-scope resource class |

Candidate status is deliberately scoped. ITO’s JSON export omits bulk benchmark results; SciFact public test claims omit gold labels; SciAtlas requires a registered hosted-API token; IPUMS microdata require approval/terms. ML-Schema’s community group is closed and its reusable draft artifact remains pending. Software Heritage documentation encountered bot protection in web research; software identity and archival infrastructure are described separately. Primary documentation, research releases, live-service availability, and latest-version maintenance are not interchangeable evidence.

The 67 pending leads include chemical/synthesis graph name ambiguity; access/licensing questions for biomedical and scholarly graphs; specific survey/hypothesis/measurement artifacts; ecological forecasting and humanities content graphs; and additional NFDI outputs. The second pass is documented, but did not exhaust every resource-type cell, language, consortium, or citation network. See [search-log.md](search-log.md) and each audit rationale. A missing entry is not a claim that the resource does not exist.

## Validation and external links

`check_readme.py` verifies unique descriptions, names, anchors and canonical URLs; one canonical A–Z pointer per resource; valid tags; the displayed resource count; internal links; alphabetical entry blocks; balanced dropdowns; table columns; heading syntax and whitespace; and correspondence between the README and included audit records. It does not infer scientific equivalence from similar names or automatically approve additions.

The checks passed with **197 resources, 416 internal fragment links, and 17 domain rows**. Markdown was parsed with the installed `markdown-it-py` table support and locally rendered; the contents, Start Here table, new scientific-graph sections, and three closed dropdowns were inspected. Rendered DOM checks found 197 resource anchors and no unresolved fragment targets. This was a local preview, not a live GitHub rendering of unpublished changes.

External checks used one bounded, read-only GET per URL, six workers and a 15-second timeout; no credentials, TLS bypasses, CAPTCHA solving, or permission changes. The first pass checked 207 distinct URLs: 189 reachable, 4 JavaScript shells, 8 HTTP exceptions, 3 network exceptions, and 3 possible access/challenge responses. Two corrected links (PMDco and EDAM) were then successfully checked and appended, preserving the initial observations. Thus `link-check.csv` contains 209 observations for 209 URLs, including two superseded original links; 207 URLs remain in the final README: 191 reached successfully, 4 returned JavaScript shells, 6 returned HTTP exceptions, 3 had network exceptions, and 3 were conservatively flagged for manual review. Do not equate any HTTP 200 result with a working API or an unrestricted license.

Autoprotocol had an expired-certificate error; the MINSEQE and MGED-KG deposits timed out; several publisher/GESIS pages returned 403; and some sites returned JavaScript shells or possible bot checks. These entries were retained rather than deleted on a single reachability result. A simple `recaptcha` script reference can trigger a conservative possible-challenge flag; review it manually before calling a site blocked.

A deliberately broken internal-link negative control was correctly rejected by the checker. Focused Markdown style checks and `git -c core.whitespace=cr-at-eol diff --check` passed. The external Markdownlint CLI could not run because `npx` is unavailable; no package or environment was installed. Long tables and inline HTML follow the existing README format.

## Reproduce the checks

From the repository root, using Python 3.10 or later (standard library only):

```sh
python curation/check_readme.py
python curation/check_readme.py --links
git -c core.whitespace=cr-at-eol diff --check
git diff -- README.md curation/
```

The `--links` option rewrites the link report with the current README’s URLs; dated observations can change as services change. Inspect new failures instead of deleting entries automatically. `resource-audit.csv` is a UTF-8 curation register, not a formal feature matrix or machine-enforceability assessment. Keep canonical names/anchors synchronized when editing. Update the displayed count and A–Z table whenever adding a description; the checker fails on mismatches.

To preview locally, render the Markdown with a GitHub-compatible renderer supporting tables and inline HTML. No rendering dependency is needed for the reproducible structural checks. Repository line endings are preserved as CRLF for the existing README; the explicit Git whitespace option accepts CRLF as line endings.

## Files changed

- `README.md`: expanded curated list and navigation.
- `curation/resource-audit.csv`: evidence, decisions, aliases, release/status notes, and pending leads.
- `curation/search-log.md`: actual dated queries, coverage matrix, primary follow-up and gaps.
- `curation/link-check.csv`: reproducible HTTP observations, including exceptions.
- `curation/check_readme.py`: dependency-free structural/style checks and optional link probing.
- `curation/expansion-summary.md`: this report and execution instructions.

No SciSchema master schemas, corpus files, or manuscripts were edited. The expansion and supporting audit are packaged together in the release commit.

## Added resources (100 canonical entries)

- AgroPortal
- AGROVOC
- BattINFO
- Binder
- bio.tools
- biotoolsSchema
- CESSDA Vocabulary Service
- CIDOC CRM
- Citation File Format (CFF)
- CLARIN CMDI
- CodeMeta
- Cognitive Paradigm Ontology (CogPO)
- Cooperation Databank (CoDa)
- CRMinf
- CRMsci
- CS-KG
- Data Stewardship Wizard
- DataCite PID Graph
- DataDesc
- EDAM
- ELSST
- ENVO
- Evidence and Conclusion Ontology (ECO)
- FAIR4RS Principles
- Functional Mock-up Interface (FMI)
- GA4GH execution and registry APIs
- Gene Ontology and annotations
- GESIS KG
- GESIS Methods Hub
- Hetionet
- IIIF Presentation API
- INDRA CoGEx
- Intelligence Task Ontology and Knowledge Graph (ITO)
- IPUMS International
- JATS
- KG-Registry
- Linked Art
- Machine Learning Sailor Ontology (MLSO)
- Mathlib
- MathML
- MatKG
- MGED-KG
- Micropublications
- MISSY
- MMLKG
- Modelica
- Monarch Initiative
- NeuroQuery
- Neurosynth
- NiMARE
- OMOP Common Data Model
- Open Energy Knowledge Graph (OEKG)
- Open Energy Ontology (OEO)
- OpenAIRE Graph
- OpenAlex
- OpenBiodiv
- OpenCitations
- OpenMath
- OpenML
- ORCID
- ORKG
- OSF Registrations
- PhySci
- PrimeKG
- PsychArchives
- PsychOpen CAMA
- PubChemRDF
- PubMed Knowledge Graph 2.0
- Question and Test Interoperability (QTI)
- QuestionLink
- RDA DMP Common Standard
- Reac4Cat
- Reactome
- ReproZip
- Research Organization Registry (ROR)
- Research Software Directory
- Scholia
- Scholix / ScholeXplorer
- SciAtlas
- SciER
- SciERC
- SciFact
- SDMX
- Semantic Scholar Academic Graph
- SEPIO
- SIO
- Software Heritage
- SoftwareKG
- SoMeSci
- SPAR Ontologies
- SPASE
- SWHID
- TEI
- TreatmentBank
- Unified Astronomy Thesaurus (UAT)
- UniProt RDF
- Web Annotation Data Model
- WorkflowHub
- ZIS
- ZPID Vocabularies
