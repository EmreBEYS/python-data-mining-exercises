# Veri kökeni ve çevrimdışı kullanım

Bağımlılıklar kurulduktan sonra notebooklar veri indirmez. Paket içindeki Iris ile depodaki küçük CSV’ler ve seed=42 ile üretilen özgün veriler kullanılır. Dış veri sonuçları ikame edilerek gerçekmiş gibi sunulmaz.

| Veri | Boyut | Köken / yeniden üretim |
|---|---|---|
| raw/passengers_synthetic.csv | 11 ×9 | Özgün kurgu; gerçek Titanic değildir. Eksik, aykırı ve tekrarlı kayıt içerir. |
| processed/passengers_clean.csv | 10 ×9 | 00-03 temizleme çıktısı |
| raw/employees_synthetic.csv | 13 ×8 | Özgün kurgu; kitabın employees dosyası değildir. |
| processed/employees_clean.csv | 12 ×8 | 00-05 temizleme çıktısı |
| Iris | 150 ×4 + hedef | sklearn.datasets.load_iris ile paket içinde; indirme yapılmaz. Veri açıklaması load_iris().DESCR ile incelenebilir. |
| Reklam/satış | 7 ×2 | Basılı s.223/225 küçük sayısal kitap örneği, notebookta sabitler |
| Çoklu regresyon | 120 ×2 + hedef | Katsayıları [5,2,-3] olan özgün sentetik veri, 00-08 |
| processed/credit_synthetic.csv | 300 ×4 | Özgün kurgu, exercises/classification.py; gerçek kredi verisi değildir. |
| processed/golf_book.csv | 14 ×5 | s.264 Tablo10-1; weather İngilizce, wind 0/1, play 0/1 |
| processed/baskets_book.csv | 5 ×6 | s.304 Tablo12-1/12-2; bread/ekmek, milk/süt, tea/çay, coffee/kahve, egg/yumurta, cola/kola |
| processed/diabetes_synthetic.csv | 240 ×9 | Özgün kurgu, exercises/applications.py. Pima’nın 768 satırlık gerçek verisi değildir. |
| processed/series_synthetic.csv | 100 ×2 + tarih indeksi | 2025’te başlayan özgün trend/mevsimsellik serisi. Gerçek Türkiye COVID verisi değildir. |

Kredi, diyabet ve seri dosyaları ilgili notebooktan yeniden üretilir; ham ilk iki CSV değiştirilmez. Sentetik diyabet şemasında Glucose=0 ölçüm eksikliği örneğidir; Pregnancies=0 geçerlidir. Doldurma parametreleri eğitimde öğrenilir. Employees örneğinde bilinmeyen yönetici değerinin False yapılması yalnız eğitim varsayımıdır.

NPY/XLSX ve PNG dosyaları yeniden üretilen yerel çıktılardır; depoya topluca eklenmez. Bazı grafikler notebook çıktısında gömülüdür. outputs/results altında örnek sonuç raporları bulunur. Veri/etiket kökeni [SOURCE_AUDIT](SOURCE_AUDIT.md) ve [uygulama envanterinde](EXERCISE_INDEX.md) ayrılır.
