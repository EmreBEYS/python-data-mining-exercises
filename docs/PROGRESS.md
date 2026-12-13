# İlerleme

Son uygulama: 00-05. Uygulama grubu: 57.
Kitap uyarlaması: 38;
ikame veri üzerinde kitap işlemi: 10;
özgün ek: 9.

Kaynak dosyası 150 görüntü içerir, basılı 141. sayfada biter. Basılı 104 ve 142-144
mevcut değildir. 00-05 bu nedenle kaynak doğrulaması açısından kısmi kalır.
Gerçek Titanic, Adult ve employees veri dosyaları temin edilmedi.

Yerel doğrulama sonuçları her sprintin teknik raporuna, uzak CI sonuçları GitHub PR'sine yazılır.
macOS çalıştırılması yapılmadan destek testi başarılı sayılmaz.
İlk beş sprintin yerel teslimi: 12 notebook, 69/69 yürütülmüş kod hücresi,
0 hücre hatası, 31 başarılı/0 başarısız pytest testi. Windows çalıştırıcısının
Selector düzeltmesi sonrası alt süreç çıkış kodu 0 doğrulandı.

GitHub aktarımı kullanıcı onayıyla başladı. Beş sprintin PR ve CI bağlantıları [yayın kaydındadır](PUBLICATION.md).
Kaynak eksikleri nedeniyle özellikle 00-05 tamamen kapatılmış sayılmaz.
Ayrıntılı kapsam ve kalan işler [teslim raporundadır](DELIVERY.md).

## Sprint 00-06

Yedi grafik, dosyaya kayıt, Pearson korelasyonu ve sentetik histogram doğrulandı.

Yerel Windows / Python 3.14.7: 32 başarılı, 0 başarısız test; 13 notebook baştan sona yürütüldü. Syntax kontrolü geçti. Python 3.11/3.12 ve diğer işletim sistemlerinin kanıtı uzak CI kaydındadır.

## Sprint 00-07

Iris, X/y ayrımı, tabakalı eğitim/test, üç ölçekleme yaklaşımı, Pipeline ve beş katlı CV tamamlandı.

Yerel Windows / Python 3.14.7: 34 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 14 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.

## Sprint 00-08

Basit/çoklu EKK, dört hata metriği, gerçek/tahmin grafiği, gradyan azalması ve Ridge tamamlandı.

Yerel Windows / Python 3.14.7: 40 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 15 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.

## Sprint 00-09

Kararlı sigmoid, ikili sınıflandırma, olasılıklar, confusion matrix, dört sınıflandırma metriği ve ROC/AUC tamamlandı.

Yerel Windows / Python 3.14.7: 43 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 16 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.

## Sprint 00-10

Golf tablosu, entropi, Gini, Information Gain, CART görseli, derinlik seçimi ve budama tamamlandı.

Yerel Windows / Python 3.14.7: 48 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 17 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.

## Sprint 00-11

Manuel/sklearn K-Means, merkez güncelleme, boş küme, yakınsama sınırı, elbow, silhouette ve Ward dendrogramı tamamlandı.

Yerel Windows / Python 3.14.7: 53 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 18 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.

## Sprint 00-12

Apriori, frequent itemsets, market basket, support/confidence/lift ve bağımsız tam tarama doğrulaması tamamlandı.

Yerel Windows / Python 3.14.7: 59 başarılı, 0 başarısız test. Yeni notebook bu sprintte baştan sona yürütüldü; koleksiyonda 19 yürütülmüş notebook bulunur. Tüm koleksiyon altı ortamda CI ile tekrar yürütülür. Syntax kontrolü geçti. Uzak kanıt PUBLICATION.md içindedir.
