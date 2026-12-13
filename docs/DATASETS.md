# Veri kökeni

| Dosya | Tür | Satır / sütun | Açıklama |
|---|---|---|---|
| raw/passengers_synthetic.csv | Özgün eğitim verisi | 11 / 9 | Gerçek Titanic değildir. Bilinçli eksikler, 330 yaş ve bir tekrarlı kayıt içerir. |
| processed/passengers_clean.csv | Üretilen sonuç | 10 / 9 | Tekrar çıkarıldı; geçersiz yaş eksik sayıldı, ortalamayla dolduruldu, IQR ile kırpıldı. |
| raw/employees_synthetic.csv | Özgün eğitim verisi | 13 / 8 | Kitabın employees.csv dosyası değildir. Eksik alanlar ve bir tekrar içerir. |
| processed/employees_clean.csv | Üretilen sonuç | 12 / 8 | Tekrar çıkarıldı; maaş medyan, kategoriler Unknown, yönetici bilgisi False ile dolduruldu. |

Ham dosyalar elle tasarlanmış, sabit eğitim örnekleridir; kişiler kurgusaldır.
Çalışan verilerindeki eksik yönetici bilgisinin False ile doldurulması yalnız bu
uygulamanın açık varsayımıdır; gerçek analizde bilinmeyen durumunu ayrı tutmak gerekebilir.

Kitabın UCI Adult, gerçek Titanic ve gerçek employees dosyaları bu depoda yoktur.
Bu nedenle kitapta yazılı gerçek veri toplamları tekrar üretilmiş sayılmaz.
NumPy dosya örneklerinde küçük sayısal diziler notebook içinde oluşturulur.
İşlenmiş veri notebooklar çalıştırıldığında yeniden üretilir; ham veri değiştirilmez.

XLSX ve NPY dosyaları üretilen yerel çıktılardır ve gitignore kapsamındadır.
CSV, JSON ve SVG sonuçları örnek çıktı olarak sürümlenir.

credit_synthetic.csv: seed42 ile üretilen 300 satır, 4 sütun. Tamamen kurgusal; kitap kredi dosyası değildir. Üreteç exercises/classification.py içindedir; notebook çevrimdışı CSV çıktısını oluşturur.

golf_book.csv: 14 satır, 5 sütun; s.264 Tablo10-1 küçük eğitim tablosunun sayısal uyarlaması. Etiket: oyna=1, oynama=0; hava ve değişken adları İngilizceye çevrildi.

baskets_book.csv: s.304 Tablo12-1/12-2 üzerinden 5 sepet ×6 ürün ikili gösterimi. Ürün etiketleri notebookta Türkçe karşılıklarıyla eşleştirilir; gerçek müşteri kimliği içermez.
