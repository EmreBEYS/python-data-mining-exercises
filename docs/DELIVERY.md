# İlk beş sprint: uygulama teslim raporu

Tarih: 12 Aralık 2026. Geliştirici: Emre Kul.

Hedef depo: https://github.com/EmreBEYS/python-data-mining-exercises

## Teslim edilen kapsam

| Ölçüt | Gerçek sonuç |
|---|---:|
| Notebook | 12 |
| Çalıştırılmış kod hücresi | 69 / 69 |
| Notebook hücre hatası | 0 |
| Uygulama grubu | 57 |
| Kitap uyarlaması | 38 |
| Kitaptaki işlemler, özgün ikame veriyle | 10 |
| Özgün ek uygulama | 9 |
| Ham / işlenmiş CSV veri seti | 2 / 2 |
| Pytest | 31 başarılı, 0 başarısız |
| Syntax kontrolü | compileall başarılı |

Sayım birimi ayrı bir konuya ait ilişkili kod bloklarının oluşturduğu gruptur;
tek tek print satırları ayrıca örnek sayılmaz. Sayfa ve notebook eşleşmeleri
[envanterde](EXERCISE_INDEX.md), veri kökenleri [veri belgesinde](DATASETS.md) bulunur.

## Sprint durumu

| Sprint | Uygulama | Doğrulama | Açık kalan |
|---|---|---|---|
| 00-01 | Giriş, ortam, CI, dokümantasyon | 1 notebook, başlangıçta 2 test | Yerel Jupyter arayüz açılışı test edilmedi; temiz kurulum CI kapsamında |
| 00-02 | Türler, fonksiyonlar, listeler, modüller, dosyalar | 3 notebook, toplam 11 test | Dış Practice Python 1/6 soru metinleri PDF'de yok |
| 00-03 | İstatistik, uzaklık, eksik veri, aykırı, kodlama, ölçekleme | 3 notebook, toplam 23 test | Adult indirmesi ve gerçek Titanic sonuçları doğrulanmadı |
| 00-04 | Diziler, matrisler, kopyalar, dosyalar, performans | 2 notebook, toplam 27 test | Yerelde uygulama kapsamı tamamlandı |
| 00-05 | Pandas yapıları, seçim, temizleme, analiz ve I/O | 3 notebook, toplam 31 test | Basılı 142-144 yok; yerel openpyxl yok, normal Excel yolu uzak CI kapsamında |

İlk beş sprint için **tam ve eksiksiz kitap kapanışı iddia edilmez**. Mevcut
kaynakta görülen örnek grupları uygulanmıştır; eksikler ve ikameler açık etiketlidir.
Basılı 104 taramada yoktur; içerik taşıyıp taşımadığı doğrulanamadı.

## Çalıştırma ortamı ve teknik sorunlar

Windows / Python 3.14.7 üzerinde system-site-packages kullanan sanal ortamla
çalıştırıldı. Gerçek paket sürümleri outputs/results/environment.json içindedir.
MacOS ve Linux'ta yerel yürütme yapılmadı. CI Windows/macOS/Linux ve Python
3.11/3.12 için çalıştırılır. Temiz kurulum ve platform doğrulama sonuçları [PR kontrollerinde](PUBLICATION.md) kayıtlıdır.

İlk yürütmelerde bütün hücreler kaydedildikten sonra Windows/ZMQ kapanışında
3221225480 çıkış kodu görüldü. Çalıştırıcı Windows'ta Selector olay döngüsünü
kullanacak şekilde düzeltildi. Düzeltme sonrası giriş notebook'u tekrar çalıştırıldı,
NOTEBOOK_RUN_COMPLETE ve gerçek alt süreç çıkış kodu 0 doğrulandı.
Bu politika Python 3.14'te kullanım dışı bırakma uyarısı verir; proje kurulum hedefi
3.11/3.12'dir. Python 3.16 desteği bu teslimin kapsamına girmez.

Pip üzerinden openpyxl/Notebook kurulumu bu ortamda başarısız oldu. Excel için
normal Pandas to_excel/read_excel yolu koda konuldu. Yerel çalıştırmada özgün
düz XLSX yedeği üretildi; ZIP bütünlüğü, XML, satır sayısı ve hücre içeriği kontrol
edildi. Yerel Excel uygulamasında görsel açılış ve yerel openpyxl roundtrip başarılı sayılmadı. Uzak CI openpyxl kurarak notebook'un normal Pandas Excel yolunu çalıştırır.
XLSX yedeği yalnız düz tabloları destekler; tarih hücreleri metin olarak yazılır.

İki grafik SVG olarak üretildi ve eşdeğer raster önizlemeleri görsel incelendi.
Özgün NumPy ölçümü: 100000 eleman, 5 tekrar, tekrar başına 20 işlem.
Medyan Python süresi yaklaşık 4.917 ms, NumPy 0.0723 ms; bu koşuda yaklaşık
68 kat oran ölçüldü. Sonuç donanım ve yüke bağlıdır, genel hız garantisi değildir.

## Git ve yayın

Beş sprint, ayrı dallar ve Conventional Commits ile GitHub'a aktarılır; her sprint
kendi PR'si üzerinden testlerden sonra main ile birleştirilir. PR ve CI bağlantıları
[yayın kaydında](PUBLICATION.md) bulunur. Bu dosya son sprintin içeriğidir;
en güncel birleştirme durumu GitHub'daki PR durumundan doğrulanabilir.
Release yayımlanmaz.

Yerelde ilk hazırlanan tarihçe archive/local-* dallarında korunur. Uzak commit
nesneleri SHA-1 içerik doğrulamasıyla içeri alınarak çalışma deposu GitHub
tarihçesine eşitlenir. Sonuç `git log --oneline --graph --all` ile incelenebilir.

## Sprint 00-06 hazırlığı

Matplotlib/Seaborn bağımlılıkları ve şekil çıktı dizini hazırdır. İçindekilerde
00-06 için basılı 145-188 belirlenmiştir; bölümün gövde sayfaları mevcut PDF'de
yoktur. Kaynağın devamı gelmeden bu bölümün kitap örnek envanteri çıkarılamaz.
v1.0.0 release yalnız 13 sprint tamamlandığında planlanmaktadır.
