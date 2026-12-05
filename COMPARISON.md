# Representative scientific representations

[← Home](README.md) · [Two-page table summary](docs/landscape-summary.pdf)

Concrete model snapshots make the comparison more informative than blanket yes/no checks. Formats and constraints in the last column are **different mechanisms**, not claims of equivalent validation.

| Resource | Primary responsibility | Description unit | Concrete fields / relations | Representation / constraint mechanism |
| --- | --- | --- | --- | --- |
| [DataCite Metadata](https://schema.datacite.org/meta/kernel-4.7/metadata.xsd) | Resource description | Resource / dataset | Creators; related identifiers | XML Schema 4.7 |
| [PROV-O](https://www.w3.org/TR/prov-o/) | Provenance | Activity / entity / agent | Usage; generation; derivation | RDF / OWL |
| [ISA (Abstract Model, ISA-Tab, ISA-JSON)](https://github.com/ISA-tools/isa-specs/blob/ed80675acb5ff98249e9821067eff83740d809d6/source/_static/isajson/process_schema.json) | Study and process model | Study / assay / protocol use | Inputs; outputs; parameterValues | JSON Schema |
| [OBI](https://raw.githubusercontent.com/obi-ontology/obi/954ec6ab81015db25e1bd756d18ec3fa6a8fd534/obi.owl) | Biomedical semantics | Assay / participant | Specified input and output | OWL axioms |
| [SMART Protocols](https://api.github.com/repos/smartprotocols/SMART-Protocols/contents/SP_ontology_V4.0/SmartProtocols_doc_V4.0.owl?ref=576d7c85bc3d91d1d519e0c912f9712c41b58723) | Protocol semantics | Laboratory protocol | Annealing temperature; final concentration | OWL |
| [Metadata4Ing](https://nfdi4ing.pages.rwth-aachen.de/metadata4ing/metadata4ing/1.5.0/index.html) | Engineering semantics | Processing step / variable | hasParameter; NumericalVariable | OWL |
| [CEDAR](https://metadatacenter.readthedocs.io/en/latest/yaml-spec/cedar-model/) | Metadata authoring | Template / element / field | Types; controlled values; requiredness | JSON Schema / JSON-LD |
| [BioCompute Objects](https://w3id.org/ieee/ieee-2791-schema/parametric_domain.json) | Computational reporting | Pipeline / step / artifact | param; value; step; input/output files | JSON Schema |
| [NOMAD Metainfo / FAIRmat](https://api.github.com/repos/FAIRmat-NFDI/nomad/contents/examples/data/eln/schema.archive.yaml?ref=4b9edfb61f5f37d77409d57086a9998f18f1f5fa) | Materials model | Sample / process / quantity | Substrate thickness; PVD traces | Metainfo / YAML |
| [NeXus / NeXus-FAIRmat](https://github.com/nexusformat/definitions/blob/3b20fbcc0c77eecaf2245c94f8be88eb781a1cc1/applications/NXtomoproc.nxdl.xml) | Technique application model | Acquisition / reconstructed data | Reconstruction program; raw_file | NXDL / XML |
| [NanoMine / MaterialsMine](https://github.com/Duke-MatSci/nanomine/blob/1c5808640914c45bbbbe2601f2a06f8ca52953dd/src/jobs/XMLCONV/code_src/PNC_schema_041220.xsd) | Polymer-composite model | Composition / processing / property | Solution processing; mixing; drying | XML Schema |
| [Open Reaction Database](https://api.github.com/repos/open-reaction-database/ord-schema/contents/proto/ord-schema/proto/reaction.proto?ref=b95638dc7d5620b19ae19f158406aee8bc68c9ff) | Reaction model | Reaction / condition / outcome | Temperature; pressure; flow | Protocol Buffers |
| [CoreMeta4Cat](https://api.github.com/repos/nfdi4cat/CoreMeta4Cat/contents/src/coremeta4cat/schema/coremeta4cat_reaction_ap.yaml?ref=f0a0267f9a375746de5e27ff1d310e9946d52344) | Catalysis model | Catalytic reaction / reactor | Catalyst mass; feed composition | LinkML / YAML |
| [openMINDS](https://api.github.com/repos/openMetadataInitiative/openMINDS/contents/schemas/latest/ephys/device/electrodeArray.schema.omi.json?ref=19412fad8f493ef33f240df4d4109ddb73966f5e) | Neuroscience model | Protocol use / electrode array | Electrode identifiers; resistance | JSON-based schemas |
| [NWB](https://api.github.com/repos/NeurodataWithoutBorders/nwb-schema/contents/core/nwb.ecephys.yaml?ref=3ada52e0152847c937e168fd9565d95b37582112) | Electrophysiology model | Voltage series / electrode | ElectricalSeries; impedance; filtering | YAML schemas |
| [Allotrope Framework](https://docs.allotrope.org/) | Instrument-data framework | Measurement / quantity | Injection volume; sample identifier | JSON Schema / SHACL components |
| [SciSchema.org](https://doi.org/10.5281/zenodo.21254268) | Process reporting schemas | Scientific process class | PCR settings; RNA-seq methods; DMA | JSON Schema / SHACL |

## Reporting requirements are a separate layer

| Reference | Scientific scope | Source inspected |
| --- | --- | --- |
| [MIQE 2.0](https://doi.org/10.1093/clinchem/hvaf043) | qPCR / RT-qPCR | 2025 Table 1 and footnotes; separate Recommendations supplement not inspected |
| [MINSEQE](https://doi.org/10.5281/zenodo.5706412) | Sequencing study | Full v1.0 core description (June 2012) |
| [ASTM D4065-20](https://doi.org/10.1520/D4065-20) | Plastics DMA | Official public scope only; full normative text not inspected |

These references define reporting or test expectations; a resource list, matching field, or valid record does not establish standards compliance. Examples reflect the recorded artifact snapshots. In the inspected OBI release, historical OBI_0000011 is deprecated with COB_0000035 as its replacement.
