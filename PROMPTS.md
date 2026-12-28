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

<!-- Prompt 3 -->

# Görev 3: Panda teması, ana menü ve bitiş ekranı

Oyun çalışıyor (commit `0bdb3ea`). Şimdi kuralları değiştirmeden ona bir tema, ana menü ve güzel bir son ekliyoruz.

Çalışma şekli aynı: soru sorma, tek seferde bitir, test et, commit at. **GitHub'a push etme, uzak repo oluşturma, git kullanıcı ayarlarına ve eski commit'lere dokunma.** Bu mesajı değiştirmeden `PROMPTS.md` dosyasına ekle.

## 0. Sade sürümü koru

Ödev metni "animal designs" gibi bulmacayla ilgisiz özelliklerin atlanabileceğini söylüyor. Tema istenmezse sade sürüme dönebilmeliyiz:

1. `0bdb3ea` commit'ine `simple-version` etiketi koy.
2. `panda-theme` dalını aç ve bütün işi orada yap. `main` dalına dokunma, birleştirme yapma.
3. Son commit `0bdb3ea` değilse veya uzak repo varsa mevcut durumdan devam et ve bunu raporda belirt.

## 1. Değişmeyecekler

- `logic.py`, `levels.py` ve `test_logic.py` aynen kalır.
- Sürükleme, tıklama, geri alma, sayı sırası, R tuşu ve Restart düğmesi aynı davranır.
- Çözülünce ekranda "Solved!" yazısı görünür ve sonraki bölüm kendiliğinden açılır.
- Süs, okunaklılığın önüne geçmez: sayılar, yol ve boş hücreler her bölümde ilk bakışta ayırt edilir.

## 2. Hikâye ve ekran metinleri

Küçük panda Bao, aç ailesi için eski bir tapınağın bahçesinden bambu topluyor. Hikâye oyunun kuralını da açıklıyor: bahçedeki her taşa tam bir kez basılmalı.

Oyunun adı: **Bao's Bamboo Garden**

Ana menü metni:

> Winter was long, and Bao's family is hungry.
> Behind the old temple lie ten quiet bamboo gardens.
> The gardener lets Bao in, with one rule:
> "Follow the numbers, and step on every stone just once."

Bitiş ekranı metni:

> Ten gardens, one very full family.
> Thank you for helping Bao!

## 3. Ekranlar

Üç ekran olsun: `menu`, `game`, `ending`. Hangisinin açık olduğunu basit bir değişkenle tut.

**Ana menü**
- Oyunun adı, hikâye, arkada bahçe manzarası ve Bao.
- `Start Game` düğmesi 1. bölümden başlatır, `Quit` oyunu kapatır.
- Yarım kalmış oyun varsa `Continue` düğmesi de görünür ve aynı bölüme, çizilmiş yolla birlikte döner. İlerlemeyi dosyaya kaydetme.

**Oyun**
- Bölüm numarası, `Restart` ve `Menu` düğmeleri, kısa kontrol bilgisi. Esc de menüye döner.

**Bölüm sonu**
- Önce tamamlanan yol yaklaşık 0,7 saniye görünür.
- Sonra yaklaşık 2,3 saniye "Solved!" yazısıyla bambu yiyen Bao çıkar: ağzı oynasın, elindeki bambu kısalsın.
- Bu sırada tahta, R, Restart ve Menu çalışmaz; pencere donmaz ve kapatılabilir. Pandanın göründüğü bölümde tıklamak doğrudan sonraki bölüme geçirir. Bu tıklama yeni bölümde yol çizmesin.
- 10. bölümde de aynı animasyon oynar, ardından bitiş ekranı açılır.

**Bitiş ekranı**
- Bambuların arasında oturan, karnı tok ve mutlu panda ailesi: anne, baba, Bao ve bir yavru. Boyutları ve duruşları farklı olsun, yuvarlak karınlar ve gülen gözlerle. Hafif bir nefes alma hareketi ve yavaşça düşen yapraklar yeterli.
- `Play Again` (1. bölümden), `Main Menu` ve `Quit` düğmeleri.

Bütün düğmeler aynı düğme fonksiyonunu kullansın.

## 4. Görünüm

**Atmosfer:** sakin bir Japon tapınağı bahçesi. Tırmıklanmış açık renk kum, yosunlu taşlar, taş fener, arka planda tapınak çatısı, kenarlarda bambu. Yumuşak, doğal renkler. Süsler tahtanın dışında kalsın.

**Pencere:** 960×720 piksel, sabit boyutlu. Tahta ortada, süsler yanlarda.

**Tahta:** hücreler hafif yuvarlak köşeli bahçe taşları. Yol, belirgin ve kalın bir yosun yeşili şerit; geçilen taşların rengi de hafifçe değişsin.

**Bao:** yolun ucundaki hücrede durur ve yol uzadıkça ilerler. Geçiş kısa ve yumuşak olabilir, ama girdiyi geciktirmesin.

**Bambular:** sayılı her hücrede bambu ve okunaklı bir sayı etiketi. Bao oradan geçince bambu yenmiş, kısa bir köke dönüşsün; geri alınca eski hâline gelsin. Sayı her durumda okunsun, Bao aynı hücredeyken bile.

**Her bölümün bambusu farklı:** renk, desen veya biçimle ayrılsın; sahnenin tonu da hafifçe değişsin.

| Bölüm | Bambu | Sahne |
|---|---|---|
| 1 | Taze yeşil filizler | Sabah |
| 2 | Klasik yeşil, uzun yapraklı | Gündüz |
| 3 | Altın sarısı | Güneşli |
| 4 | Sarı üzerine yeşil çizgili | İlkbahar, düşen pembe yapraklar |
| 5 | Mavi-gri | Sisli |
| 6 | Şişkin boğumlu | Yağmur sonrası |
| 7 | Kızıl | Sonbahar |
| 8 | Siyah saplı, yeşil yapraklı | Gün batımı |
| 9 | Karlı | Kış |
| 10 | Hafifçe parlayan, ay ışığı renginde | Gece |

**Çizim kuralları**
- Bütün görseller pygame ile kodda çizilsin. İnternetten görsel, yazı tipi veya ses indirme; ses ekleme. MeowZip'e veya bilinen bir panda karakterine benzetme.
- Kenarlar pürüzsüz olsun: büyük boyutta çizip `pygame.transform.smoothscale` ile küçült.
- Değişmeyen çizimleri bir kez hazırlayıp sakla; oyun akıcı kalsın.

## 5. Dosyalar

- `main.py`: ana döngü, ekranlar arası geçiş, fare ve klavye.
- `art.py`: panda, bambu, bahçe ve düğme çizimleri.
- `theme.py`: renkler, 10 bölümün bambu ve sahne ayarları, metinler.

Bambuları 10 ayrı fonksiyonla değil, `theme.py` içindeki ayarları kullanan ortak bir çizim fonksiyonuyla yap. Kod giriş dersi seviyesinde, kısa fonksiyonlu ve anlaşılır olsun. Yeni kütüphane ekleme.

README'yi güncelle: oyunun yeni adı, menü ve kontroller, dosyalar, görsellerin kodla çizildiği, yeni ekran görüntüsü. README'ye yazar adı ekleme.

## 6. Doğrulama

1. `test_logic.py` testlerini çalıştır. `git diff simple-version -- logic.py levels.py test_logic.py` boş olmalı.
2. Penceresiz modda sahte olaylarla dene:
   - Menüden başlayıp 10 bölümü çöz, bitiş ekranına ulaş.
   - `Continue`, `Quit`, `Play Again`, `Main Menu` ve Esc'i dene.
   - Restart, R, geri alma ve hızlı sürüklemenin hâlâ çalıştığını kontrol et.
   - Bölüm sonunda tıklayıp geçince yeni bölümün yolunda yalnızca 1'in hücresi olmalı.
3. Şu görüntüleri `previews/` klasörüne kaydet ve klasörü `.gitignore` dosyasına ekle:
   - `menu.png`, `solved.png`, `ending.png`
   - `levels.png`: 10 bölümün yarım çizilmiş yolla görüntüsü, tek resimde yan yana
4. Görüntüleri aç ve eleştirel gözle incele. Pandalar gerçekten panda gibi ve sevimli mi, aile bir arada iyi duruyor mu, 10 bambu birbirinden ayrılıyor mu, sayılar 7x7 bölümlerde okunuyor mu, taşan veya üst üste binen bir şey var mı? Beğenmediğini düzeltip yeniden bak; en az iki tur yap.
5. Kare hızını ölç, 60 FPS'e yakın olmalı.

Çalıştırmadığın bir şey için "çalışıyor" deme. Geçici betikleri commit'e ekleme.

## Rapor formatı (Türkçe)

1. **Durum:** bitti / kısmen bitti / takıldı
2. **Çalıştırma komutu**
3. **Sade sürüme dönme komutu**
4. **Test sonuçları:** komutlar ve gerçek çıktıları, kare hızı
5. **Görsel inceleme:** her turda neyi beğenmeyip düzelttiğin, hâlâ zayıf duran yerler
6. **Bilinen sorunlar ve denenemeyenler**
7. **Kendi verdiğin kararlar**
8. **`previews/` klasörünün tam yolu**
9. **Dosya listesi, dal adı ve son commit**

<!-- Prompt 4 -->

Görev 4: Sayı etiketlerini düzelt. panda-theme dalında çalış, push etme, soru sorma. Bu mesajı PROMPTS.md dosyasına ekle.

Sorun: Sayı etiketleri hücrenin sol üst köşesinden komşu hücrelere taşıyor. Bambu yenince sayının hangi hücreye ait olduğu anlaşılmıyor.

İstenen: Etiketin tamamı kendi hücresinin sınırları içinde kalsın. Bambu, yenmiş kök, yol ve Bao hücredeyken de sayı okunsun; Bao'nun yüzünü kapatmasın. Gerekirse etiketi, bambuyu veya Bao'yu biraz küçült ya da kaydır.

logic.py, levels.py, test_logic.py ve oynanışı değiştirme. Testleri çalıştır, previews/ görsellerini ve README ekran görüntüsünü yenile. 4x4 ve 7x7 bölümleri görüntüden kontrol et, sonra commit at.

Rapor (Türkçe, kısa): ne değişti, test çıktısı, kalan sorunlar, son commit.

<!-- Prompt 5 -->

Önceki sohbet silindi, bu projeye yeni bir oturumda devam ediyorsun. Başlamadan önce CLAUDE.md, README.md ve PROMPTS.md dosyalarını oku, `git status`, `git branch -a` ve `git log --oneline --all` çıktılarına bak.

Durum: EE 103 bonus projesi, Python + pygame ile Zip bulmacası (Bao's Bamboo Garden). Oyun bitti ve test edildi. `panda-theme` dalında temalı son sürüm (son commit 5186834), `main` dalında ve `simple-version` etiketinde sade sürüm (0bdb3ea) var. Sanal ortam `.venv` klasöründe. Henüz hiçbir şey GitHub'a yüklenmedi.

Gördüğün durum bununla uyuşmuyorsa hiçbir şeyi değiştirmeden dur ve farkı yaz. Uyuşuyorsa aşağıdaki görevi uygula.

# Görev 5: README'yi tamamla ve GitHub'a yükle

Oyun tamam (`panda-theme` dalı, son commit `5186834`). Projeyi GitHub'da `silverekin` hesabında **herkese açık** bir repo olarak yayımlamana izin veriyorum. İzin yalnızca bu repo ve aşağıdaki adımlar için geçerli. Oyun kodunu değiştirme. Soru sorma; aşağıdaki "dur" koşullarından biri oluşursa yayımlamadan dur ve rapora yaz.

## 1. Kontrol

1. `gh api user --jq .login` çıktısı `silverekin` olmalı. **Değilse dur.** Hesaplar arasında kendin geçiş yapma.
2. Commit'lenmemiş değişiklik olmamalı, uzak repo tanımlı olmamalı. **Varsa dur.**
3. `test_logic.py` testlerini çalıştır. **Başarısızsa dur.**
4. Proje klasörünün dışına bütün dalları ve etiketleri içeren bir yedek al (`git bundle create ... --all`).

## 2. README ve commit

1. Bu mesajı değiştirmeden `PROMPTS.md` dosyasına ekle.
2. README'de tanıtım paragrafından sonra şu satırı ekle: `Author: Ekin (silverekin)`
3. README'nin `AI usage` bölümüne şu cümleyi ekle: `The narration draft and the editing of the demo video were also done with Claude.`
4. README'deki dosya listesi, komutlar ve kontroller güncel oyunla uyuşuyor mu bak, eskiyen yer varsa düzelt.
5. Yalnızca bu repo için (`git config --local`) `user.name` değerini `silverekin`, `user.email` değerini `silverekin` hesabının GitHub noreply adresi (`<id>+silverekin@users.noreply.github.com`) yap. Global ayarlara dokunma. Sonra `panda-theme` dalında commit at.

## 3. Eski commit'lerdeki e-posta

Önceki commit'ler `dophin` adıyla, bu bilgisayarın sahibinin git ayarlarıyla atıldı. **Yazar adlarını, tarihleri, mesajları ve sırayı değiştirme.** Yalnızca kişisel e-posta adresi herkese açık görünmesin diye, eski commit'lerdeki yazar ve committer e-postasını aynı kişinin noreply adresiyle değiştir: `<id>+ynskhrmn0@users.noreply.github.com`. `<id>` değerini `gh api users/ynskhrmn0 --jq .id` ile al. İşlemi bütün dallara ve `simple-version` etiketine uygula.

Sonra kontrol et: commit sayısı, adlar, tarihler ve mesajlar aynı mı, dosyaların içeriği değişmemiş mi? **Fark varsa yedekten geri dön ve dur.**

## 4. Yayımlama

1. `main` dalını `panda-theme` dalına ileri sar (`git merge --ff-only`). Olmuyorsa dur.
2. Geçmişte token, şifre, `.venv` veya kişisel e-posta kalmadığını kontrol et. **Varsa dur.**
3. `silverekin/zip-puzzle` adında herkese açık repo oluştur. Açıklama: `Zip (Numberlink) puzzle game in Python with pygame - EE 103 bonus project`. Bu adda repo zaten varsa ona dokunma ve dur.
4. `main` dalını ve `simple-version` etiketini push et. Force push kullanma. Push sırasında `gh` oturumunu kullan; bilgisayarda kayıtlı başka bir GitHub hesabı kullanılmasın.

## 5. Yayımdan sonra

1. Repoyu GitHub adresinden geçici bir klasöre klonla, README komutlarıyla kur, testleri çalıştır ve oyunu penceresiz modda birkaç saniye aç.
2. Reponun giriş yapmadan açıldığını, README'nin ve ekran görüntüsünün yerinde olduğunu kontrol et.

## Rapor formatı (Türkçe, kısa)

E-posta adresi veya token yazma.

1. **Durum:** bitti / durdu (nedeni)
2. **Repo bağlantısı**
3. **Kontrol sonuçları:** test çıktısı, temiz klon denemesi, geçmiş karşılaştırması
4. **Commit listesi:** kısa hash, yazar adı, mesaj
5. **Sorunlar**
