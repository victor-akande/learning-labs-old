"""Print a PowerPoint deck as text: slides, tables, chart data, pictures and speaker notes.
Usage: python3 -I scripts/read_deck.py deck.pptx [more.pptx]   (needs python-pptx)
Ends with the names found in the file's properties, which must stay out of this public repository."""
import sys
from pptx import Presentation

def walk(shapes, pad=''):
    for s in shapes:
        if s.shape_type == 6: walk(s.shapes, pad + '  ')
        elif s.has_text_frame and s.text_frame.text.strip(): print(pad + s.text_frame.text.replace('\n', ' / '))
        elif getattr(s, 'has_table', False) and s.has_table:
            for r in s.table.rows: print(pad + '| ' + ' | '.join(c.text for c in r.cells))
        elif getattr(s, 'has_chart', False) and s.has_chart:
            for p in s.chart.plots: print(pad + 'CHART', list(p.categories), [(x.name, list(x.values)) for x in p.series])
        elif s.shape_type == 13: print(pad + f'[picture: {s.name}]')

for f in sys.argv[1:]:
    deck = Presentation(f); print(f'\n===== {f}: {len(deck.slides)} slides')
    for i, s in enumerate(deck.slides, 1):
        print(f'\n--- slide {i}'); walk(s.shapes)
        if s.has_notes_slide and s.notes_slide.notes_text_frame and s.notes_slide.notes_text_frame.text.strip():
            print('NOTES:', s.notes_slide.notes_text_frame.text)
    c = deck.core_properties
    print('\nKEEP OUT OF THE REPO:', sorted({v for v in (c.author, c.last_modified_by) if v}))
