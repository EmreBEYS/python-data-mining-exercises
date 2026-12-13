# Kaynak incelemesi ve değişiklikler

Ana kaynak: Caner Erden, Python ile Veri Madenciliği, 2. baskı. Kullanıcının
sağladığı 295398268 baytlık tarama yerelden incelendi. PDF ve OCR metni depoya alınmadı.
Sayım uygulama grubudur; aynı konuda ardışık print veya dönüşüm çağrıları tek grupta sayılır.

| Bölüm | Basılı sayfa | PDF görüntüsü (1 tabanlı) | İnceleme |
|---|---|---|---|
| Giriş | 1-26 | 11-36 | Tarama + kod sayfalarının görsel kontrolü |
| Python | 27-58 | 37-68 | OCR ile inceleme; bozuk OCR kodu çalıştırılmadı |
| Ön işleme | 59-103 | 69-113 | Sayısal tablolar ayrıca görsel incelendi |
| NumPy | 105-122 | 114-131 | Kodlar ve matris örneği kontrol edildi |
| Pandas | 123-141 | 132-150 | 135. sayfa bulanık; görselden temel işlemler okunabildi |

Basılı 104 taramada yoktur; içerik olup olmadığı doğrulanamadı. Basılı 142-144
dosyada yoktur. Bu sayfalara ait örnek uydurulmadı; 00-05 kaynak bakımından eksiksiz sayılamaz.
37. sayfadaki Practice Python 1 ve 6 bağlantılarının soru metinleri PDF içinde yoktur;
bunlar çözülmüş kitap alıştırması sayılmaz. Çember sorusu PDF içinde bulunduğundan çözüldü.
Birinci bölümdeki Anaconda ve Jupyter menü anlatımları güncel venv kurulumuyla karşılandı.

## Veri kaynakları

UCI Adult: s.61 indirme gösterimi; veri bu depoya dahil değildir.
Titanic: s.88 URL'sindeki gerçek veri dosyası sağlanmadı; 891 satırlık özgün sonuçlar
tekrar üretilemedi. passengers_synthetic.csv tamamen eğitim amacıyla oluşturulmuş
11 satırlık ikame veridir; gerçek Titanic olarak adlandırılmaz.
Employees: s.123/140 figshare dosyası sağlanmadı ve ağ DNS erişimi başarısız oldu.
employees_synthetic.csv özgün küçük veri olacaktır; kitabın 1000 satırlık veri seti değildir.
Şehir nüfusları (s.127) kitabın örnek sabitleridir, güncel nüfus iddiası değildir.

## Düzeltmeler

- s.35 tutarsız değişken adları tek isme çevrildi; İngilizce dosya/değişken adları kullanıldı.
- s.38 çevre/çap çıktı etiketi düzeltildi; pi için math.pi kullanıldı.
- s.43-44 eksik kurucu argümanları ve modül dosyaları tamamlandı.
- s.55 bir günlük toplam saniye 86400 olarak doğrulandı.
- s.66 büyük örneklem her dağılımı normale dönüştürmez; popülasyon ve örneklem ayrıldı.
- s.69 IQR sınırları ortalamadan değil Q1 ve Q3 üzerinden kuruldu.
- s.73 p=3 Chebyshev değildir; Chebyshev p sonsuz limitidir.
- s.76 normlar sqrt(5), sqrt(7), sqrt(5); 1-3 nokta çarpımı 4'tür, benzerlik 0.8 olur.
- s.77 ortak sıfırları içeren simple matching ile Jaccard farklıdır.
- s.79 nominal formülde m eşleşen özellik sayısıdır.
- s.91 fillna(method=...) yerine ffill/bfill; farklı anlamdaki sütunlara yatay doldurma önerilmez.
- s.97 z aykırı tespiti abs((x-mean)/std)>3 kullanır; yalnız x>3*std yeterli değildir.
- s.102 standardizasyon normal dağılım oluşturmaz; ddof açıkça belirtilir.
- s.107 kaldırılmış np.float yerine float; s.112 heterojen dizi için dtype=object.
- s.117 row_stack yerine vstack kullanılır; arange bitişi dışlar, linspace varsayılan bitişi içerir.
- s.125 shape bir özelliktir, shape() olarak çağrılmaz.
- s.133 nunique ve value_counts DataFrame üzerinde de kullanılabilir.
- s.134 karma türlerde mean numeric_only=True veya açık sayısal sütun seçimiyle çağrılır.
- s.137 takım içi oran için hizalamayı koruyan groupby.transform kullanılır.

Resmî API belgeleri:
- https://numpy.org/doc/stable/release/1.24.0-notes.html
- https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.ffill.html
- https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.nunique.html

## 13 Aralık 2026 yeniden inceleme

İndirilenler klasöründeki aynı adlı 295398268 baytlık güncel PDF **333 sayfa** içeriyor. Önceki 150 sayfalık sınır, önceki incelemenin sınırıydı; dosyanın sonu değildi. Önceki eksik-sayfa iddiaları bu kayıtla düzeltilmiştir. İçindekiler VII-XII (PDF 5-10) ve basılı 142-144 (PDF 151-153) görsel incelendi: dizin oluşturma, index=False ile CSV ve to_excel işlemleri mevcut 00-05 notebookunda zaten karşılanıyor. 144 bölüm özetidir. Employees verisi hâlâ özgün ikamedir; veri kaynağı eksikliği sürer.

00-06: basılı 147,166,169,172,177 (PDF 156,175,178,181,186) görsel kontrol edildi. Sinüs/kosinüs/kare, savefig ve sentetik yaş histogramı uyarlamadır. Scatter/box/korelasyon galerisi özgün ek olarak etiketlendi. Kitabın bütün kod bloklarının eksiksiz çoğaltıldığı iddiası yoktur.

00-07: basılı 204 (PDF213) ve 212 (PDF221) görsel incelendi. Iris yükleme kitap uyarlaması; pipeline ve sızıntısız CV özgün genişletmedir. Boston yerine Iris sınıflandırması kullanıldığı açıklandı. API: https://scikit-learn.org/stable/common_pitfalls.html ve https://scikit-learn.org/stable/modules/compose.html (13.12.2026 kontrolü).

00-08: s.222,223,225,232 (PDF231,232,234,241) görsel doğrulandı. Reklam/satış çiftleri kitap verisidir. Eğim 4.814; 4.841 ara yazımı düzeltildi. R² testte negatif olabilir. Boston için kaldırılmış load_boston kullanılmaz; çoklu regresyon özgün ikamedir. Gradyan/Ridge kodu özgün ektir. Resmî kaynak: https://scikit-learn.org/1.0/modules/generated/sklearn.datasets.load_boston.html

00-09: s.255 (PDF264) kredi şeması görsel doğrulandı. figshare dosya40508960 için 13.12.2026 HEAD erişimi DNS hatası verdi. 300 satırlık veri özgün ikamedir; kitabın örnek puanları tekrar üretilmedi. ROC/AUC özgün genişletmedir. Kararlı sigmoid için https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.expit.html kontrol edildi.

00-10: basılı264,265,270,272,276 (PDF272,273,278,280,284) görsel incelendi. Golf Tablo10-1 elle aktarıldı ve 9/5 sınıf dağılımı test edildi. Çok dallı ID3 hesabı ile sklearn CART/OHE ağacı ayrıldı. Gini kazancında erken yuvarlama yerine 0.11632653 kullanıldı. Iris CV/budama uygulaması özgün ektir.

00-11: s.297,299,300 (PDF305,307,308) görsel incelendi. Iris uygulaması kitap uyarlamasıdır. n_jobs kaldırıldı, n_init açık belirtildi. Manuel Lloyd, silhouette değerlendirmesi ve Ward kodu özgün genişletmedir; hiyerarşik konu ROADMAP gereğidir. Resmî API: https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html

00-12: s.304-306 (PDF312-314) görsel incelendi. Tablo12-1 beş sepeti doğrulandı. s.305 2/3=0.6 hatası 0.666667 olarak düzeltildi. 0.6 destek eşiğinde üçlü adayın desteği0.4 olup elenir. Apriori Python kodu ve lift özgün genişletmedir; Orange GUI yeniden uygulanmış sayılmaz.
