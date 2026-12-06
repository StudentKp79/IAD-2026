# Lab 4 — Advanced Net

Python 3.13, PyTorch 2.10.0, Torchvision 0.25.0. Для виконання потрібен доступ до Hugging Face. Усі моделі завантажуються послідовно. Кеш Hugging Face за замовчуванням створюється в `hf_cache/` у робочому каталозі (якщо змінна HF_HOME не задана). Для кешу та тимчасових файлів бажано мати щонайменше 12 ГБ вільного місця.

## Запуск у Windows

Розмістити notebook та `newsgroups_subset.csv` у робочому каталозі. Для Windows рекомендовано шлях без кириличних символів (наприклад, `E:\IAD\lab4`), оскільки завантаження словників SentencePiece може завершуватися помилкою за іншого шляху.

У цьому каталозі:

```cmd
py -3.13 -m pip install -r requirements.txt
py -3.13 -m notebook
```

Якщо PyTorch і Torchvision не встановлено:

```cmd
py -3.13 -m pip install torch==2.10.0 torchvision==0.25.0 --index-url https://download.pytorch.org/whl/cpu
```

Відкрити `Lab_4_IAD.ipynb` та послідовно виконати клітинки (Kernel → Restart Kernel and Run All Cells). Після виконання зберегти notebook. За переривання з’єднання з Hugging Face можна повторно виконати відповідну клітинку, не перезапускаючи ядро. Завантаження ваг повторно використовує кеш.

## Дані

Текстова підвибірка 20 Newsgroups (ЛР №2): `newsgroups_subset.csv`. SHA-256: `6c8fb68d2804549e4a6fbba47d80e7b1b068bffd5d78799b9088d77e29090d00`. Для відтворення файлу з перевіреної вбудованої підвибірки Gensim:

```cmd
py -3.13 -m pip install gensim==4.4.0
py -3.13 prepare_text_data.py
```

Зображення: `sklearn.datasets.load_digits` (ЛР №3).

## Моделі

- https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-mnli-xnli
- https://huggingface.co/ukr-models/uk-summarizer
- https://huggingface.co/Helsinki-NLP/opus-mt-uk-en
- https://huggingface.co/distilbert/distilbert-base-uncased
- https://huggingface.co/segmind/tiny-sd
- https://huggingface.co/facebook/dinov2-small

Зображення `generated_observatory.png` створюється під час виконання та відображається в notebook.
