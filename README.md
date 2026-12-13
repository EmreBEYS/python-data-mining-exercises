# Python Data Mining Exercises

Emre Kul | İnönü Üniversitesi Bilgisayar Mühendisliği | Veri Madenciliği

Caner Erden'in **Python ile Veri Madenciliği, 2. baskı** kitabındaki konulara ait
açıklamalı, yürütülebilir eğitim çözümleri. Türkçe anlatım ve İngilizce değişken/dosya adları kullanılır.

**Durum:** İlk beş sprintin uygulamaları GitHub sprint dallarında yayımlanıyor; kaynak eksikleri raporda belirtiliyor. Eksik kaynaklar ve doğrulama sınırları
[ilerleme raporunda](docs/PROGRESS.md) açıkça tutulur. PDF depoya eklenmez.
Kitap uyarlamaları, özgün ekler ve ikame veriyle gösterilen işlemler ayrı etiketlenir.
Kitaptaki tüm örneklerin eksiksiz tamamlandığı iddiası yoktur. Güncel PDF 333 sayfadır; ayrıntılı kaynak incelemesi SOURCE_AUDIT.md içindedir.

## Kurulum

Python 3.11 veya 3.12 ile temiz ortam kurulumu:

```sh
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python -m notebook
```

macOS:

```sh
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m ipykernel install --user --name python3
python -m notebook
```

## Notebooklar

- [01-introduction / 01-environment](notebooks/01-introduction/01-environment.ipynb)
- [02-python-basics / 01-types-and-functions](notebooks/02-python-basics/01-types-and-functions.ipynb)
- [02-python-basics / 02-collections-and-control](notebooks/02-python-basics/02-collections-and-control.ipynb)
- [02-python-basics / 03-modules-and-files](notebooks/02-python-basics/03-modules-and-files.ipynb)
- [03-data-preprocessing / 01-statistics](notebooks/03-data-preprocessing/01-statistics.ipynb)
- [03-data-preprocessing / 02-distance-and-similarity](notebooks/03-data-preprocessing/02-distance-and-similarity.ipynb)
- [03-data-preprocessing / 03-cleaning-and-scaling](notebooks/03-data-preprocessing/03-cleaning-and-scaling.ipynb)
- [04-numpy / 01-arrays-and-indexing](notebooks/04-numpy/01-arrays-and-indexing.ipynb)
- [04-numpy / 02-operations-and-files](notebooks/04-numpy/02-operations-and-files.ipynb)
- [05-pandas / 01-structures-and-selection](notebooks/05-pandas/01-structures-and-selection.ipynb)
- [05-pandas / 02-cleaning-and-analysis](notebooks/05-pandas/02-cleaning-and-analysis.ipynb)
- [05-pandas / 03-input-output](notebooks/05-pandas/03-input-output.ipynb)

- [Veri görselleştirme](notebooks/06-visualization/01-visualization.ipynb)

- [Scikit-learn ile güvenilir deney tasarımı](notebooks/07-scikit-learn/01-scikit-learn.ipynb)

- [Doğrusal regresyon: matematikten modele](notebooks/08-linear-regression/01-linear-regression.ipynb)

- [Lojistik regresyon ile ikili sınıflandırma](notebooks/09-logistic-regression/01-logistic-regression.ipynb)

- [Karar ağaçları: entropi, kazanç ve budama](notebooks/10-decision-trees/01-decision-trees.ipynb)

- [K-Means ve hiyerarşik kümeleme](notebooks/11-kmeans/01-kmeans.ipynb)

- [Birliktelik analizi ve Apriori](notebooks/12-association-rules/01-association-rules.ipynb)

## Doğrulama

Depo kökünden:

```sh
python scripts/run_notebooks.py
python -m pytest -q
python -m compileall -q exercises scripts tests
```

Notebook çalıştırıcısı her dosyayı yeni kernel ile kendi klasöründe baştan sona çalıştırır;
kullanıcı girdisi beklemez. Veri okumaları çevrimdışıdır. Rastgele örnekler seed içerir.
GitHub Actions Windows, macOS ve Linux üzerinde Python 3.11/3.12 matrisi kullanır.
Yapılandırılmış CI ile gerçekten tamamlanmış CI koşuları aynı şey değildir; rapora bakınız.

## Dokümantasyon

- [13 sprintlik yol haritası](docs/ROADMAP.md)
- [Sayfa referanslı uygulama envanteri](docs/EXERCISE_INDEX.md)
- [Kaynak eksikleri ve düzeltmeler](docs/SOURCE_AUDIT.md)
- [İlerleme ve doğrulama](docs/PROGRESS.md)
- [Teslim raporu](docs/DELIVERY.md)
- [Veri kökeni ve ikameler](docs/DATASETS.md)

Ham ve işlenmiş veriler datasets altında, grafikler outputs/figures altında,
hesap ve ölçüm sonuçları outputs/results altında üretilir. Özgün ikame veriler
kitabın gerçek veri setleri değildir. Üretilen PNG/PDF taramaları kaynak olarak yayımlanmaz.
Her sprint ayrı dal ve PR ile ilerler; v1.0.0 yalnız 13 sprint sonunda planlanır.
