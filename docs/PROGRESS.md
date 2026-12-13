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
