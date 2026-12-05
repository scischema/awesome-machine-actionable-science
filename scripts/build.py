"""Build the table-led catalog from editable JSON; validate without network access."""
from collections import Counter
from pathlib import Path
import argparse,json,re
BASE=Path(__file__).resolve().parents[1]

def load(name):return json.loads((BASE/name).read_text(encoding='utf-8'))
def save(name,text):
    p=BASE/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text.rstrip()+'\n',encoding='utf-8')
def table(head,rows):
    clean=lambda x:str(x).replace('|','/').replace('\n',' ')
    return '\n'.join(['| '+' | '.join(head)+' |','| '+' | '.join('---' for _ in head)+' |']+['| '+' | '.join(clean(v) for v in row)+' |' for row in rows])+'\n'

LABEL={'focused':'Focused source inspection','checklist':'Checklist inspected','scope':'Public scope only','local_release':'Release artifacts inspected','methods':'Methods documentation inspected','lead':'Discovery lead'}
CODES={'requirements':'RPT','models':'MOD','semantics':'ONT','execution':'EXE','provenance':'PRO','discovery':'DIS','engineering':'ENG','registries':'REG','communities':'COM','research':'RES'}
MATRIX=[
 ('datacite','Resource description','Resource / dataset','Creators; related identifiers','XML Schema 4.7'),
 ('prov-o','Provenance','Activity / entity / agent','Usage; generation; derivation','RDF / OWL'),
 ('isa','Study and process model','Study / assay / protocol use','Inputs; outputs; parameterValues','JSON Schema'),
 ('obi','Biomedical semantics','Assay / participant','Specified input and output','OWL axioms'),
 ('smart-protocols','Protocol semantics','Laboratory protocol','Annealing temperature; final concentration','OWL'),
 ('metadata4ing','Engineering semantics','Processing step / variable','hasParameter; NumericalVariable','OWL'),
 ('cedar','Metadata authoring','Template / element / field','Types; controlled values; requiredness','JSON Schema / JSON-LD'),
 ('biocompute','Computational reporting','Pipeline / step / artifact','param; value; step; input/output files','JSON Schema'),
 ('nomad','Materials model','Sample / process / quantity','Substrate thickness; PVD traces','Metainfo / YAML'),
 ('nexus','Technique application model','Acquisition / reconstructed data','Reconstruction program; raw_file','NXDL / XML'),
 ('nanomine','Polymer-composite model','Composition / processing / property','Solution processing; mixing; drying','XML Schema'),
 ('ord','Reaction model','Reaction / condition / outcome','Temperature; pressure; flow','Protocol Buffers'),
 ('coremeta4cat','Catalysis model','Catalytic reaction / reactor','Catalyst mass; feed composition','LinkML / YAML'),
 ('openminds','Neuroscience model','Protocol use / electrode array','Electrode identifiers; resistance','JSON-based schemas'),
 ('nwb','Electrophysiology model','Voltage series / electrode','ElectricalSeries; impedance; filtering','YAML schemas'),
 ('allotrope','Instrument-data framework','Measurement / quantity','Injection volume; sample identifier','JSON Schema / SHACL components'),
 ('scischema','Process reporting schemas','Scientific process class','PCR settings; RNA-seq methods; DMA','JSON Schema / SHACL')
]

def validate(resources,tax):
    ids=[r['id'] for r in resources];cats={c['id'] for c in tax['categories']}
    assert len(ids)==len(set(ids)), 'Duplicate resource IDs'
    assert len(resources)==108
    origins=[]
    for r in resources:
        assert r['primary_category'] in cats
        assert set(r['secondary_categories'])<=cats
        assert r['url'].startswith('https://'),(r['id'],r['url'])
        assert r['inspection'] in LABEL
        if r['inspection']!='lead':assert r['evidence'],r['id']
        origins+=r['origin_candidate_ids']
    assert len(origins)==104 and len(set(origins))==104,'Every original discovery seed must appear exactly once after consolidation'
    assert all(x[0] in ids for x in MATRIX)
    assert sum(r['inspection']!='lead' for r in resources)==28
    return dict(entries=len(resources),source_inspected=28,discovery_leads=80,primary_categories=len(cats),original_seeds_accounted_for=len(origins))

def validate_links():
    errors=[];n=0
    for path in BASE.glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
            if dest.startswith(('http://','https://','mailto:')):continue
            name,_,anchor=dest.partition('#');target=BASE/name if name else path
            if not target.is_file():errors.append(path.name+': missing '+dest);continue
            if anchor and target.suffix=='.md':
                anchors=re.findall(r'<a id="([^"]+)"',target.read_text(encoding='utf-8'))
                assert anchor in anchors,(path.name,dest)
            n+=1
    assert not errors,errors
    return n

def build():
    rs=load('data/resources.json');tax=load('data/taxonomy.json');result=validate(rs,tax);by={r['id']:r for r in rs};focused=[r for r in rs if r['inspection']!='lead'];leads=[r for r in rs if r['inspection']=='lead'];counts=Counter(r['primary_category'] for r in rs)
    def link(id):
        r=by[id];return '['+r['name']+'](CATALOG.md#'+id+')'
    def rows_for(rows,category):
        out=[]
        for r in sorted((x for x in rows if x['primary_category']==category),key=lambda x:x['name'].lower()):
            name='<a id="'+r['id']+'"></a>['+r['name']+']('+r['url']+')'
            if rows is focused:
                out.append([name,', '.join(r['domains']),LABEL[r['inspection']],r['scope_note']])
            else:out.append([name,', '.join(r['domains'])])
        return out
    navigation=table(['Purpose','Browse','Inspected / leads'],[(c['question'],'['+c['name']+'](CATALOG.md#'+c['id']+')',str(sum(r['primary_category']==c['id'] for r in focused))+' / ['+str(sum(r['primary_category']==c['id'] for r in leads))+'](DISCOVERY.md#'+c['id']+')') for c in tax['categories']])
    readme='''<p align="center"><img src="assets/banner.svg" alt="Awesome Machine-Actionable Science"></p>

A curated map of **schemas, standards, ontologies, protocols, workflows, and tools** that turn scientific information into structured, computable resources.

**[Browse inspected resources](CATALOG.md)** · **[Explore discovery leads](DISCOVERY.md)** · **[Browse by domain](BY_DOMAIN.md)** · **[Comparison tables](COMPARISON.md)** · **[Two-page summary](docs/landscape-summary.pdf)** · **[Taxonomy](TAXONOMY.md)**

## Browse by purpose

'''+navigation+'''
Each entry has **one primary home**. Scientific domain, description level, artifact type, and secondary roles are independent filters.

## Start with your task

'''+table(['I want to…','Start with'],[
 ('Identify reporting requirements',link('miqe')+', '+link('minseqe')+', '+link('astm-d4065')),
 ('Describe scientific processes and measurements',link('isa')+', '+link('nomad')+', '+link('openminds')+', '+link('scischema')),
 ('Ground scientific meaning and units',link('obi')+', '+link('metadata4ing')+'; [QUDT and OM leads](DISCOVERY.md#semantics)'),
 ('Trace data and computational work',link('prov-o')+', '+link('biocompute')+'; [workflow and packaging leads](DISCOVERY.md#execution)'),
 ('Build schemas and reporting templates',link('cedar')+', '+link('schema-miner')+'; [schema-engineering resources](CATALOG.md#engineering)')])+'''
## Reading the catalog

The catalog has **28 entries supported by focused source, checklist, scope, release, or methods inspection**, and **80 separate discovery leads**. Inspection is representative, not an endorsement or an exhaustive capability assessment. Public-scope access to a standard is distinguished from full-text inspection.

The comparison tables use concrete description units, fields, and artifact formats. They do not assign blanket support/absence scores to extensible ecosystems. Information coverage, machine constraints, and actual standards compliance are different questions.

## Maintain and reuse

Edit `data/resources.json` and run `python scripts/build.py`. Check integrity with `python scripts/build.py --check`.

Catalog text and the editorial taxonomy are licensed under [CC BY 4.0](LICENSE). Linked resources retain their own licenses and access conditions.

Maintained in the [SciSchema organization](https://github.com/scischema). Structure inspired by [Awesome Oral History AI](https://github.com/jd-coderepos/awesome-oral-history-ai) and [Awesome Scientific Peer Review](https://github.com/jd-coderepos/awesome-scientific-peer-review). Initial curation and editorial work were AI-assisted; contributions and scientific corrections are welcome.
'''
    save('README.md',readme)
    for filename,title,rows in [('CATALOG.md','Source-inspected resources',focused),('DISCOVERY.md','Discovery queue',leads)]:
        doc='# '+title+'\n\n[← Home](README.md) · [Taxonomy](TAXONOMY.md)\n\n'
        doc+=('Selected source artifacts or documents have been inspected. The scope column states the limits; exact source URLs and snapshot versions are in [the data](data/resources.json).\n\n' if rows is focused else 'These are **resource leads**, not completed feature comparisons. Category assignments are editorial; artifact versions, scientific applicability, and current access still need checking.\n\n')
        for c in tax['categories']:
            doc+='<a id="'+c['id']+'"></a>\n## '+c['name']+'\n\n'
            rr=rows_for(rows,c['id']);doc+=table(['Resource','Domains','Inspection','Scope'],rr) if rr and rows is focused else table(['Resource','Domains'],rr) if rr else '*See the corresponding section in '+('[the discovery queue](DISCOVERY.md#'+c['id']+')' if rows is focused else '[the inspected catalog](CATALOG.md#'+c['id']+')')+'.*\n'
            doc+='\n'
        save(filename,doc)
    taxdoc='# Editorial taxonomy\n\n[← Home](README.md)\n\n**Primary axis: representational purpose. Secondary axes: domain, description level, artifact type, and evidence depth.**\n\n'+table(['Layer','Code','Category','Question'],[(c['layer'],CODES[c['id']],c['name'],c['question']) for c in tax['categories']])+'\n## Cross-cutting facets\n\n'+table(['Facet','Values'],[(f['name'],f['values']) for f in tax['facets']])+'\n## Classification rules\n\n'+'\n'.join('- '+rule for rule in tax['rules'])+'\n\nDDI/Lifecycle and NeXus/tomography views are consolidated into their families. Allotrope components are identified within one family entry. CoreMeta4Cat is a concrete model, linked separately from its NFDI4Cat coordinating consortium. Counts are catalog entries, not a count of independent ecosystems.\n\nVersion '+tax['version']+'; '+tax['date']+'. This is an editorial navigation scheme, not a formally aligned ontology.\n'
    save('TAXONOMY.md',taxdoc)
    domains=sorted({d for r in rs for d in r['domains']})
    domain_rows=[]
    for domain in domains:
        inspected=[r for r in focused if domain in r['domains']];queued=[r for r in leads if domain in r['domains']]
        domain_rows.append([domain,', '.join('['+r['name']+'](CATALOG.md#'+r['id']+')' for r in inspected) or '—',', '.join('['+r['name']+'](DISCOVERY.md#'+r['id']+')' for r in queued) or '—'])
    save('BY_DOMAIN.md','# Browse by scientific domain\n\n[← Home](README.md)\n\nA linked index into the canonical catalogs. Multidisciplinary resources can appear in more than one domain; this does not create additional entries.\n\n'+table(['Domain','Source-inspected entries','Discovery leads'],domain_rows))
    comp='# Representative scientific representations\n\n[← Home](README.md) · [Two-page table summary](docs/landscape-summary.pdf)\n\nConcrete model snapshots make the comparison more informative than blanket yes/no checks. Formats and constraints in the last column are **different mechanisms**, not claims of equivalent validation.\n\n'
    rows=[]
    for id,role,unit,example,fmt in MATRIX:
        r=by[id];src=next((x['source_url'] for x in r['evidence'] if x.get('source_url')),r['url'])
        rows.append(['['+r['name']+']('+src+')',role,unit,example,fmt])
    comp+=table(['Resource','Primary responsibility','Description unit','Concrete fields / relations','Representation / constraint mechanism'],rows)
    comp+='\n## Reporting requirements are a separate layer\n\n'+table(['Reference','Scientific scope','Source inspected'],[['[MIQE 2.0]('+by['miqe']['url']+')','qPCR / RT-qPCR','2025 Table 1 and footnotes; separate Recommendations supplement not inspected'],['[MINSEQE]('+by['minseqe']['url']+')','Sequencing study','Full v1.0 core description (June 2012)'],['[ASTM D4065-20]('+by['astm-d4065']['url']+')','Plastics DMA','Official public scope only; full normative text not inspected']])
    comp+='\nThese references define reporting or test expectations; a resource list, matching field, or valid record does not establish standards compliance. Examples reflect the recorded artifact snapshots. In the inspected OBI release, historical OBI_0000011 is deprecated with COB_0000035 as its replacement.\n'
    save('COMPARISON.md',comp)
    save('CONTRIBUTING.md','''# Contributing

1. Add the resource to `data/resources.json` with an official primary URL.
2. Choose one primary purpose; add domains and secondary roles independently.
3. Keep umbrella programs separate from concrete scientific artifacts.
4. Put uninspected additions in the discovery queue (`inspection: lead`). Promotion needs a source URL, exact version/locator, inspection date, and a concise evidence note.
5. Scope claims to the inspected artifact. Do not equate missing inspection with missing support, or field coverage with compliance.
6. Run `python scripts/build.py --check`, then `python scripts/build.py`.

Suggest corrections through an issue or pull request. Short, source-backed entries and comparative tables are preferred over long descriptions. Linked papers, datasets, and standards keep their own access and licensing terms.
''')
    save('LICENSE','''Creative Commons Attribution 4.0 International (CC BY 4.0)

Copyright 2026 SciSchema contributors.

The original catalog text, editorial taxonomy, and repository materials are
licensed under the Creative Commons Attribution 4.0 International License.
To view the full license and its terms, visit:
https://creativecommons.org/licenses/by/4.0/legalcode

Attribution: Awesome Machine-Actionable Science, SciSchema contributors,
https://github.com/scischema/awesome-machine-actionable-science

This license does not apply to third-party resources linked by the catalog.
Each linked resource retains its own license and access conditions.
''')
    save('.gitignore','__pycache__/\n*.pyc\n.work/\n')
    save('assets/banner.svg','''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="245" viewBox="0 0 1200 245" role="img" aria-labelledby="title desc">
<title id="title">Awesome Machine-Actionable Science</title><desc id="desc">A curated map of scientific schemas, semantics, workflows and infrastructure.</desc>
<rect width="1200" height="245" fill="#fdf7f7"/><rect width="10" height="245" fill="#cc0000"/>
<text x="48" y="67" font-family="Arial,sans-serif" font-size="17" font-weight="bold" fill="#990000">SCISCHEMA · A CURATED RESOURCE MAP</text>
<text x="48" y="124" font-family="Arial,sans-serif" font-size="42" font-weight="bold" fill="#111111">Awesome Machine-Actionable Science</text>
<text x="48" y="170" font-family="Arial,sans-serif" font-size="23" fill="#555555">Scientific information → structured representations → computable research</text>
<text x="48" y="215" font-family="Arial,sans-serif" font-size="18" fill="#990000">Schemas · Standards · Ontologies · Protocols · Provenance · Tools</text>
</svg>''')
    save('requirements-pdf.txt','reportlab==4.4.9\n')
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    result=validate(load('data/resources.json'),load('data/taxonomy.json')) if args.check else build()
    result['local_links_checked']=validate_links()
    print(json.dumps(result,indent=2))
