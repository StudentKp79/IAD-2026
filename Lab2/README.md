# Лабораторна робота №2. Зниження розмірності, кластеризація та класифікація текстових даних

## Дані

ISCXVPN2016, конфігурація 15 с: `TimeBasedFeatures-Dataset-15s-VPN.arff`.
[Опис датасету](https://www.unb.ca/cic/datasets/vpn.html), [файл даних](https://github.com/akaasula21/network-traffic-classification).
SHA-256: `09e6c6fcbcdbfa2208f0cb23de2bbfbf1bc70fe46d4698025a7f47293de33df5`.

20 Newsgroups: `newsgroups_subset.csv`, підвибірка `mini_newsgroup` з Gensim 4.4.0 (по 100 повідомлень груп `alt.atheism` та `sci.space`). [Опис корпусу](https://www.cs.cmu.edu/afs/cs.cmu.edu/project/theo-20/www/data/news20.html), [Gensim](https://github.com/piskvorky/gensim). Скрипт `prepare_text_data.py` формує CSV з вбудованої підвибірки після перевірки її контрольної суми та видалення службової інформації.

## Запуск

Python 3.13, Scikit-learn 1.8.0. Обидва файли даних розміщуються в одній папці з `Lab_2_IAD.ipynb`.

```cmd
py -3.13 -m pip install -r requirements.txt notebook
py -3.13 -m notebook
```

Для відтворення CSV за його відсутності:

```cmd
py -3.13 -m pip install gensim==4.4.0
py -3.13 prepare_text_data.py
```

Відкрити `Lab_2_IAD.ipynb` у Jupyter Notebook і виконати всі клітинки послідовно. GPU не потрібен.
