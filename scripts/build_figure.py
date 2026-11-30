"""Generate a labeled topology diagram and computed transport comparison."""
import math
from pathlib import Path

root = Path(__file__).resolve().parents[1]
parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 360" '
         'role="img" aria-labelledby="title desc">',
         '<title id="title">Gate control and the resistance crossover</title>',
         '<desc id="desc">Source and drain reservoirs connect through a gate '
         'controlled channel. A computed comparison separates contact and '
         'channel resistance for long and short conductors.</desc>',
         '<style>text{fill:#e3e7eb;font:16px sans-serif}.minor{fill:#abb8c6;'
         'font-size:13px}.axis{stroke:#abb8c6;fill:none}</style>',
         '<rect width="800" height="360" fill="#192029"/>',
         '<text x="30" y="30">Reservoir–channel–reservoir model</text>',
         '<rect x="30" y="100" width="165" height="85" fill="#344250"/>',
         '<rect x="195" y="125" width="290" height="35" fill="#447d85"/>',
         '<rect x="485" y="100" width="165" height="85" fill="#344250"/>',
         '<rect x="240" y="65" width="200" height="28" fill="#829f72"/>',
         '<rect x="240" y="97" width="200" height="12" fill="#b1a57b"/>',
         '<text x="55" y="136">Source reservoir</text>',
         '<text x="510" y="136">Drain reservoir</text>',
         '<text x="295" y="149">Channel</text>',
         '<text x="290" y="85">Gate voltage</text>',
         '<text class="minor" x="450" y="105">Insulator</text>',
         '<path class="axis" d="M195 198v14m290-14v14M195 205H485"/>',
         '<text x="300" y="229">Length L</text>',
         '<text class="minor" x="30" y="255">Topology schematic; not a '
         'cross-sectional device simulation.</text>',
         '<text x="30" y="288">Computed resistance: contact + channel</text>']
for y, ratio in [(312, 10.0), (338, 0.1)]:
    # One bar unit is ballistic resistance RB. Shared linear scale.
    scale = 23
    parts += [f'<text class="minor" x="30" y="{y}">L / λ = {ratio:g}</text>',
              f'<rect x="160" y="{y-15}" width="{scale}" height="18" '
              'fill="#8acbd1"/>',
              f'<rect x="{160+scale}" y="{y-15}" '
              f'width="{scale*ratio}" height="18" fill="#829f72"/>',
              f'<text class="minor" x="{175+scale*(1+ratio):g}" '
              f'y="{y}">{1+ratio:g} Rᵦ</text>']
parts += ['<rect x="530" y="278" width="13" height="13" fill="#8acbd1"/>',
          '<text class="minor" x="552" y="290">Contact: Rᵦ</text>',
          '<rect x="530" y="304" width="13" height="13" fill="#829f72"/>',
          '<text class="minor" x="552" y="316">Channel: Rᵦ L / λ</text>',
          '</svg>']
assert math.isclose((1 + 10) / (1 + .1), 10)
out = root / 'assets' / 'transport-model.svg'
out.parent.mkdir(exist_ok=True)
out.write_text('\n'.join(parts), encoding='utf-8')
print('Generated transport-model.svg; resistance ratio = 10.')
