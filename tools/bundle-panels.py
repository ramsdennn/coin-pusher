"""Copy the panel artwork into the game's own code.

    py tools/bundle-panels.py

Reads the SVGs the game draws its panels from and writes src/panel-art.js, so
they arrive with the game instead of as separate downloads that can each go
missing. Run it after changing any of them, tools/build-scoreboard.py included.
"""
import io
import json
import os

FILES = ['panel-blank-a', 'panel-blank-b', 'panel-blank-neutral',
         'panel-settings', 'title-name-a', 'title-name-b', 'title-start']


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    lines = ['/* Written by tools/bundle-panels.py from assets/scoreboard. Do not hand-edit:',
             '   change the artwork and run the script again. */',
             'export const PANEL_ART = {']
    for name in FILES:
        src = 'assets/scoreboard/%s.svg' % name
        # Text mode, so a checkout with Windows line endings gives the same file.
        art = io.open(os.path.join(here, *src.split('/')), encoding='utf-8').read()
        assert '<svg' in art, src
        lines.append('  %s: %s,' % (json.dumps(src), json.dumps(art)))
    lines.append('};')
    out = os.path.join(here, 'src', 'panel-art.js')
    io.open(out, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('wrote %s (%d pictures)' % (out, len(FILES)))


if __name__ == '__main__':
    main()
