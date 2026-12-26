"""Count installed elements in assembly order, then allocate one 45544 kit."""
from collections import Counter
from pathlib import Path
import json

SURVEY = 'https://assets.education.lego.com/v3/assets/blt293eea581807678a/bltd9e811d9ff83b385/5f8801d5887a311d8fa19812/45544_element_survey.pdf'
def kit(root,folder,rows,names,colors):
    stock=Counter()
    for line in (root/'45544.txt').read_text(encoding='utf8').splitlines():
        if not line or line.startswith('#'):continue
        page,element,qty,part,c=line.split()
        stock[part,int(c)]+=int(qty)
    # This design uses one EV3, two large motors, two medium motors and no sensors.
    demand=Counter((part,c) for part,c,*_ in rows)
    assert sum(demand.values())==1127
    no_color=Counter()
    actual=Counter()
    for (p,c),n in stock.items():no_color[p]+=n
    for (p,c),n in demand.items():actual[p]+=n
    needed=sum((demand-stock).values())
    structural=sum((actual-no_color).values())
    output=['# Parts beyond one Education Core set',
      '',f'The rigid model has {sum(demand.values()):,} pieces. The [45544 survey]({SURVEY}) lists the original colours and quantities. '
          f'Allow **{needed} additional pieces** for the exact colours, or **{structural}** if you can change colours while retaining the same part IDs. '
          'Two pieces in this count are an inferred selector repair. Each original element can be used only once. Keep the two pen carriers distinguishable.',
      '', '## Bring separately','',
      '- Two pens, one per colour, and eight retaining bands. These are visible in the HSS illustration and absent from the rigid assembly. The pen diameters and band specifications are unspecified.',
      '- Four motor leads. The source does not prescribe lengths. One 45544 includes four 25 cm, two 35 cm and one 50 cm leads. Verify slack over the entire carriage path before treating any length as sufficient.',
      '- A sheet of paper, held flat inside the rails. A4 is the size used by the source software.',
      '', '## Rigid inventory','',
      'The table allocates each exact design and colour separately. The last column counts the remaining pieces to source. See [stage counts](parts.md) for where to fit them. An old mould or alternate design ID is not automatically interchangeable.',
      '', '| LDraw | Part | Colour | Installed | Kit | Extra |','|---|---|---|---:|---:|---:|']
    for (p,c),qty in sorted(demand.items()):
        available=stock[p,c]
        output.append(f'| {p} | {names[p]} | {colors[c]} | {qty} | {available} | {max(qty-available,0)} |')
    (folder/'kit.md').write_text('\n'.join(output)+'\n',encoding='utf8',newline='\n')
