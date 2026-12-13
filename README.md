# Python Data Mining Exercises

**Emre Kul · İnönü Üniversitesi · Bilgisayar Mühendisliği · Veri Madenciliği**

Caner Erden’in *Python ile Veri Madenciliği*, 2. baskı konularıyla eşleştirilmiş Türkçe eğitim uygulamaları. **v1.0.0 için 13/13 sprint, 20 çalıştırılabilir notebook, 82 uygulama grubu ve 65 otomatik test.**

Kitap uyarlamaları, özgün ekler ve özgün veri ikameleri ayrı etiketlidir. Kitabın tamamının veya bütün sayısal çıktılarının birebir kopyası değildir. Kaynak PDF yayımlanmaz; güncel dosya 333 sayfadır. [Kaynak incelemesi](docs/SOURCE_AUDIT.md) ve [veri kökeni](docs/DATASETS.md) sınırları açıklar.

## Kurulum

Python **3.11 veya 3.12** kullanın. Paket kurulumu internet gerektirir; sonraki veri/model çalışmaları çevrimdışıdır.

```sh
git clone https://github.com/EmreBEYS/python-data-mining-exercises.git
cd python-data-mining-exercises
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python -m notebook
```

Aktivasyon kullanılmazsa komutlarda python yerine `.venv\Scripts\python.exe` yazılabilir.

macOS ve Linux:

```sh
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python -m notebook
```

## Konular ve notebooklar

- [01-introduction](notebooks/01-introduction/01-environment.ipynb)
- [02-python-basics](notebooks/02-python-basics/01-types-and-functions.ipynb)
- [02-python-basics](notebooks/02-python-basics/02-collections-and-control.ipynb)
- [02-python-basics](notebooks/02-python-basics/03-modules-and-files.ipynb)
- [03-data-preprocessing](notebooks/03-data-preprocessing/01-statistics.ipynb)
- [03-data-preprocessing](notebooks/03-data-preprocessing/02-distance-and-similarity.ipynb)
- [03-data-preprocessing](notebooks/03-data-preprocessing/03-cleaning-and-scaling.ipynb)
- [04-numpy](notebooks/04-numpy/01-arrays-and-indexing.ipynb)
- [04-numpy](notebooks/04-numpy/02-operations-and-files.ipynb)
- [05-pandas](notebooks/05-pandas/01-structures-and-selection.ipynb)
- [05-pandas](notebooks/05-pandas/02-cleaning-and-analysis.ipynb)
- [05-pandas](notebooks/05-pandas/03-input-output.ipynb)
- [06-visualization](notebooks/06-visualization/01-visualization.ipynb)
- [07-scikit-learn](notebooks/07-scikit-learn/01-scikit-learn.ipynb)
- [08-linear-regression](notebooks/08-linear-regression/01-linear-regression.ipynb)
- [09-logistic-regression](notebooks/09-logistic-regression/01-logistic-regression.ipynb)
- [10-decision-trees](notebooks/10-decision-trees/01-decision-trees.ipynb)
- [11-kmeans](notebooks/11-kmeans/01-kmeans.ipynb)
- [12-association-rules](notebooks/12-association-rules/01-association-rules.ipynb)
- [13-applications](notebooks/13-applications/01-applications.ipynb)

## Doğrulama

Depo kökünden:

```sh
python -m pip check
python -m compileall -q exercises scripts tests
python scripts/run_notebooks.py
python -m pytest -q
```

Her notebook kendi klasöründe yeni kernel ile baştan sona çalışır; kullanıcı girdisi veya dış veri indirmesi beklemez. `--chapter 11` gibi bir seçenek yalnız ilgili bölümü yürütür. Model bölmeleri ve özgün üretimler seed=42 kullanır. Matplotlib Agg backend ekran gerektirmez; grafikler outputs/figures, sonuçlar outputs/results altına kaydedilir.

GitHub Actions tüm notebookları ve testleri **Windows/macOS/Linux × Python 3.11/3.12** matrisinde çalıştırır; bağımlılık tutarlılığını ve Jupyter komutunu da kontrol eder. Yerel doğrulama Windows/Python 3.14.7’dir; hedef sürümlerin temiz kurulum kanıtı CI kayıtlarıdır.

## Belgeler ve sürüm

- [ROADMAP](docs/ROADMAP.md)
- [PROGRESS](docs/PROGRESS.md)
- [EXERCISE_INDEX](docs/EXERCISE_INDEX.md)
- [SOURCE_AUDIT](docs/SOURCE_AUDIT.md)
- [DATASETS](docs/DATASETS.md)
- [DELIVERY](docs/DELIVERY.md)
- [PR/CI yayın kaydı](docs/PUBLICATION.md)
- [CHANGELOG](CHANGELOG.md)

Hedef sürüm: [Python Data Mining Exercises — v1.0.0](https://github.com/EmreBEYS/python-data-mining-exercises/releases/tag/v1.0.0). Yayın kapısı son PR ve main kontrollerinin başarıyla bitmesidir.

Bilinen sınırlar: gerçek Adult/Titanic/employees/kredi/Pima/COVID dosyaları ve Boston sonuçları tekrar üretilmedi; ikameler açık etiketlidir. Orange GUI yerine Python Apriori kullanılır. Zaman serisi gözlenen geçmişle bir adım tahmindir. Küçük/sentetik verideki yüksek puan gerçek dünya başarısı iddiası değildir.
