# Lab 1 — ISCXVPN2016

Базові алгоритми класифікації у Scikit-learn: виявлення VPN-трафіку за статистичними характеристиками мережевих потоків. Виконаний notebook містить код, результати, графіки та висновки українською мовою.

## Результати

Після очищення — 18 038 потоків, 23 числові ознаки. Навчальна вибірка — 14 431, тестова — 3 607. Random Forest отримав найкращий CV macro-F1 (0,9232) і тестовий macro-F1 (0,9247), accuracy 0,9249 та recall VPN 0,9422.

## Відтворення

1. Завантажте `TimeBasedFeatures-Dataset-15s-VPN.arff` з [офіційного джерела](https://www.unb.ca/cic/datasets/vpn.html) або [копії на GitHub](https://github.com/akaasula21/network-traffic-classification/blob/master/TimeBasedFeatures-Dataset-15s-VPN.arff). Використовуйте лише файл даних, не сторонній код або серіалізовані моделі. Ідентичність копії офіційному файлу не перевірено.
2. Покладіть файл поруч із `Lab_1_ISCXVPN2016.ipynb`. SHA-256 використаної копії: `09e6c6fcbcdbfa2208f0cb23de2bbfbf1bc70fe46d4698025a7f47293de33df5`.
3. У власному окремому середовищі встановіть залежності: `pip install -r requirements.txt`. Перевірено на Python 3.13.5 та scikit-learn 1.8.0.
4. Відкрийте Jupyter Notebook або JupyterLab та виконайте всі комірки зверху вниз. Можна також використати Google Colab, завантаживши ARFF у робочу папку. Для Colab перевірте версії бібліотек; вони можуть відрізнятися від перевіреного середовища.

## Джерело

Draper-Gil et al., Characterization of Encrypted and VPN Traffic Using Time-Related Features, ICISSP 2016, DOI: 10.5220/0005740704070414.

Дані не потрібно повторно публікувати на GitHub без перевірки умов їх поширення: notebook містить посилання на джерело та контрольну суму. Результати характеризують лише використану підвибірку, а не довільний VPN-трафік.
