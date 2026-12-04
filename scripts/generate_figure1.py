"""Build the qualitative, source-critical Figure 1 (no numerical estimates).

Run from the repository root: python scripts/generate_figure1.py
"""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = Path(__file__).resolve().parents[1] / 'figures'
OUT.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'pdf.fonttype': 42})

fig, ax = plt.subplots(figsize=(7.1, 5.0))
fig.subplots_adjust(left=.01, right=.99, top=.99, bottom=.015)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

navy, ink = '#203b53', '#253543'
blue, blue_edge = '#edf3f7', '#7894a8'
amber, amber_edge = '#fff3de', '#bc9045'
coral, coral_edge = '#faebeb', '#b57c7c'
green, green_edge = '#e9f4ed', '#6f9884'

# All text is line-broken deliberately. Layout reproducible and fully inside boxes.
def box(x, y, w, h, face, edge, heading, body, title_size=8.5, body_size=7.1, body_top_offset=11.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                boxstyle='round,pad=0.1,rounding_size=1.1', facecolor=face,
                edgecolor=edge, linewidth=.95))
    ax.text(x + 2.0, y + h - 3.1, heading, ha='left', va='top',
            fontsize=title_size, color=navy, fontweight='bold', linespacing=1.13)
    ax.text(x + 2.0, y + h - body_top_offset, body, ha='left', va='top',
            fontsize=body_size, color=ink, linespacing=1.26)

def arrow(a, b, color='#8c9ca8', linestyle='-'):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=10,
                 linewidth=1.2, color=color, linestyle=linestyle,
                 connectionstyle='arc3,rad=0'))

ax.text(2.4, 97.0, 'PROPOSED EVOLUTIONARY SEQUENCE', ha='left', va='top',
        fontsize=10.4, weight='bold', color=navy)
ax.text(2.4, 92.5, 'Dotted arrows indicate proposed historical causal links, not identified causal effects.',
        ha='left', va='top', fontsize=7.8, color=ink)

xs = [2.4, 27.2, 52.0, 76.8]
w = 20.8
stages = [
    ('Ancestral ecology', 'Diet, energy demands,\nand female adiposity'),
    ('Adrenal and\nsex steroids', 'Proposed shifts in\nDHEA/DHEAS and E2'),
    ('Mammary-specific\nresponse', 'Local steroid action\nand fat deposition'),
    ('Permanent breast\nenlargement', 'Evolutionary origin\nand proposed co-option'),
]
for x, (heading, body) in zip(xs, stages):
    box(x, 65.7, w, 20.2, blue, blue_edge, heading, body, title_size=8.4, body_size=7.4)
for i in range(3):
    arrow((xs[i]+w+.6, 75.5), (xs[i+1]-1.1,75.5), linestyle=(0,(2,3)))

ax.text(2.4, 60.2, 'STATUS OF THE EVIDENCE FOR THESE TRANSITIONS', ha='left', va='top',
        fontsize=9.9, weight='bold', color=navy)
notes = [
    ('HISTORICAL GAP', 'Diet-to-hormone changes\nin ancestral Homo are\nnot directly estimated.', coral, coral_edge),
    ('CONTEXT-LIMITED', 'Adult primate measures\ndo not establish the\nadolescent contrast.', amber, amber_edge),
    ('SOURCE MISMATCH', 'Cell and clinical studies\ndo not establish the\nproposed primate map.', coral, coral_edge),
    ('UNTESTED ORIGIN', 'Timing and absence of\nconcurrent mate-choice\nselection are unknown.', coral, coral_edge),
]
for x, (head, body, face, edge) in zip(xs, notes):
    box(x, 36.4, w, 19.3, face, edge, head, body, title_size=7.5, body_size=7.1, body_top_offset=8.8)
    # Status panels have extra height and an elevated body baseline.  The
    # body begins 2.8 data units above the default, with the rectangle
    # extended 1.3 units down, leaving >=10pt optical bottom padding.

box(2.4, 8.4, 95.1, 23.6, green, green_edge,
    'SUPPORTED CONTEMPORARY PHYSIOLOGY (not a test of the ancestral sequence)',
    '• Pubertal mammary development is hormonally regulated.\n'
    '• Greater total adiposity is associated with greater breast volume.\n'
    '• Peripheral tissues can metabolize steroid precursors.\n'
    'These facts do not establish the proposed historical chronology or selective origin.',
    title_size=8.3, body_size=7.1)

ax.text(2.4, 3.5, 'Evidence statuses reflect the commentary’s source-level judgments; the diagram is qualitative and not a quantitative causal model.',
        ha='left', va='center', color='#4c606c', fontsize=7.0)

fig.savefig(OUT/'figure1_causal_evidence.pdf', bbox_inches='tight', pad_inches=.025)
fig.savefig(OUT/'figure1_causal_evidence.png', dpi=200, bbox_inches='tight', pad_inches=.025)
plt.close(fig)
print('wrote figures/figure1_causal_evidence.{pdf,png}')
