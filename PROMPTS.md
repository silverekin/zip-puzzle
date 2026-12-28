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

<!-- Prompt 2 -->

# Görev 2: 10 bölüm, Restart düğmesi, README ve ödev şartlarının kontrolü

İlk sürüm tamam (commit `729edde`). Şimdi oyunu ödevin istediği hâle getiriyoruz. Çalışma şekli aynı: soru sorma, tek seferde bitir, test et, commit at, GitHub'a push etme. Bu mesajı değiştirmeden `PROMPTS.md` dosyasına ekle.

`logic.py` dosyasını değiştirme. İçinde gerçek bir hata bulursan düzeltmek yerine rapora yaz.

## 1. Bölümler

`levels.py` içindeki `LEVELS` listesini tam olarak buna çevir. İlk üç bölüm aynı, yedi yeni bölüm var. Hepsinin tek çözümü olduğu doğrulandı, sayıları değiştirme:

```python
LEVELS = [
    {"size": 4, "numbers": {(1, 3): 1, (1, 2): 2, (2, 0): 3, (3, 2): 4}},
    {"size": 4, "numbers": {(3, 3): 1, (2, 0): 2, (1, 3): 3, (0, 2): 4, (0, 1): 5}},
    {"size": 5, "numbers": {(0, 2): 1, (0, 0): 2, (1, 2): 3, (2, 0): 4, (3, 2): 5, (0, 4): 6}},
    {"size": 5, "numbers": {(4, 0): 1, (1, 2): 2, (0, 4): 3, (0, 2): 4, (1, 1): 5, (3, 3): 6}},
    {"size": 5, "numbers": {(2, 2): 1, (0, 0): 2, (4, 1): 3, (0, 2): 4, (4, 2): 5}},
    {"size": 6, "numbers": {(2, 5): 1, (5, 3): 2, (5, 1): 3, (0, 1): 4, (1, 0): 5, (1, 3): 6, (2, 2): 7, (1, 1): 8}},
    {"size": 6, "numbers": {(3, 4): 1, (0, 5): 2, (5, 1): 3, (1, 1): 4, (3, 3): 5, (0, 2): 6, (2, 0): 7}},
    {"size": 6, "numbers": {(5, 5): 1, (3, 2): 2, (5, 1): 3, (4, 5): 4, (1, 0): 5, (0, 3): 6, (2, 5): 7}},
    {"size": 7, "numbers": {(1, 3): 1, (1, 6): 2, (1, 2): 3, (0, 0): 4, (3, 0): 5, (6, 5): 6, (4, 0): 7, (6, 4): 8, (4, 3): 9, (5, 1): 10}},
    {"size": 7, "numbers": {(6, 2): 1, (6, 5): 2, (3, 1): 3, (6, 1): 4, (1, 0): 5, (3, 6): 6, (1, 5): 7, (0, 2): 8, (3, 5): 9}},
]
```

4-10. bölümlerin çözümleri. Yol 1'in hücresinden başlar; U yukarı, D aşağı, L sol, R sağ. Bunları yalnızca doğrulamada kullan, oyun koduna ekleme:

```
4: RRRRUULLURRULLLLDRDLDRRR
5: LUULDDDDRURRUULURRDDDDLL
6: DDDLLLLLURRRRUUURULLLLLDDDRRRUULDLU
7: UUURDDDDDLULDLULDLUURUURDDRUUULLLDD
8: LLLUULDDLUUURRRDDRRULUULLLLURRRRRDD
9: RRRULLLLDLULDDDRURRRRRDDDDLUUULLLDLLDDRRRRUULDLL
10: RRRRULLLLUULDDDLUUUUUURDDRRDDRRRUULURULLLLDRRDDR
```

## 2. "Solved!" yazısı

Yazı şu an tahtanın ortasını kapatıyor. Tahtanın üstündeki boş alana taşı ki tamamlanan yol görünsün. Belirgin olsun ve tahtayla çakışmasın. Süresi ve davranışı aynı kalsın.

## 3. Ekranda "Restart" düğmesi

Bölüm yalnızca R tuşuyla değil, ekrandaki bir düğmeye tıklanarak da yeniden başlatılabilmeli.

- Tahtanın dışına, oyunun görünümüyle uyumlu ve üzerinde "Restart" yazan bir düğme koy. Tahtayla, bölüm numarasıyla, "Solved!" yazısıyla veya kontrol bilgisiyle çakışmasın.
- Düğme ile R tuşu aynı fonksiyonu çağırsın, yeniden başlatma kodunu iki kez yazma.
- Sol tıklamayla çalışsın. Fare üzerine gelince rengi hafifçe değişsin.
- Düğmeye basmak yola hücre eklemesin veya sürükleme başlatmasın. Yol çizerken fare basılı hâlde düğmenin üzerinden geçerse bölüm yeniden başlamasın.
- "Solved!" görünürken R tuşu gibi düğme de çalışmasın. Bitiş ekranında düğme görünmesin.
- Alttaki kontrol bilgisini buna göre güncelle.

## 4. README.md (İngilizce, kısa)

- Oyunun ne olduğu ve kuralları
- Kurulum ve çalıştırma: macOS/Linux ve Windows için komutlar. Python 3.13 öner ve `pygame==2.6.1` için Python 3.15'te hazır paket bulunmadığını yaz.
- Kontroller (Restart düğmesi ve R tuşu dahil)
- Dosya yapısı ve testlerin nasıl çalıştırıldığı
- `AI usage` bölümü: kodu Claude Code'un yazdığını; planlamanın, prompt'ların ve bölüm verilerinin Claude sohbetinde hazırlandığını açıkça belirt. `PROMPTS.md` içindeki gerçek prompt'lardan 3 kısa örnek ver. Türkçeden kısaltılıp çevrildiklerini yaz ve tam metin için `PROMPTS.md` dosyasına bağlantı ver. Prompt uydurma.
- Oyunun bir ekran görüntüsü. Görüntüyü `docs/screenshot.png` olarak kaydet; 6x6 bir bölüm yarım çizilmiş yolla görünsün.

## 5. Doğrulama

1. `test_logic.py` testlerini çalıştır.
2. Geçici bir betikle 4-10. bölümlerin çözümlerini adım adım dene: her adımda `can_move` True, son adımdan önce `is_solved` False, sonda True olmalı.
3. Penceresiz modda sahte fare olaylarıyla 10 bölümü baştan sona çöz ve bitiş ekranına ulaşıldığını kontrol et.
4. Restart düğmesini sahte fare olaylarıyla dene: yarım yolda tıklayınca yol yalnızca 1'in hücresine dönmeli, sürüklerken üzerinden geçince bir şey olmamalı, "Solved!" sırasında çalışmamalı. R tuşunun hâlâ çalıştığını da kontrol et.
5. 7x7 bölümün ve "Solved!" anının ekran görüntülerini incele: sayılar ve Restart düğmesi okunaklı mı, taşma veya çakışma var mı?
6. README'deki macOS komutlarını geçici bir klasöre klonlanmış temiz bir kopyada dene.

Geçici betikleri commit'e ekleme. Çalıştırmadığın bir şey için "çalışıyor" deme.

## Rapor formatı (Türkçe)

1. **Durum:** bitti / kısmen bitti / takıldı
2. **Oyunu çalıştırma komutu**
3. **Ödev şartları tablosu:** her şart için karşılandı mı, hangi dosyada, nasıl doğrulandı
   - Python ve pygame
   - en az 10 bölüm, giderek büyüyen ızgaralar
   - sürükleme veya tıklama, yalnızca boş komşu hücreye hareket
   - önceki hücreye dönünce geri alma
   - sayılara sırayla ulaşma
   - "Solved!" ve sonraki bölüme geçiş
   - R ile yeniden başlatma (ek olarak ekrandaki Restart düğmesi)
   - pygame'siz üç mantık fonksiyonu
   - her fonksiyon için en az 3 `assert`
   - README: çalıştırma, AI aracı, 2-3 örnek prompt
4. **Test sonuçları:** komutlar ve gerçek çıktıları
5. **Bilinen sorunlar ve denenemeyenler**
6. **Kendi verdiğin kararlar**
7. **`README.md` dosyasının tam içeriği**
8. **GitHub hazırlığı:** `gh` yüklü mü, oturum açık mı (`gh auth status`; token gösterme), `git config user.name` ne, `git config user.email` ayarlı mı (adresi yazma)
9. **Dosya listesi ve son commit**
