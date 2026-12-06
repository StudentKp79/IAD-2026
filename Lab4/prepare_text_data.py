"""Експорт фіксованої підвибірки 20 Newsgroups з Gensim 4.4.0."""
from pathlib import Path
from importlib.metadata import distribution
import hashlib
import pickle
import sys
import zlib
import re
import pandas as pd
import sklearn.utils
from sklearn.datasets._twenty_newsgroups import (
    strip_newsgroup_header, strip_newsgroup_footer, strip_newsgroup_quoting,
)

fixture = Path(distribution('gensim').locate_file('gensim/test/test_data/mini_newsgroup'))
raw = fixture.read_bytes()
expected = 'be0084ee9aded5eeefabea86bd23f0e5e3a743d9c1875aa1e47bc0728d6a5311'
if hashlib.sha256(raw).hexdigest() != expected:
    raise ValueError('Контрольна сума підвибірки не збігається. Експорт припинено.')
# Завантажується лише перевірений вбудований файл встановленого пакета.
# Сумісність зі старою назвою класу Bunch у форматі pickle.
sys.modules['sklearn.datasets.base'] = sklearn.utils
corpus = pickle.loads(zlib.decompress(raw), encoding='latin1')
rows = []
for i, (text, label) in enumerate(zip(corpus.data, corpus.target)):
    text = strip_newsgroup_quoting(strip_newsgroup_footer(strip_newsgroup_header(text)))
    text = re.sub(r'https?://\S+|\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b', ' ', text)
    rows.append({'id': i, 'topic': corpus.target_names[int(label)], 'text': text})
pd.DataFrame(rows).to_csv(Path(__file__).with_name('newsgroups_subset.csv'), index=False)
