# Curation summary and maintenance notes

Updated **7 December 2026**. The first expansion grew the list from 97 to 197 resources (commit `709ac21`); the lead review added 66 resources (commit `ce6dab4`), bringing the list to **263**. The current editorial revision clarifies roles and improves navigation. Consult Git history for authorship and publication records.

## Organization and scope

| Measure | Original list | First expansion | Current list |
| --- | ---: | ---: | ---: |
| Canonical resource descriptions | 97 | 197 | 263 |
| Disciplinary starting-point rows | 10 | 17 | 17 |
| Start Here questions | 8 | 13 | 13 |
| Main resource themes | 8 | 12 | 12 |
| Resource types in the legend | 6 | 8 | 10 |

Each resource has one description, a stable explicit anchor, and one canonical A–Z pointer. Domain pointers and aliases are navigation aids, not additional resources. All 263 resource identities and existing anchors are retained; descriptions and type labels have received an editorial clarification pass. The original 97 identities and 130 original anchors remain. License and acknowledgement text are unchanged.

The README uses a single top navigation row, a question-led Start Here guide, a compact purpose directory, a complete domain-by-function index, three closed dropdown indexes, alphabetized entries, and section return links. The purpose directory retains all twelve thematic links; its panels no longer repeat the question guide’s explanations or duplicate the link icons. Broad resource-theme headings are plain. Subheading icons identify specific domains, resource types, or contexts, while item tags distinguish additional roles in mixed sections. The unqualified Across disciplines labels omit a domain icon; the social-science icon is consistent across the guides and domain headings. Thirteen item tags that restated the structured-record or scholarly-graph headings have been removed. Resource identities, descriptions, URLs, and explicit anchors are preserved. The [contributing guide](../CONTRIBUTING.md) documents selection, evidence, indexing, symbols, and checks.

## Editorial and navigation refinement

The follow-up design review studied [Awesome Python](https://github.com/vinta/awesome-python), [Awesome-Selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted), and the maintainer's [oral-history](https://github.com/jd-coderepos/awesome-oral-history-ai) and [peer-review](https://github.com/jd-coderepos/awesome-scientific-peer-review) lists. The adopted patterns are functional grouping, brief category introductions, direct subsection navigation, consistent entry descriptions, and limited metadata tags. No external branding or layout assets were copied.

- Kept the 12 icon-led thematic links in the two-column purpose directory; removed repeated panel explanations and title icons.
- Added 29 subsection shortcuts and 24 A–Z letter shortcuts, preserving the three-dropdown structure.
- Added 🖥️ Platform and 🗄️ Repository roles, distinguishing integrated research environments and artifact archives from focused software tools.
- Reviewed 19 entries for their principal roles and synchronized the evidence register. Reusable capture templates remain distinct from their host platform.
- Removed selective resource mentions from section introductions and the redundant standalone resource spotlight; examples remain in the question-led guide.

These are functional labels, not mutually exclusive quality rankings. Types are shown only where they clarify an entry's role.

## Purpose and domain overview

The Browse by Purpose section provides six short task panels: structuring records, defining terms and units, checking records, finding structured knowledge, running and documenting research, and finding and sharing outputs. Each panel names a task and links directly to the relevant sections; the question-led guide supplies explanations and examples. The former landscape-map anchor remains as an alias so existing links continue to work.

The complete matrix covers all 263 canonical resources in 12 domain groups and eight primary functions. Two narrower tables separate models/meaning/content/methods from reporting/validation/provenance/discovery. There are 305 resource links because 42 additional domain placements reflect documented multidisciplinarity. Cross-disciplinary resources are listed once in the Across disciplines row and apply throughout. Empty cells mean no resources are indexed in that cell. The 17-row quick domain guide remains available.

The explicit navigation assignments are stored in `domain-function-index.csv`, with display names, domains, primary functions, and classification bases. They summarize the existing descriptions and audit; they are editorial assignments, not a feature-equivalence assessment. Some legacy audit discipline fields contained section names; those cases were resolved from the actual resource descriptions and disciplinary context rather than treating a section label as a scientific domain. Cross-disciplinary applicability does not require repeating every general-purpose resource in every domain row.

`build_domain_matrix.py` regenerates the marked README tables from this register and the canonical entries. It requires exactly one classification per resource, validates domains/functions, and checks complete rendered coverage. `--check` detects stale generated tables. Resource names can appear in several domain rows, but each resource has one primary function and one canonical description.

All 263 resource descriptions and URLs are preserved; the editorial changes affect headings, redundant type tags, navigation, and introductory prose. The overview uses ordinary Markdown tables and links. The existing GIF banner, MP4, license, classification register, and evidence register are unchanged in this review.

The follow-up extends biomedical and materials graphs, surveys, psychology and neuroimaging, research-software metadata, semantic publishing, planning interfaces, mathematics, ecology, humanities Linked Data, and specific NFDI artifacts. Broad topics were narrowed to named reusable artifacts. This is a curated reference, not an exhaustive catalog or feature-equivalence matrix.

## Evidence register

`resource-audit.csv` contains primary-source evidence for the 263 included resources and one historical alias:

| Decision | Rows | Meaning |
| --- | ---: | --- |
| existing | 94 | Original resource retained; first expansion checked reachability |
| update | 3 | Original DDI, ORKG Templates, and PMDco descriptions/links clarified |
| add | 166 | 100 first-expansion entries plus 66 follow-up entries |
| merge | 1 | AI-KG is a historical CS-KG alias, not a second resource |

The public register documents included resources and their evidence. Candidate rejection notes are maintained separately and are not published in this repository. No unresolved candidate is presented as an endorsed resource.

Verification distinguishes primary documentation, released artifacts, experimental interfaces, and live services:

| Resource | Verified scope and qualification |
| --- | --- |
| SemMedDB | Final release with downloadable tables; UTS account required |
| GNBR | Versioned relation dataset; linked release warns about missing citations |
| SPOKE | Biomedical graph; full access subject to licensing arrangements |
| MultiCat-KG | Released extraction code, tables, and sample graph; complete reported graph not claimed released |
| Research Graph metamodel | Documented entity/property model; former Augment API project explicitly closed |
| SciX/ADS | Successor discovery service and documented APIs; registered API token required |
| BrainMap | Coded experiments and coordinates via Sleuth; account required |
| metaBUS taxonomy | Public alpha ontology; findings-databank access is a separate issue |
| ML-Schema / SWAN | Reusable historical artifacts; neither described as a W3C Recommendation |
| DMPTool / DMPonline | Structured planning applications with authorized interfaces; no assumption that a development API is deployed |
| NFDI4Health | Actual JSON Schema retrieved; unimplemented modules not claimed available |
| F-UJI / FAIR Evaluator | FAIR-indicator assessment tools, not tests of scientific validity |

Public search does not imply unrestricted bulk access. Code availability does not establish accuracy of extracted findings. Linked resources retain their own licenses and access conditions.

## Verification

`check_readme.py` checks unique canonical descriptions, names, URLs and explicit anchors; internal links; one A–Z pointer per resource; supported tags, exact icon–label pairs, and duplicate tags; displayed count; three balanced dropdowns; alphabetical entry blocks; table columns; heading syntax and whitespace; and correspondence with included audit records.

The structural check passes with **263 resources, 865 internal fragment links, and 17 quick-domain rows**, plus two 12-row complete matrices. Existing resource identities, URLs, and explicit anchors are preserved. The checker now fails if a canonical resource is missing from the complete matrix. The generator's `--check` verifies all 263 classifications and 305 rendered resource links. Local browser review checks the first-section order, merged purpose guide, complete tables, and fragment targets. A local preview approximates GitHub rendering; it is not the live GitHub page.

The current external-link sweep checked **273 URLs**: **249 reachable**, **5 JavaScript shells**, **11 HTTP errors**, **3 network errors**, and **5 possible access/challenge responses**. These are bounded public GET observations (six workers, 15-second timeout), not a certification of API operation or unrestricted licensing. A simple CAPTCHA script reference can conservatively trigger manual review. Publisher/UNECE/BioPortal/SciCrunch restrictions and certificate/network errors are retained transparently in `link-check.csv`; primary documentation and artifacts support the scoped entries independently.

Separately, read-only JSON responses were retrieved from the NFDI4Health schema, Experiment Factory manifest, RRID resolver, Dockstore TRS, and NeuroVault collections API. Source-directory checks located NIMADS YAML definitions, OMDoc schema distributions, and the Common maDMP API repository. See [search-log.md](search-log.md) for links and limits. These checks do not constitute installation or end-to-end execution tests for every resource.

## Reproduce the repository checks

From the repository root, using Python 3.10 or later (standard library only):

```sh
python curation/check_readme.py
python curation/build_domain_matrix.py --check
python curation/check_readme.py --links
git -c core.whitespace=cr-at-eol diff --check
```

After editing classifications or adding a resource, run `python curation/build_domain_matrix.py` to regenerate the complete index, then both check commands. The optional `--links` command rewrites the current reachability report. Review exceptions rather than deleting resources automatically. A GitHub-compatible renderer with tables and inline HTML can preview the README; no rendering dependency is needed for structural checks. The external Markdownlint CLI is unavailable in this environment; the repository's focused structure/style checker is used.

Keep canonical names, anchors, A–Z pointers, displayed counts, and audit records synchronized. Include evidence for a specific scientific artifact or interface, avoid duplicate descriptions of hosts and components, and preserve access/lifecycle qualifications. No SciSchema master schemas, corpus files, or manuscripts were edited in this awesome-list review.
