#!/usr/bin/env python3
"""
Minimal, dependency-free .docx generator for the EDS document-authoring POC.

Produces valid Office Open XML (WordprocessingML) using only the Python
standard library (zipfile + string templates). Supports exactly the document
constructs the EDS doc-authoring model relies on:

  - Heading 1..3 and normal paragraphs
  - Bold / italic runs and hyperlinks (rich text)
  - Bulleted lists
  - Block-quotes (styled paragraph)
  - Tables whose first cell holds the block name (Cards, Fragment, Feed,
    Columns, Section Metadata, Metadata) -> becomes an EDS block on import
  - Horizontal rule between sections (bottom border paragraph)

The output opens in Microsoft Word and, when uploaded to Google Drive and
opened with Google Docs, converts cleanly into the block-table structure the
AEM Sidekick expects.
"""

import html
import zipfile

# ------------------------------------------------------------------ helpers

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" ' \
     'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"'


def esc(text):
    return html.escape(str(text), quote=True)


class Doc:
    """Accumulates body XML and tracks hyperlink relationships."""

    def __init__(self):
        self.body = []
        self.rels = []           # (rId, url)
        self._rid = 0

    # --- rich runs -------------------------------------------------
    def _rid_next(self):
        self._rid += 1
        return f'rId{100 + self._rid}'

    def _run(self, text, bold=False, italic=False):
        rpr = ''
        if bold or italic:
            rpr = '<w:rPr>' + ('<w:b/>' if bold else '') + ('<w:i/>' if italic else '') + '</w:rPr>'
        return f'<w:r>{rpr}<w:t xml:space="preserve">{esc(text)}</w:t></w:r>'

    def _runs_from_segments(self, segments):
        """segments: list of dicts {text, bold, italic, href}"""
        out = []
        for seg in segments:
            if seg.get('href'):
                rid = self._rid_next()
                self.rels.append((rid, seg['href']))
                run = ('<w:r><w:rPr><w:rStyle w:val="Hyperlink"/></w:rPr>'
                       f'<w:t xml:space="preserve">{esc(seg["text"])}</w:t></w:r>')
                out.append(f'<w:hyperlink r:id="{rid}">{run}</w:hyperlink>')
            else:
                out.append(self._run(seg['text'], seg.get('bold'), seg.get('italic')))
        return ''.join(out)

    # --- block elements -------------------------------------------
    def heading(self, text, level=1):
        style = f'Heading{level}'
        self.body.append(
            f'<w:p><w:pPr><w:pStyle w:val="{style}"/></w:pPr>{self._run(text)}</w:p>')

    def para(self, text='', segments=None, bold=False, italic=False, style=None):
        ppr = f'<w:pPr><w:pStyle w:val="{style}"/></w:pPr>' if style else ''
        if segments is not None:
            runs = self._runs_from_segments(segments)
        else:
            runs = self._run(text, bold, italic) if text else ''
        self.body.append(f'<w:p>{ppr}{runs}</w:p>')

    def quote(self, text):
        self.para(text, style='Quote')

    def bullets(self, items):
        for it in items:
            self.body.append(
                '<w:p><w:pPr><w:pStyle w:val="ListParagraph"/>'
                '<w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr></w:pPr>'
                f'{self._run(it)}</w:p>')

    def hr(self):
        """Horizontal rule -> section break in the EDS model."""
        self.body.append(
            '<w:p><w:pPr><w:pBdr>'
            '<w:bottom w:val="single" w:sz="6" w:space="1" w:color="999999"/>'
            '</w:pBdr></w:pPr></w:p>')

    def table(self, rows, name=None):
        """rows: list of list of cells. Each cell is either a plain string or a
        list of paragraph-segment-lists. First row may be the block-name row."""
        cells_xml = []
        # column count from widest row
        ncols = max(len(r) for r in rows)
        grid = ''.join('<w:gridCol w:w="4675"/>' for _ in range(ncols))
        trs = []
        for ri, row in enumerate(rows):
            tcs = []
            for ci in range(ncols):
                cell = row[ci] if ci < len(row) else ''
                paras = self._cell_paras(cell, header=(ri == 0 and name is not None))
                shade = ('<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="EDEDED"/>'
                         '<w:tcW w:w="4675" w:type="dxa"/></w:tcPr>') if (ri == 0 and name) else \
                        '<w:tcPr><w:tcW w:w="4675" w:type="dxa"/></w:tcPr>'
                tcs.append(f'<w:tc>{shade}{paras}</w:tc>')
            trs.append(f'<w:tr>{"".join(tcs)}</w:tr>')
        tbl = (
            '<w:tbl><w:tblPr><w:tblStyle w:val="TableGrid"/>'
            '<w:tblW w:w="0" w:type="auto"/>'
            '<w:tblBorders>'
            '<w:top w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '<w:left w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '<w:right w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="808080"/>'
            '</w:tblBorders></w:tblPr>'
            f'<w:tblGrid>{grid}</w:tblGrid>'
            f'{"".join(trs)}</w:tbl>'
            '<w:p/>')
        self.body.append(tbl)

    def _cell_paras(self, cell, header=False):
        if isinstance(cell, list):
            # list of segment-lists (multiple paragraphs) OR a single segment list
            if cell and isinstance(cell[0], dict):
                return f'<w:p>{self._runs_from_segments(cell)}</w:p>'
            return ''.join(f'<w:p>{self._runs_from_segments(seg)}</w:p>' for seg in cell)
        # plain string
        return f'<w:p>{self._run(cell, bold=header)}</w:p>'

    # --- serialization --------------------------------------------
    def document_xml(self):
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document {NS}><w:body>'
            + ''.join(self.body)
            + '<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
              '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
              'w:header="720" w:footer="720" w:gutter="0"/></w:sectPr>'
            '</w:body></w:document>')

    def rels_xml(self):
        items = ''.join(
            f'<Relationship Id="{rid}" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" '
            f'Target="{esc(url)}" TargetMode="External"/>'
            for rid, url in self.rels)
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" '
            'Target="styles.xml"/>'
            '<Relationship Id="rId2" '
            'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" '
            'Target="numbering.xml"/>'
            f'{items}</Relationships>')


# ------------------------------------------------------------------ static parts

CONTENT_TYPES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" '
    'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '<Override PartName="/word/styles.xml" '
    'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
    '<Override PartName="/word/numbering.xml" '
    'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
    '</Types>')

ROOT_RELS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" '
    'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
    'Target="word/document.xml"/></Relationships>')

STYLES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<w:styles {NS}>'
    '<w:docDefaults><w:rPrDefault><w:rPr>'
    '<w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:sz w:val="22"/>'
    '</w:rPr></w:rPrDefault></w:docDefaults>'
    '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/>'
    '<w:basedOn w:val="Normal"/><w:pPr><w:outlineLvl w:val="0"/></w:pPr>'
    '<w:rPr><w:b/><w:sz w:val="48"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/>'
    '<w:basedOn w:val="Normal"/><w:pPr><w:outlineLvl w:val="1"/></w:pPr>'
    '<w:rPr><w:b/><w:sz w:val="34"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/>'
    '<w:basedOn w:val="Normal"/><w:pPr><w:outlineLvl w:val="2"/></w:pPr>'
    '<w:rPr><w:b/><w:sz w:val="28"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="Quote"><w:name w:val="Quote"/>'
    '<w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="720"/></w:pPr>'
    '<w:rPr><w:i/><w:color w:val="555555"/></w:rPr></w:style>'
    '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/>'
    '<w:basedOn w:val="Normal"/></w:style>'
    '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/>'
    '<w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>'
    '<w:style w:type="table" w:styleId="TableGrid"><w:name w:val="Table Grid"/></w:style>'
    '</w:styles>')

NUMBERING = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<w:numbering {NS}>'
    '<w:abstractNum w:abstractNumId="0"><w:lvl w:ilvl="0">'
    '<w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="&#8226;"/>'
    '<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr>'
    '</w:lvl></w:abstractNum>'
    '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    '</w:numbering>')


def write_docx(path, doc):
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', CONTENT_TYPES)
        z.writestr('_rels/.rels', ROOT_RELS)
        z.writestr('word/document.xml', doc.document_xml())
        z.writestr('word/styles.xml', STYLES)
        z.writestr('word/numbering.xml', NUMBERING)
        z.writestr('word/_rels/document.xml.rels', doc.rels_xml())
