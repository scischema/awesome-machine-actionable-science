<p align="center"><img src="assets/banner.svg" alt="Awesome Machine-Actionable Science"></p>

A curated map of **schemas, standards, ontologies, protocols, workflows, and tools** that turn scientific information into structured, computable resources.

**[Browse inspected resources](CATALOG.md)** · **[Explore discovery leads](DISCOVERY.md)** · **[Browse by domain](BY_DOMAIN.md)** · **[Comparison tables](COMPARISON.md)** · **[Two-page summary](docs/landscape-summary.pdf)** · **[Taxonomy](TAXONOMY.md)**

## Browse by purpose

| Purpose | Browse | Inspected / leads |
| --- | --- | --- |
| What should be reported or checked? | [Reporting guidelines and test requirements](CATALOG.md#requirements) | 3 / [4](DISCOVERY.md#requirements) |
| Which entities, fields and relationships describe the science? | [Scientific metadata models and schemas](CATALOG.md#models) | 11 / [24](DISCOVERY.md#models) |
| What do entities, properties and measurements mean? | [Ontologies, quantities and vocabularies](CATALOG.md#semantics) | 5 / [14](DISCOVERY.md#semantics) |
| How are laboratory or computational operations specified? | [Protocols and workflow execution](CATALOG.md#execution) | 1 / [9](DISCOVERY.md#execution) |
| What happened, what was used, and what was produced? | [Provenance and research-object packaging](CATALOG.md#provenance) | 1 / [4](DISCOVERY.md#provenance) |
| How are research resources described, found and cited? | [Dataset description and discovery](CATALOG.md#discovery) | 1 / [6](DISCOVERY.md#discovery) |
| How are schemas authored, mined, serialized and validated? | [Schema engineering and representation technologies](CATALOG.md#engineering) | 5 / [5](DISCOVERY.md#engineering) |
| Where can relevant standards and ontologies be found? | [Registries and standards discovery](CATALOG.md#registries) | 1 / [5](DISCOVERY.md#registries) |
| Who develops and coordinates disciplinary infrastructure? | [Community programs and coordination](CATALOG.md#communities) | 0 / [4](DISCOVERY.md#communities) |
| Which studies explain alignment, development and reuse? | [Crosswalk studies and research methods](CATALOG.md#research) | 0 / [5](DISCOVERY.md#research) |

Each entry has **one primary home**. Scientific domain, description level, artifact type, and secondary roles are independent filters.

## Start with your task

| I want to… | Start with |
| --- | --- |
| Identify reporting requirements | [MIQE 2.0](CATALOG.md#miqe), [MINSEQE](CATALOG.md#minseqe), [ASTM D4065-20](CATALOG.md#astm-d4065) |
| Describe scientific processes and measurements | [ISA (Abstract Model, ISA-Tab, ISA-JSON)](CATALOG.md#isa), [NOMAD Metainfo / FAIRmat](CATALOG.md#nomad), [openMINDS](CATALOG.md#openminds), [SciSchema.org](CATALOG.md#scischema) |
| Ground scientific meaning and units | [OBI](CATALOG.md#obi), [Metadata4Ing](CATALOG.md#metadata4ing); [QUDT and OM leads](DISCOVERY.md#semantics) |
| Trace data and computational work | [PROV-O](CATALOG.md#prov-o), [BioCompute Objects](CATALOG.md#biocompute); [workflow and packaging leads](DISCOVERY.md#execution) |
| Build schemas and reporting templates | [CEDAR](CATALOG.md#cedar), [SchemaMiner](CATALOG.md#schema-miner); [schema-engineering resources](CATALOG.md#engineering) |

## Reading the catalog

The catalog has **28 entries supported by focused source, checklist, scope, release, or methods inspection**, and **80 separate discovery leads**. Inspection is representative, not an endorsement or an exhaustive capability assessment. Public-scope access to a standard is distinguished from full-text inspection.

The comparison tables use concrete description units, fields, and artifact formats. They do not assign blanket support/absence scores to extensible ecosystems. Information coverage, machine constraints, and actual standards compliance are different questions.

## Maintain and reuse

Edit `data/resources.json` and run `python scripts/build.py`. Check integrity with `python scripts/build.py --check`.

Catalog text and the editorial taxonomy are licensed under [CC BY 4.0](LICENSE). Linked resources retain their own licenses and access conditions.

Maintained in the [SciSchema organization](https://github.com/scischema). Structure inspired by [Awesome Oral History AI](https://github.com/jd-coderepos/awesome-oral-history-ai) and [Awesome Scientific Peer Review](https://github.com/jd-coderepos/awesome-scientific-peer-review). Initial curation and editorial work were AI-assisted; contributions and scientific corrections are welcome.
