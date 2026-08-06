#!/usr/bin/env python3
"""Build all EDS POC Google-Docs-ready .docx files from docxgen."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from docxgen import Doc, write_docx  # noqa: E402

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def link(text, href):
    return {'text': text, 'href': href}


def txt(text, bold=False, italic=False):
    return {'text': text, 'bold': bold, 'italic': italic}


# ------------------------------------------------------------- 1. newsroom article
def newsroom_article():
    d = Doc()
    d.para('Newsroom · Q3 2026')
    d.heading('Our Q3 2026 Quarterly Update: Momentum in Sustainable Design', 1)
    d.para('[Insert hero image here: hero-quarterly.jpg]', italic=True)
    d.para(segments=[txt('By Jordan Rivera · Published August 6, 2026')])
    d.para('This quarter we accelerated our commitment to sustainable design, '
           'shipping three major initiatives and growing our practitioner community '
           'by 42%. Here is what changed and why it matters.')
    d.hr()

    d.heading('The three initiatives that defined the quarter', 2)
    d.para(segments=[
        txt('Body copy with '), txt('bold emphasis', bold=True),
        txt(', a link to our '), link('sustainability report', '/resources/sustainability-2026'),
        txt(', and inline rich text. Standard paragraph — no block needed.'),
    ])
    d.bullets(['Circular materials pilot', 'Carbon-aware delivery', 'Open design tokens'])
    d.hr()

    d.heading('What our team is saying', 2)
    d.quote('“Sustainability stopped being a project and became the way we work.”')
    d.quote('— Alex Chen, Head of Design')
    d.hr()

    d.heading('Related insights', 2)
    d.table([
        ['Cards', ''],
        ['[Insert image: circular.jpg]', [link('Circular materials, explained', '/insights/circular-materials')]],
        ['[Insert image: carbon.jpg]', [link('Carbon-aware delivery', '/insights/carbon-aware')]],
        ['[Insert image: tokens.jpg]', [link('Open design tokens', '/insights/design-tokens')]],
    ], name='Cards')
    d.hr()

    d.table([['Fragment'], ['/fragments/cta-subscribe']], name='Fragment')
    d.table([['Section Metadata', ''], ['Style', 'spacious'], ['Style', 'light-bg']],
            name='Section Metadata')
    d.hr()

    d.table([
        ['Metadata', ''],
        ['Title', 'Our Q3 2026 Quarterly Update'],
        ['Description', 'Three initiatives that defined our quarter in sustainable design.'],
        ['Category', 'Newsroom'],
        ['Author', 'Jordan Rivera'],
        ['Publication Date', '2026-08-06'],
        ['Image', '/newsroom/media/hero-quarterly.jpg'],
    ], name='Metadata')
    write_docx(os.path.join(OUT, 'newsroom-latest-quarterly-update.docx'), d)


# ------------------------------------------------------------- 2. thought-leadership hub (feed)
def thought_leadership_hub():
    d = Doc()
    d.heading('Thought Leadership', 1)
    d.para('Perspectives and research from our practitioners. The list below updates '
           'automatically as new articles are published.')
    d.hr()
    d.heading('Latest from the newsroom', 2)
    d.table([
        ['Feed', ''],
        ['Category', 'Newsroom'],
        ['Count', '6'],
        ['Sort', 'date-desc'],
        ['Featured', '/newsroom/latest-quarterly-update'],
    ], name='Feed')
    d.hr()
    d.table([
        ['Metadata', ''],
        ['Title', 'Thought Leadership'],
        ['Description', 'Perspectives and research from our practitioners.'],
        ['Category', 'Insights'],
    ], name='Metadata')
    write_docx(os.path.join(OUT, 'thought-leadership.docx'), d)


# ------------------------------------------------------------- 3. nav doc
def nav_doc():
    d = Doc()
    d.para('[Insert logo image here, linked to /]', italic=True)
    d.hr()
    d.para(segments=[link('Insights', '/thought-leadership')])
    d.para(segments=[link('Newsroom', '/newsroom')])
    d.para(segments=[link('Resources', '/resources')])
    d.para(segments=[link('About', '/about')])
    d.hr()
    d.para(segments=[link('Search', '/search')])
    d.para(segments=[link('Contact', '/contact')])
    d.para(segments=[link('Login', 'https://portal.example.com')])
    write_docx(os.path.join(OUT, 'nav.docx'), d)


# ------------------------------------------------------------- 4. footer doc
def footer_doc():
    d = Doc()
    d.table([
        ['Columns', '', ''],
        [[txt('Company', bold=True)], [txt('Content', bold=True)], [txt('Support', bold=True)]],
        [[link('About', '/about')], [link('Insights', '/thought-leadership')], [link('Contact', '/contact')]],
        [[link('Careers', '/careers')], [link('Newsroom', '/newsroom')], [link('Help', '/help')]],
        [[link('Press', '/press')], [link('Resources', '/resources')], [link('Status', '/status')]],
    ], name='Columns')
    d.hr()
    d.para(segments=[link('LinkedIn', 'https://linkedin.com/company/example')])
    d.para(segments=[link('YouTube', 'https://youtube.com/@example')])
    d.para(segments=[link('X', 'https://x.com/example')])
    d.hr()
    d.para(segments=[
        txt('© 2026 Example Co. · '),
        link('Terms', '/legal/terms'), txt(' · '),
        link('Privacy', '/legal/privacy'), txt(' · '),
        link('Cookie preferences', '/legal/cookies'),
    ])
    write_docx(os.path.join(OUT, 'footer.docx'), d)


# ------------------------------------------------------------- 5. sample insight article (feed source)
def insight_article():
    d = Doc()
    d.para('Insights · Materials')
    d.heading('Circular Materials, Explained', 1)
    d.para('[Insert hero image here: circular.jpg]', italic=True)
    d.para(segments=[txt('By Priya Nair · Published July 18, 2026')])
    d.para('How circular materials change product design end to end — from sourcing '
           'to end-of-life recovery.')
    d.hr()
    d.heading('Why circularity matters', 2)
    d.para(segments=[
        txt('A circular approach keeps materials in use longer. See our '),
        link('Q3 quarterly update', '/newsroom/latest-quarterly-update'),
        txt(' for the broader program context.'),
    ])
    d.hr()
    d.table([['Fragment'], ['/fragments/cta-subscribe']], name='Fragment')
    d.hr()
    d.table([
        ['Metadata', ''],
        ['Title', 'Circular Materials, Explained'],
        ['Description', 'How circular materials change product design end to end.'],
        ['Category', 'Insights'],
        ['Author', 'Priya Nair'],
        ['Publication Date', '2026-07-18'],
        ['Image', '/insights/media/circular.jpg'],
    ], name='Metadata')
    write_docx(os.path.join(OUT, 'insights-circular-materials.docx'), d)


# ------------------------------------------------------------- 6. reusable CTA fragment
def cta_fragment():
    d = Doc()
    d.heading('Stay ahead of the curve', 2)
    d.para('Get our latest thinking on sustainable design delivered to your inbox.')
    d.para(segments=[link('Subscribe to our insights newsletter',
                          'https://forms.example-marketing.com/insights-subscribe')])
    d.para('This links to our externally hosted subscription form. (No data is '
           'processed by the website itself.)', italic=True)
    write_docx(os.path.join(OUT, 'fragments-cta-subscribe.docx'), d)


if __name__ == '__main__':
    newsroom_article()
    thought_leadership_hub()
    nav_doc()
    footer_doc()
    insight_article()
    cta_fragment()
    print('Generated .docx files in', OUT)
    for f in sorted(os.listdir(OUT)):
        if f.endswith('.docx'):
            print('  -', f, os.path.getsize(os.path.join(OUT, f)), 'bytes')
