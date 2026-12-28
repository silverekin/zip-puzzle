<!-- Prompt 1 -->

# Görev: Zip bulmaca oyununun oynanabilir ilk sürümü (Python + pygame)

EE 103 (Introduction to Programming) dersinin bonus projesini yapıyoruz. Bu mesajda hedef, 3 bölümle baştan sona oynanabilen çalışan bir sürüm. Kalan bölümler ve README sonraki mesajlarda gelecek, şimdi yapma.

## Çalışma şekli

- Bana soru sorma ve ara onay bekleme. Belirsiz bir nokta olursa en basit makul seçeneği uygula ve raporda yaz.
- İşi tek seferde bitir: kur, yaz, test et, hataları düzelt, commit at.
- GitHub'a push etme, uzak repo oluşturma. Yalnızca bu proje klasöründe çalış.
- En sonda aşağıdaki formatta rapor ver. Bu raporu, sonraki adımı planlayan başka birine ileteceğim; konuşmayı görmeden anlayabilmeli.

## Oyunun kuralları

Kare ızgarada bazı hücrelerde 1, 2, ..., k sayıları var. Oyuncu tek ve kesintisiz bir yol çizer:

- Yol 1'de başlar, sayılardan sırayla geçer, k'de biter.
- Yalnızca yukarı, aşağı, sola ve sağa gidilir.
- Her hücre tam olarak bir kez doldurulur.

## Dosyalar

- `logic.py`: oyun mantığı. pygame import edilmez.
- `levels.py`: bölümlerin verisi.
- `main.py`: pygame penceresi, çizim, fare ve klavye.
- `test_logic.py`: assert testleri, `python test_logic.py` ile çalışır. pytest kullanma.
- `requirements.txt`, `.gitignore` (sanal ortam klasörü dahil)
- `CLAUDE.md`: bu mesajdaki kuralların kısa özeti.
- `PROMPTS.md`: bu mesajın tamamı, değiştirilmeden. Sonraki mesajlarımı da buraya ekle.

## Veri yapısı

- Hücre: `(row, col)` tuple'ı, 0'dan başlar.
- `path`: hücre listesi. Bölüm açılınca 1'in hücresi hazır eklenir, liste hiç boş kalmaz.
- `level`: `size` ve `numbers` içeren sözlük.

`levels.py` içinde tam olarak bu üç bölüm olsun. Çözülebilir oldukları doğrulandı, sayıları değiştirme:

```python
LEVELS = [
    {"size": 4, "numbers": {(1, 3): 1, (1, 2): 2, (2, 0): 3, (3, 2): 4}},
    {"size": 4, "numbers": {(3, 3): 1, (2, 0): 2, (1, 3): 3, (0, 2): 4, (0, 1): 5}},
    {"size": 5, "numbers": {(0, 2): 1, (0, 0): 2, (1, 2): 3, (2, 0): 4, (3, 2): 5, (0, 4): 6}},
]
```

Testte kullanman için 1. bölümün çözümü (oyunda gösterme):

```python
[(1, 3), (0, 3), (0, 2), (1, 2), (1, 1), (0, 1), (0, 0), (1, 0),
 (2, 0), (3, 0), (3, 1), (2, 1), (2, 2), (2, 3), (3, 3), (3, 2)]
```

Bölüm sayısını kodda sabit yazma, `len(LEVELS)` kullan. Sonra yeni bölümler eklenecek.

## Mantık fonksiyonları

İsimler ve parametreler ödevde verildi, aynen koru:

- `is_adjacent(a, b)`: iki hücre yukarı, aşağı, sol veya sağ komşuysa True. Çapraz veya aynı hücre False.
- `can_move(path, cell, level)`: yol bu hücreye uzatılabiliyorsa True. Hücre ızgara dışındaysa, yolun son hücresine komşu değilse, zaten yoldaysa veya sırası gelmemiş bir sayıysa False.
- `is_solved(path, level)`: bütün hücreler tam bir kez doluysa, bütün adımlar komşuysa, sayılar sıradaysa ve yol 1'de başlayıp k'de bitiyorsa True. Kayıtlı çözümle karşılaştırma yapma.

Diğer sayılar geçildiyse k'ye erken girmek serbest; bütün hücreler dolmadığı için bulmaca çözülmüş sayılmaz. Geri alma `can_move` içinde değil, `main.py` içinde ele alınır.

Bu fonksiyonları videoda satır satır anlatacağım. Giriş dersi seviyesinde yaz: yalnızca `if`, `for`, liste, sözlük ve fonksiyon. Sınıf, lambda, comprehension, `all()`/`any()` ve sıkıştırılmış tek satırlık ifadeler kullanma. Değişken adları açık, yorumlar kısa olsun.

## Oynanış

- Yol hem fareyle sürükleyerek hem hücreye tıklayarak uzatılır.
- Bir önceki hücreye dönmek son adımı geri alır. Sürükleyerek geriye gidince adımlar sırayla geri alınır.
- Fare hızlı hareket edince pygame aradaki hücreleri atlayabilir; iki fare konumu arasındaki hücreleri de sırayla işle.
- R tuşu mevcut bölümü baştan başlatır.
- Bölüm çözülünce yaklaşık 1,5 saniye "Solved!" görünür, sonra sonraki bölüm açılır. Bu sırada pencere donmaz ve yol değişmez. `time.sleep` veya `pygame.time.wait` kullanma.
- Son bölümden sonra kısa bir bitiş ekranı görünür.
- Pencere her an kapatılabilir.

## Görünüm

Sade ve temiz: açık arka plan, belirgin ızgara, daire içinde sayılar, hücre merkezlerinden geçen kalın ve yuvarlak köşeli yol çizgisi, dolu hücrelerde hafif renk. Üstte bölüm numarası, altta kısa kontrol bilgisi. Izgara, bölüm boyutundan bağımsız olarak pencereye sığsın. Kod, yorumlar ve ekran yazıları İngilizce.

Reklam, ses, skor, hesap, ipucu, hayvan tasarımı veya istemediğim başka özellik ekleme. MeowZip'in görsellerini kopyalama.

## Kurulum ve doğrulama

1. Proje klasöründe sanal ortam oluştur, pygame'i kur ve import edildiğini doğrula. Python sürümüm pygame ile uyumsuzsa bilgisayarımda yüklü uyumlu başka bir sürüm ara. Yoksa sisteme bir şey kurma, durumu rapora yaz.
2. Üç fonksiyonun her biri için en az 3 `assert` yaz. Şunları da kapsa: çapraz hücre, ızgara dışı, yoldaki hücre, sırası gelmemiş sayı, eksik ızgara, 1. bölümün doğru çözümü. Testleri çalıştır.
3. Oyunu pencere açmadan (`SDL_VIDEODRIVER=dummy`) sahte fare ve klavye olaylarıyla dene: 1. bölümü çöz, sonraki bölüme geçişi, geri almayı ve R tuşunu kontrol et. Bir ekran görüntüsü kaydedip görünümü incele. Bu deneme dosyalarını commit'e ekleme.
4. Git reposu yoksa başlat ve çalışan hâli commit'le.

Çalıştırmadığın bir şey için "çalışıyor" deme.

## Rapor formatı (Türkçe)

1. **Durum:** bitti / kısmen bitti / takıldı
2. **Oyunu çalıştırma komutu:** kopyalayıp yapıştırabileceğim hâliyle
3. **Ortam:** işletim sistemi, Python ve pygame sürümü
4. **Test sonuçları:** çalıştırdığın komutlar ve gerçek çıktıları
5. **Denenemeyenler ve bilinen sorunlar**
6. **Kendi verdiğin kararlar**
7. **`logic.py` dosyasının tam içeriği**
8. **Dosya listesi ve son commit**
