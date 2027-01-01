#!/bin/sh
# Rebuilds everything from valkry/source: the word list, the three books and the app. Then checks every line.
set -e; cd "$(dirname "$0")/.."
python3 app/lexicon.py | head -1
python3 build/grammar.py; python3 build/dictionary.py; python3 build/corpus.py; python3 app/build.py | cut -c1-80
python3 source/checker/words.py & python3 source/checker/scene.py & wait
