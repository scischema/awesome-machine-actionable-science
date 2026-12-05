"""Render two compact, landscape summary-table pages from the catalog data."""
from pathlib import Path
from collections import Counter
import json
from xml.sax.saxutils import escape
from reportlab import Version
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak
import reportlab
from build import BASE,load,MATRIX,CODES

RED=colors.HexColor('#cc0000');DARK=colors.HexColor('#990000');GRAY=colors.HexColor('#eeeeee');INK=colors.HexColor('#111111')
fonts=Path(reportlab.__file__).parent/'fonts'
pdfmetrics.registerFont(TTFont('Vera',str(fonts/'Vera.ttf')));pdfmetrics.registerFont(TTFont('VeraBold',str(fonts/'VeraBd.ttf')))
pdfmetrics.registerFontFamily('Vera',normal='Vera',bold='VeraBold',italic='Vera',boldItalic='VeraBold')
W,H=landscape(A4);MARGIN=33;WIDTH=W-2*MARGIN
TITLE=ParagraphStyle('Title',fontName='VeraBold',fontSize=17,leading=22,textColor=RED,spaceAfter=5)
SUB=ParagraphStyle('Subtitle',fontName='Vera',fontSize=8.7,leading=12,textColor=INK,spaceAfter=9)
CELL=ParagraphStyle('Cell',fontName='Vera',fontSize=8,leading=10.4,textColor=INK)
HEAD=ParagraphStyle('Header',fontName='VeraBold',fontSize=8,leading=10.4,textColor=INK)
NOTE=ParagraphStyle('Note',fontName='Vera',fontSize=7.6,leading=10,textColor=INK,spaceBefore=5)

def p(t,style=CELL):return Paragraph(escape(str(t)).replace('\n','<br/>'),style)
def tab(headers,rows,widths,compact=False):
    data=[[p(h,HEAD) for h in headers]]+[[p(x) for x in row] for row in rows]
    t=Table(data,colWidths=[WIDTH*w for w in widths],repeatRows=1,hAlign='LEFT')
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),GRAY),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#fafafa')]),('LINEBELOW',(0,0),(-1,0),.8,RED),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#dddddd')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),3 if compact else 5),('BOTTOMPADDING',(0,0),(-1,-1),3 if compact else 5)]))
    return t

def main():
    rs=load('data/resources.json');tax=load('data/taxonomy.json');by={r['id']:r for r in rs};counts=Counter(r['primary_category'] for r in rs)
    story=[Paragraph('Awesome Machine-Actionable Science',TITLE),Paragraph('Table 1. A purpose-based taxonomy for scientific representations and infrastructure',SUB)]
    story.append(tab(['Layer','Category','Organizing question','Examples'],[(c['layer'],CODES[c['id']]+' · '+c['name'],c['question'],c['examples']) for c in tax['categories']],[.15,.27,.29,.29]))
    story.extend([Spacer(1,11),Paragraph('Use facets for cross-cutting navigation',SUB),tab(['Scientific domain','Description level','Artifact type','Evidence depth'],[['Life sciences; chemistry/materials; imaging/neuroscience; physics; psychology; environment; clinical; cross-domain','Study/sample; process/protocol; observation/result; dataset/artifact; execution; infrastructure','Checklist; schema/profile; ontology; workflow language; package; platform; registry; research article','Focused source inspection; full checklist; scope only; release/methods documentation; discovery lead']],[.25,.25,.25,.25])])
    story.append(Paragraph('One primary home per entry; secondary roles and domain tags remain independent. Catalog: 108 entries, comprising 28 source-inspected resources and 80 separately listed discovery leads. These categories are editorial navigation, not a formal ontology.',NOTE))
    story.extend([PageBreak(),Paragraph('Representative scientific representations',TITLE),Paragraph('Table 2. Concrete description units and scientific content in inspected model snapshots',SUB)])
    rows=[]
    for id,role,unit,example,fmt in MATRIX:
        rows.append([by[id]['name'],unit,example,fmt])
    story.append(tab(['Resource','Description unit','Concrete fields / relations','Representation / constraint mechanism'],rows,[.22,.22,.34,.22],compact=True))
    story.extend([Spacer(1,8),Paragraph('Table 3. Reporting requirements form a separate layer',SUB),tab(['Reference','Scientific scope','Source inspected'],[['MIQE 2.0','qPCR / RT-qPCR','2025 Table 1 and footnotes; separate Recommendations supplement not inspected'],['MINSEQE','Sequencing study','Full v1.0 core description, June 2012'],['ASTM D4065-20','Plastics DMA','Official public scope only; full normative text not inspected']],[.20,.22,.58],compact=True)])
    story.append(Paragraph('Example fields establish concrete overlap, not full coverage or equivalent constraints. OWL axioms, JSON Schema, SHACL, NXDL and other mechanisms have distinct semantics. No blanket absence scores, superiority ranking or standards-compliance claim is made. Exact sources and versions: COMPARISON.md and data/resources.json.',NOTE))
    out=BASE/'docs/landscape-summary.pdf';out.parent.mkdir(exist_ok=True)
    def page(c,doc):
        c.saveState();c.setFillColor(RED);c.setFont('VeraBold',8);c.drawString(MARGIN,H-21,'SCISCHEMA · RESOURCE LANDSCAPE');c.setFillColor(colors.HexColor('#666666'));c.setFont('Vera',7);c.drawString(MARGIN,16,'github.com/scischema/awesome-machine-actionable-science · Editorial draft · 5 December 2026');c.drawRightString(W-MARGIN,16,str(doc.page));c.restoreState()
    doc=SimpleDocTemplate(str(out),pagesize=(W,H),leftMargin=MARGIN,rightMargin=MARGIN,topMargin=37,bottomMargin=29,title='Awesome Machine-Actionable Science: Taxonomy and Comparative Tables',author='SciSchema contributors',invariant=1)
    doc.build(story,onFirstPage=page,onLaterPages=page);print(out)
if __name__=='__main__':main()
