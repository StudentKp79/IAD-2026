# Лабораторна робота №3. Знайомство з нейронними мережами

## Дані

- ISCXVPN2016 (15 с): `TimeBasedFeatures-Dataset-15s-VPN.arff`, той самий файл, що в ЛР №1. [Опис](https://www.unb.ca/cic/datasets/vpn.html), [копія даних](https://github.com/akaasula21/network-traffic-classification).
- Optical Recognition of Handwritten Digits (UCI): `sklearn.datasets.load_digits`, 1797 зображень, 10 класів. Окремий файл не потрібний.
- 20 Newsgroups: `newsgroups_subset.csv` (ЛР №2). Скрипт `prepare_text_data.py` відтворює CSV із підвибірки Gensim 4.4.0.
- MobileNetV3-Small, ваги `IMAGENET1K_V1` з Torchvision.
- GloVe Wikipedia + Gigaword, 50 вимірів: [gensim-data](https://github.com/RaRe-Technologies/gensim-data).

## Запуск

Python 3.13. Файли ARFF та CSV розмістити поруч із notebook. Встановлення PyTorch для CPU у Windows:

```cmd
py -3.13 -m pip install torch==2.10.0 torchvision==0.25.0 --index-url https://download.pytorch.org/whl/cpu
py -3.13 -m pip install -r requirements.txt notebook
py -3.13 -m notebook
```

Відкрити `Lab_3_IAD.ipynb` і виконати всі клітинки послідовно. Під час першого запуску потрібен доступ до мережі для завантаження ваг MobileNet та GloVe. Якщо автоматичне завантаження GloVe недоступне, файл [glove-wiki-gigaword-50.gz](https://github.com/RaRe-Technologies/gensim-data/releases/download/glove-wiki-gigaword-50/glove-wiki-gigaword-50.gz) можна завантажити окремо й розмістити поруч із notebook без розпакування. Ваги MobileNet завантажуються Torchvision у кеш PyTorch. Для повного дослідження змінна `IAD_SKIP_PRETRAINED` не повинна дорівнювати 1. GPU не є обов'язковим.

Відтворення CSV за його відсутності:

```cmd
py -3.13 -m pip install gensim==4.4.0
py -3.13 prepare_text_data.py
```
