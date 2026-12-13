# Kaynak incelemesi — v1.0.0

Ana kaynak: Caner Erden, **Python ile Veri Madenciliği**, 2. baskı. Kaynak kullanıcının İndirilenler klasöründeki 295398268 baytlık PDF’sidir. PDF **333 görüntü** içerir. PDF, sayfa taramaları ve OCR metni GitHub’a eklenmez; açıklamalar özgün Türkçe eğitim anlatımıdır.

## Önceki kayıt düzeltmesi

Önceki inceleme ilk 150 görüntüde durmuştu. Bu, PDF’nin gerçek sonu değildi. 13 Aralık 2026’da sayfa sayısı yeniden okundu; içindekiler VII-XII ve basılı 142-144 görsel incelendi. 142-143 CSV/Excel kayıt ve yol işlemleri, 144 bölüm özetidir. Mevcut 00-05 kodu bu işlemleri karşılıyordu; yanlış eksik-sayfa ifadeleri temizlendi. E5-03 özgün uygulama etiketi korunup kaynak referansı güncellendi.

## Kalan bölümlerde görsel kontrol edilen kaynaklar

| Sprint | Basılı sayfa | PDF görüntüsü (1 tabanlı) | Kapsam |
|---|---|---|---|
| 00-06 | 147,166,169,172,177 | 156,175,178,181,186 | Grafik anatomisi, sin/cos/kare, savefig, yaş histogramı, bar, Seaborn |
| 00-07 | 204,212 | 213,221 | Paket veri setleri ve model eğitimi |
| 00-08 | 222,223,225,232 | 231,232,234,241 | EKK formülleri, reklam/satış tablosu, regresyon görseli |
| 00-09 | 255 | 264 | Sigmoid şekli ve kredi şeması |
| 00-10 | 264,265,270,272,276 | 272,273,278,280,284 | Golf tablosu, entropi, kazanç, Gini |
| 00-11 | 297,299,300 | 305,307,308 | Elbow, hiyerarşik konu, Iris/K-Means |
| 00-12 | 304,305,306 | 312,313,314 | Beş sepet, support/confidence, Apriori, Orange anlatımı |
| 00-13 | 311,312,317 | 319,320,325 | Pima şeması ve doğrusal/MLP zaman uygulaması |

Sayfa aralıkları konu referansıdır; aralıktaki bütün sayfaların bütün kodlarının tek tek yeniden üretildiği anlamına gelmez. İlk beş sprintin s.19-141 uygulama envanteri korunmuştur. Basılı 104 önceki incelemede izlenemedi; bu sayfanın içeriği doğrulanmış sayılmaz.

## Kaynakla kapsam uyumu ve ikameler

- Sin/cos/kare ve yaş histogramı, reklam/satış çiftleri, 14 golf gözlemi, Iris kümeleme ve beş sepet kontrol edilen kitap uyarlamalarıdır. Rastgele örneklerde seed eklendi; rastgele basılı çıktının aynısı beklenmez.
- Pipeline, sızıntısız CV, ROC/AUC genişletmesi, manuel Lloyd, silhouette, Ward kodu, Python Apriori ve lift özgün eğitim ekleridir. Konu eşleşmesi kitaptaki bütün programların aynısı olduğu anlamına gelmez.
- Boston load_boston kaldırılmıştır; çoklu regresyonda katsayısı bilinen özgün veri kullanıldı. Boston sayısal sonuçları tekrar üretilmedi.
- Gerçek Adult, Titanic ve employees dosyaları depoda yoktur. Titanic/employees için küçük özgün ikameler kullanılır.
- 13.12.2026’da kredi figshare/40508960, COVID figshare/40508939 ve Pima bit.ly/diabets-csv bağlantılarının yerel erişimi DNS hatası verdi. Kredi 300, diyabet şeması 240 ve zaman serisi 100 özgün kayıttır. Gerçek banka/hasta/Türkiye COVID gözlemleri veya kitabın sonuçları değildir.
- Orange GUI işlemleri Python implementasyonuyla karşılandı; Orange arayüzünün birebir tekrarlandığı iddia edilmez. Practice Python dış bağlantılarındaki soru metinleri ve gerçek veri toplamları doğrulanmış sayılmaz.

## Sayısal ve API düzeltmeleri

- s.223 eğim ara yazımındaki 4.841 yerine toplamlarla doğrulanan **4.814**, sabit terim **171.72** kullanıldı.
- s.225 R² genel olarak 0–1 ile sınırlı değildir; bağımsız testte negatif olabilir.
- s.276 erken yuvarlama yerine Gini bölme sonrası **0.342857**, azalma **0.11632653** hesaplandı.
- s.300 kaldırılmış KMeans n_jobs kullanılmaz; n_init=10 açık belirtilir. Küme numaraları sınıf etiketleri değildir.
- s.305 **2/3 = 0.666667**; 0.6 değil. 0.6 destek eşiğinde 2/5 destekli üçlü küme elenir.
- Standardizasyon dağılımı normale dönüştürmez. Bütün fit işlemleri yalnız eğitimde; CV’de dönüşümler her kat içinde yapılır.

### İlk beş sprintten korunan düzeltmeler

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

## Resmî API başvuruları

13.12.2026 kontrolü; eğitim kodu mevcut API’ye göre düzenlenmiştir.

- https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html
- https://scikit-learn.org/stable/common_pitfalls.html
- https://scikit-learn.org/stable/modules/compose.html
- https://scikit-learn.org/1.0/modules/generated/sklearn.datasets.load_boston.html
- https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html
- https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.expit.html
