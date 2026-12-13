# Nihai teslim raporu — v1.0.0

13 Aralık 2026 · Emre Kul · İnönü Üniversitesi Bilgisayar Mühendisliği.

| Ölçüt | Sonuç |
|---|---:|
| Uygulanan sprint | 13 / 13 |
| Notebook | 20 |
| Kod hücresi | 103 |
| Uygulama grubu | 82 |
| Kitap uyarlaması | 47 |
| Kitaptaki işlemler / özgün ikame veri | 13 |
| Özgün ek uygulama | 22 |
| Başarılı pytest | 65 |
| Başarısız / hata | 0 |

## Doğrulama ve yayın kapısı

Başlangıçta mevcut 31 test ve ilk 12 notebook tekrar çalıştırıldı. Son teslimde yeni uygulamalar, bütün markdown dosyalarındaki yerel bağlantılar ve envanterdeki her grubun gerçek notebook bölümüyle eşleşmesi test edilir. Notebooklar hata kabul etmeyen yeni kernel ile çalıştırılır. Syntax ve pip check kontrolleri ayrıca yapılır.

Yerel sistem Windows/Python 3.14.7; ilk ortam system-site-packages içeren mevcut sanal ortamdır. Temiz kurulum ve Python 3.11/3.12 desteği GitHub Actions’ın altı işiyle sınanır. Yerel Jupyter/Excel arayüzleri elle açılmadı; komut ve veri akışları otomatik doğrulama kapsamındadır. Yerel Python3.14/ZMQ kapanış uyarıları görülebilir; hedef sürümler 3.11/3.12’dir.

Her sprint ayrı dal/PR üzerinden ilerledi. 00-06–00-12’nin son PR CI koşuları 6/6 başarılı görülerek birleştirildi. 00-13 son PR ve main kontrolleri başarılı görülmeden release yayımlanmaz. [Tüm PR/CI bağlantıları](PUBLICATION.md) · [main Actions](https://github.com/EmreBEYS/python-data-mining-exercises/actions?query=branch%3Amain).

Sürüm bağlantısı: [Python Data Mining Exercises — v1.0.0](https://github.com/EmreBEYS/python-data-mining-exercises/releases/tag/v1.0.0).

## Kapsam uyumu

13 bölümün konu kapsamı karşılanır. 00-11 K-Means yanında hiyerarşik kümeleme içerir; 00-13 yalnız doküman kapanışı değildir, iki uçtan uca modelleme akışı içerir. Uygulama sayısı tek tek kod satırları değil 82 konu grubudur; bütün kitap uygulamalarının birebir tamamlandığı iddia edilmez.

Kitap uyarlamalarında küçük sayısal tablolar ve yöntemler kontrol edildi. PDF/OCR/tarama depoya eklenmedi. [Sayfa eşleştirmesi](EXERCISE_INDEX.md), [kaynak denetimi](SOURCE_AUDIT.md), [veri kökeni](DATASETS.md) ve [sprint raporları](sprints/00-13.md) ayrıntıyı taşır.

## Eksik veya doğrulanamayan örnekler

- Gerçek Adult, Titanic, employees, kredi, Pima ve Türkiye COVID verileri bu teslimde temin edilmedi; gerçek veri toplamları ve kitap puanları tekrar üretilmedi.
- Boston örnekleri güncel sklearn’deki kaldırılmış yükleyiciyle çalıştırılmaz; özgün çoklu regresyon ikamesi kullanılır.
- Orange GUI yerine özgün Python Apriori vardır; dış Practice Python soruları çözülmüş kitap örneği sayılmaz. Basılı104 içeriği doğrulanmadı.
- Klinik/finansal gerçek dünya başarısı veya çok adımlı COVID tahmini iddiası yoktur; sentetik uygulamalar ve zaman serisinin bir-adım senaryosu açık belirtilir.
- Aynı seed aynı ortamda tekrarlanabilirlik sağlar; farklı BLAS/paket sürümlerinde son basamak farkları olabilir. Testler uygun tolerans kullanır.

## Bakım

Bağımlılıklar requirements.txt içindedir; Matplotlib üst sınırı Seaborn0.13’ün vert parametresinin kaldırılacağı3.13 öncesinde tutulur. PNG/NPY/XLSX yeniden üretilen çıktılardır. İşlevsiz .gitkeep dosyaları yalnız dolu dizinlerden kaldırılır. Çalışma kodları önceki beş sprintin testleri korunarak genişletilmiştir.
