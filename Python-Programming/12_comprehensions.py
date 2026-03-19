import math
import sys


"""
=============================================================================
DERS 13: COMPREHENSIONS (Kavrama Ifadeleri)
=============================================================================
Bu ders Python'un en guclu ve en zarif ozelliklerinden biri olan
comprehension'lari kapsar. List, dict, set comprehension'lari ve
generator ifadelerini ogreneceksiniz.

Comprehension = Bir koleksiyonu tek satirda donusturme/filtreleme yontemi

Gercek Hayat Benzetmesi:
    Bir fabrika bant sistemini dusunun. Hammaddeler bant uzerinde ilerler,
    her bir parca donusturulur (mesela boyanir), kalite kontrolden gecer
    (filtreleme) ve sonunda yeni bir kutuya konur. Comprehension tam olarak
    bu islemi tek satirda yapar.
=============================================================================
"""

# ============================================================================
# BOLUM 1: LIST COMPREHENSIONS (Liste Kavrama Ifadeleri)
# ============================================================================
#
# Temel Soz Dizimi:
#   [ifade for eleman in yinelenebilir]
#
# Gercek Hayat Benzetmesi:
#   Bir montaj hattini dusunun:
#   - "for eleman in yinelenebilir" = banttaki her parcayi al
#   - "ifade" = parcayi donustur (boya, kes, sekil ver)
#   - "[...]" = sonuclari yeni bir kutuya koy
#
# Bu, "her eleman icin su islemi yap ve sonuclari listeye koy" demektir.
# ============================================================================

print("=" * 70)
print("BOLUM 1: LIST COMPREHENSIONS")
print("=" * 70)

# --- Ornek 1.1: Kareler ---
# Comprehension ile:
kareler = [x ** 2 for x in range(1, 11)]
print(f"\nKareler (comprehension): {kareler}")

# Ayni isi for dongusu ile yapmak:
kareler_dongu = []
for x in range(1, 11):
    kareler_dongu.append(x ** 2)
print(f"Kareler (for dongusu):   {kareler_dongu}")

# --- Ornek 1.2: Ikiye Katlanmis Sayilar ---
sayilar = [3, 7, 11, 15, 20]

ikiyle_carpilmis = [n * 2 for n in sayilar]
print(f"\nIkiye katlanmis (comprehension): {ikiyle_carpilmis}")

ikiyle_carpilmis_dongu = []
for n in sayilar:
    ikiyle_carpilmis_dongu.append(n * 2)
print(f"Ikiye katlanmis (for dongusu):   {ikiyle_carpilmis_dongu}")

# --- Ornek 1.3: Buyuk Harfe Cevirme ---
meyveler = ["elma", "armut", "cilek", "muz", "kivi"]

buyuk_meyveler = [m.upper() for m in meyveler]
print(f"\nBuyuk harf (comprehension): {buyuk_meyveler}")

buyuk_meyveler_dongu = []
for m in meyveler:
    buyuk_meyveler_dongu.append(m.upper())
print(f"Buyuk harf (for dongusu):   {buyuk_meyveler_dongu}")

# --- Ornek 1.4: String Uzunluklari ---
kelimeler = ["Python", "Java", "C", "JavaScript", "Go"]

uzunluklar = [len(k) for k in kelimeler]
print(f"\nUzunluklar (comprehension): {uzunluklar}")

uzunluklar_dongu = []
for k in kelimeler:
    uzunluklar_dongu.append(len(k))
print(f"Uzunluklar (for dongusu):   {uzunluklar_dongu}")

# ============================================================================
# KOSULLU COMPREHENSION (Filtreleme)
# ============================================================================
#
# Soz Dizimi: [ifade for eleman in yinelenebilir if kosul]
#
# ONEMLI KURAL:
#   - Sadece "if" varsa -> FOR'dan SONRA gelir (filtreleme)
#   - "if-else" varsa -> FOR'dan ONCE gelir (donusturme)
#
# Neden boyle?
#   - "if" tek basina = "sadece bu kosulu saglayanlari al" (filtreleme)
#     Sonuc listesi daha kisa olabilir.
#   - "if-else" = "her eleman icin birini sec" (donusturme)
#     Her eleman bir sonuc uretir, liste ayni uzunlukta kalir.
# ============================================================================

print("\n" + "=" * 70)
print("KOSULLU COMPREHENSION")
print("=" * 70)

# --- Ornek 1.5: Sadece if (Filtreleme) ---
# Cift sayilari filtreleme
cift_sayilar = [x for x in range(20) if x % 2 == 0]
print(f"\nCift sayilar: {cift_sayilar}")

# For dongusu karsiligi:
cift_dongu = []
for x in range(20):
    if x % 2 == 0:
        cift_dongu.append(x)
print(f"Cift (dongu): {cift_dongu}")

# --- Ornek 1.6: 5'ten buyuk sayilari filtreleme ---
veri = [1, 8, 3, 12, 5, 7, 2, 15, 4, 9]
buyukler = [x for x in veri if x > 5]
print(f"\n5'ten buyukler: {buyukler}")

buyukler_dongu = []
for x in veri:
    if x > 5:
        buyukler_dongu.append(x)
print(f"5'ten buyukler (dongu): {buyukler_dongu}")

# --- Ornek 1.7: String filtreleme ---
isimler = ["Ali", "Ayse", "Mehmet", "Ahmet", "Berna", "Asli"]
a_ile_baslayanlar = [isim for isim in isimler if isim.startswith("A")]
print(f"\nA ile baslayanlar: {a_ile_baslayanlar}")

a_dongu = []
for isim in isimler:
    if isim.startswith("A"):
        a_dongu.append(isim)
print(f"A ile baslayanlar (dongu): {a_dongu}")

# --- Ornek 1.8: if-else (Donusturme) ---
# DIKKAT: if-else FOR'dan ONCE gelir!
sayilar_karisik = [-5, 3, -1, 7, -8, 2, 0, -3, 9]

# Negatif sayilari 0 yap, pozitif olanlari tut
pozitif_veya_sifir = [x if x > 0 else 0 for x in sayilar_karisik]
print(f"\nPozitif veya sifir: {pozitif_veya_sifir}")

# For dongusu karsiligi:
poz_dongu = []
for x in sayilar_karisik:
    if x > 0:
        poz_dongu.append(x)
    else:
        poz_dongu.append(0)
print(f"Pozitif veya sifir (dongu): {poz_dongu}")

# --- Ornek 1.9: if-else ile etiketleme ---
notlar = [45, 78, 92, 34, 67, 88, 51, 73]
durumlar = ["Gecti" if n >= 50 else "Kaldi" for n in notlar]
print(f"\nNotlar:    {notlar}")
print(f"Durumlar:  {durumlar}")

durumlar_dongu = []
for n in notlar:
    if n >= 50:
        durumlar_dongu.append("Gecti")
    else:
        durumlar_dongu.append("Kaldi")
print(f"Durumlar (dongu): {durumlar_dongu}")

# --- Ornek 1.10: Cift/Tek etiketleme ---
etiketler = [f"{x}: {'cift' if x % 2 == 0 else 'tek'}" for x in range(1, 11)]
print(f"\nEtiketler: {etiketler}")

# ============================================================================
# IC ICE DONGULER (Nested Loops in Comprehensions)
# ============================================================================
#
# Soz Dizimi: [ifade for x in A for y in B]
# Bu su anlama gelir:
#   for x in A:
#       for y in B:
#           sonuc.append(ifade)
#
# Okuma sirasi: SOLDAN SAGA = DISARIDAN ICERIYE
# ============================================================================

print("\n" + "=" * 70)
print("IC ICE DONGULER")
print("=" * 70)

# --- Ornek 1.11: Tum kombinasyonlar ---
ciftler = [(i, j) for i in range(3) for j in range(3)]
print(f"\nCiftler: {ciftler}")

ciftler_dongu = []
for i in range(3):
    for j in range(3):
        ciftler_dongu.append((i, j))
print(f"Ciftler (dongu): {ciftler_dongu}")

# --- Ornek 1.12: Carpim tablosu (duz liste) ---
carpim = [f"{i}x{j}={i*j}" for i in range(1, 4) for j in range(1, 4)]
print(f"\nCarpim tablosu: {carpim}")

# --- Ornek 1.13: Renkler ve bedenler ---
renkler = ["kirmizi", "mavi", "yesil"]
bedenler = ["S", "M", "L"]
kombinasyonlar = [
    f"{renk}-{beden}" for renk in renkler for beden in bedenler
]
print(f"\nKombinasyonlar: {kombinasyonlar}")

kombinasyonlar_dongu = []
for renk in renkler:
    for beden in bedenler:
        kombinasyonlar_dongu.append(f"{renk}-{beden}")
print(f"Kombinasyonlar (dongu): {kombinasyonlar_dongu}")

# --- Ornek 1.14: Filtrelemeli ic ice ---
# Sadece i != j olan ciftler
farkli_ciftler = [
    (i, j) for i in range(4) for j in range(4) if i != j
]
print(f"\nFarkli ciftler: {farkli_ciftler}")

# ============================================================================
# COMPREHENSION NE ZAMAN KULLANILMAMALI
# ============================================================================
#
# 1. Cok karmasik ifadeler: 3+ satir gerektiriyorsa, for dongusu kullanin
# 2. Yan etkiler (side effects): print(), dosya yazma vb. icin kullanmayin
# 3. Okunabilirligi bozuyorsa: Baskasi okuyamiyorsa, for dongusu kullanin
#
# KOTU ORNEK (kullanmayin):
#   [print(x) for x in range(10)]  # Yan etki! None listesi olusturur.
#
# IYI ORNEK:
#   for x in range(10):
#       print(x)
# ============================================================================

print("\n" + "-" * 70)
print("NE ZAMAN KULLANILMAMALI:")
print("-" * 70)

# KOTU: Anlasilmasi zor
# karmasik = [x**2 + y if x > 0 else -y for x in range(-5, 5)
#             for y in range(3) if (x + y) % 2 == 0]

# IYI: Ayni isi okunabilir sekilde yapmak
sonuc = []
for x in range(-5, 5):
    for y in range(3):
        if (x + y) % 2 == 0:
            if x > 0:
                sonuc.append(x**2 + y)
            else:
                sonuc.append(-y)
print(f"Karmasik islem (dongu ile): {sonuc[:10]}...")


# ============================================================================
# BOLUM 2: DICTIONARY COMPREHENSIONS (Sozluk Kavrama Ifadeleri)
# ============================================================================
#
# Temel Soz Dizimi:
#   {anahtar: deger for eleman in yinelenebilir}
#
# Gercek Hayat Benzetmesi:
#   Bir kutuphane kartoteks sistemi dusunun. Her kitap icin bir fis
#   yaziyorsunuz: kitap adi (anahtar) ve raf numarasi (deger).
#   Dict comprehension, tum fisleri tek satirda olusturur.
# ============================================================================

print("\n" + "=" * 70)
print("BOLUM 2: DICTIONARY COMPREHENSIONS")
print("=" * 70)

# --- Ornek 2.1: Kelime uzunluklari ---
kelimeler = ["Python", "Java", "C", "JavaScript", "Go", "Rust"]
uzunluk_sozlugu = {k: len(k) for k in kelimeler}
print(f"\nKelime uzunluklari: {uzunluk_sozlugu}")

# For dongusu karsiligi:
uzunluk_dongu = {}
for k in kelimeler:
    uzunluk_dongu[k] = len(k)
print(f"Kelime uzunluklari (dongu): {uzunluk_dongu}")

# --- Ornek 2.2: Sayi kareleri sozlugu ---
kare_sozlugu = {n: n**2 for n in range(1, 11)}
print(f"\nKareler sozlugu: {kare_sozlugu}")

# --- Ornek 2.3: Sozluk ters cevirme ---
turkce_ingilizce = {
    "kedi": "cat",
    "kopek": "dog",
    "kus": "bird",
    "balik": "fish"
}
ingilizce_turkce = {v: k for k, v in turkce_ingilizce.items()}
print(f"\nOrijinal:     {turkce_ingilizce}")
print(f"Ters cevirilmis: {ingilizce_turkce}")

# For dongusu karsiligi:
ters_dongu = {}
for k, v in turkce_ingilizce.items():
    ters_dongu[v] = k
print(f"Ters (dongu): {ters_dongu}")

# --- Ornek 2.4: Filtreleme ile dict comprehension ---
notlar = {
    "Ali": 85, "Ayse": 92, "Mehmet": 45,
    "Fatma": 78, "Hasan": 33, "Zeynep": 95
}
gecenler = {k: v for k, v in notlar.items() if v >= 50}
print(f"\nTum notlar: {notlar}")
print(f"Gecenler:   {gecenler}")

gecenler_dongu = {}
for k, v in notlar.items():
    if v >= 50:
        gecenler_dongu[k] = v
print(f"Gecenler (dongu): {gecenler_dongu}")

# --- Ornek 2.5: Karakter frekans sayimi ---
cumle = "mississippi"
frekans = {karakter: cumle.count(karakter) for karakter in set(cumle)}
print(f"\n'{cumle}' icin frekanslar: {frekans}")

# For dongusu karsiligi:
frekans_dongu = {}
for karakter in set(cumle):
    frekans_dongu[karakter] = cumle.count(karakter)
print(f"Frekanslar (dongu): {frekans_dongu}")

# --- Ornek 2.6: Iki listeden sozluk olusturma ---
ogrenciler = ["Ali", "Ayse", "Mehmet", "Fatma"]
puanlar = [85, 92, 78, 95]
ogrenci_puanlari = {
    ogrenci: puan for ogrenci, puan in zip(ogrenciler, puanlar)
}
print(f"\nOgrenci puanlari: {ogrenci_puanlari}")

# --- Ornek 2.7: Degerleri donusturme ---
fiyatlar_tl = {"ekmek": 10, "sut": 25, "peynir": 80, "zeytin": 45}
# %20 zam uygula
zamli_fiyatlar = {urun: fiyat * 1.20 for urun, fiyat in fiyatlar_tl.items()}
print(f"\nEski fiyatlar: {fiyatlar_tl}")
print(f"Zamli fiyatlar: {zamli_fiyatlar}")


# ============================================================================
# BOLUM 3: SET COMPREHENSIONS (Kume Kavrama Ifadeleri)
# ============================================================================
#
# Temel Soz Dizimi:
#   {ifade for eleman in yinelenebilir}
#
# DIKKAT: Dict comprehension ile karistirmayin!
#   {x: y ...} = dict comprehension (iki nokta var)
#   {x ...}    = set comprehension  (iki nokta yok)
#
# Gercek Hayat Benzetmesi:
#   Bir siniftaki ogrencilerin dogum yillarini topluyorsunuz.
#   Ayni yil birden fazla kez gelse bile, kumeye sadece bir kez eklenir.
#   Otomatik tekillesme!
# ============================================================================

print("\n" + "=" * 70)
print("BOLUM 3: SET COMPREHENSIONS")
print("=" * 70)

# --- Ornek 3.1: Tekil kareler ---
sayilar = [1, 2, 2, 3, 3, 3, 4, 4, 5]
tekil_kareler = {x**2 for x in sayilar}
print(f"\nSayilar: {sayilar}")
print(f"Tekil kareler: {tekil_kareler}")
# Liste olsaydi: [1, 4, 4, 9, 9, 9, 16, 16, 25] olurdu

# For dongusu karsiligi:
tekil_dongu = set()
for x in sayilar:
    tekil_dongu.add(x**2)
print(f"Tekil kareler (dongu): {tekil_dongu}")

# --- Ornek 3.2: Tekil kelime uzunluklari ---
cumle = "Python programlama dili cok guclu bir programlama dilidir"
kelime_listesi = cumle.split()
tekil_uzunluklar = {len(k) for k in kelime_listesi}
print(f"\nCumle: '{cumle}'")
print(f"Kelimeler: {kelime_listesi}")
print(f"Tekil uzunluklar: {tekil_uzunluklar}")

# --- Ornek 3.3: Tekil ilk harfler ---
sehirler = [
    "Ankara", "Istanbul", "Izmir", "Antalya",
    "Adana", "Bursa", "Isparta", "Bolu"
]
ilk_harfler = {sehir[0] for sehir in sehirler}
print(f"\nSehirler: {sehirler}")
print(f"Tekil ilk harfler: {ilk_harfler}")

# --- Ornek 3.4: Filtrelemeli set comprehension ---
sayilar_buyuk = list(range(1, 51))
uc_ile_bolunebilen = {x for x in sayilar_buyuk if x % 3 == 0}
print(f"\n1-50 arasi 3'e bolunebilenler: {sorted(uc_ile_bolunebilen)}")

# --- Ornek 3.5: Ortak sesli harfler ---
kelime = "programlama"
sesli_harfler = {'a', 'e', 'i', 'o', 'u'}
bulunan_sesliler = {h for h in kelime.lower() if h in sesli_harfler}
print(f"\n'{kelime}' icindeki sesli harfler: {bulunan_sesliler}")


# ============================================================================
# BOLUM 4: GENERATOR EXPRESSIONS (Uretici Ifadeler)
# ============================================================================
#
# Soz Dizimi:
#   (ifade for eleman in yinelenebilir)
#
# DIKKAT: Koseli parantez [] degil, normal parantez () kullanilir!
#
# Gercek Hayat Benzetmesi:
#   List comprehension = Tum yemekleri onceden hazirlayip buzdolabina koymak
#   Generator = Siparis geldikce yemek hazirlayan bir asci
#
#   List comprehension tum sonuclari bellege yukler.
#   Generator ise sadece istendiginde bir sonraki degeri uretir.
#   Bu, buyuk veriler icin COKK onemlidir!
# ============================================================================

print("\n" + "=" * 70)
print("BOLUM 4: GENERATOR EXPRESSIONS")
print("=" * 70)

# --- Ornek 4.1: Bellek karsilastirmasi ---
liste_comp = [x**2 for x in range(10000)]
generator_exp = (x**2 for x in range(10000))

boyut_liste = sys.getsizeof(liste_comp)
boyut_generator = sys.getsizeof(generator_exp)

print(f"\nListe comprehension boyutu: {boyut_liste:,} byte")
print(f"Generator expression boyutu: {boyut_generator:,} byte")
print(f"Liste, generatordan {boyut_liste // boyut_generator}x daha fazla "
      f"bellek kullaniyor!")

# --- Ornek 4.2: sum() ile kullanim ---
# Parantez icinde generator kullanirken ekstra parantez gerekmez
toplam_liste = sum([x**2 for x in range(1, 101)])
toplam_generator = sum(x**2 for x in range(1, 101))
print(f"\n1-100 kareler toplami (liste): {toplam_liste}")
print(f"1-100 kareler toplami (generator): {toplam_generator}")
# Ayni sonuc, ama generator daha az bellek kullanir!

# --- Ornek 4.3: max(), min(), any(), all() ile ---
sayilar = [15, 8, 42, 3, 27, 99, 56]

en_buyuk_kare = max(x**2 for x in sayilar)
en_kucuk_kare = min(x**2 for x in sayilar)
print(f"\nSayilar: {sayilar}")
print(f"En buyuk kare: {en_buyuk_kare}")
print(f"En kucuk kare: {en_kucuk_kare}")

# any() ve all()
tumu_pozitif = all(x > 0 for x in sayilar)
herhangi_cift = any(x % 2 == 0 for x in sayilar)
print(f"Tumu pozitif mi? {tumu_pozitif}")
print(f"Herhangi biri cift mi? {herhangi_cift}")

# --- Ornek 4.4: ''.join() ile ---
harfler = ['P', 'y', 't', 'h', 'o', 'n']
buyuk_kelime = ''.join(h.upper() for h in harfler)
print(f"\nBuyuk harf birlestirme: {buyuk_kelime}")

# Sayilari string'e cevirip birlestirme
sayilar_str = ', '.join(str(x) for x in range(1, 11))
print(f"Sayilar: {sayilar_str}")

# --- Ornek 4.5: Generator'u manuel ilerleme ---
gen = (x**3 for x in range(1, 6))
print("\nManuel generator ilerleme:")
print(f"  next(): {next(gen)}")  # 1
print(f"  next(): {next(gen)}")  # 8
print(f"  next(): {next(gen)}")  # 27
# Kalan degerler hala generator icinde bekliyor
print(f"  Kalanlar: {list(gen)}")  # [64, 125]

# --- Ornek 4.6: Ne zaman hangisi? ---
print("\n--- Generator vs Liste Comprehension ---")
print("Generator kullan:")
print("  - Veri cok buyukse (milyonlarca eleman)")
print("  - Sonucu sadece bir kez kullanacaksan")
print("  - sum(), max(), min() gibi tek sonuc ureten fonksiyonlarda")
print("\nListe comprehension kullan:")
print("  - Sonucu birden fazla kez kullanacaksan")
print("  - Dilimleme (slicing) yapman gerekiyorsa")
print("  - len() ile uzunluk ogrenmen gerekiyorsa")
print("  - Indeksle erisim gerekiyorsa (sonuc[3])")


# ============================================================================
# BOLUM 5: IC ICE COMPREHENSIONS (Nested Comprehensions)
# ============================================================================
#
# Gercek Hayat Benzetmesi:
#   Bir apartman dusunun. Her kat bir liste, her daire bir eleman.
#   Ic ice comprehension ile tum katlari ve daireleri tek satirda
#   olusturabilirsiniz.
# ============================================================================

print("\n" + "=" * 70)
print("BOLUM 5: IC ICE COMPREHENSIONS")
print("=" * 70)

# --- Ornek 5.1: Matris olusturma ---
satirlar = 3
sutunlar = 4
matris = [[0 for _ in range(sutunlar)] for _ in range(satirlar)]
print("\n3x4 sifir matrisi:")
for satir in matris:
    print(f"  {satir}")

# For dongusu karsiligi:
matris_dongu = []
for _ in range(satirlar):
    satir = []
    for _ in range(sutunlar):
        satir.append(0)
    matris_dongu.append(satir)
print("\nMatris (dongu):")
for satir in matris_dongu:
    print(f"  {satir}")

# --- Ornek 5.2: Birim matris (Identity matrix) ---
n = 4
birim = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
print(f"\n{n}x{n} birim matris:")
for satir in birim:
    print(f"  {satir}")

# --- Ornek 5.3: Carpim tablosu matrisi ---
carpim_tablosu = [
    [i * j for j in range(1, 6)] for i in range(1, 6)
]
print("\nCarpim tablosu (5x5):")
for i, satir in enumerate(carpim_tablosu, 1):
    print(f"  {i}: {satir}")

# --- Ornek 5.4: Matrisi duzlestirme (Flattening) ---
matris = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
duz_liste = [eleman for satir in matris for eleman in satir]
print(f"\nMatris: {matris}")
print(f"Duz liste: {duz_liste}")

# For dongusu karsiligi:
duz_dongu = []
for satir in matris:
    for eleman in satir:
        duz_dongu.append(eleman)
print(f"Duz liste (dongu): {duz_dongu}")

# OKUMA SIRASI ONEMLI:
# [eleman for satir in matris for eleman in satir]
#          ^^^^^^^^^^^^^^^^^^^^  ^^^^^^^^^^^^^^^^^^
#          DIS dongu (once)      IC dongu (sonra)

# --- Ornek 5.5: Matris transpozu ---
matris = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Transpoz = satirlari sutuna, sutunlari satira cevirmek
transpoz = [[satir[i] for satir in matris] for i in range(3)]
print("\nOrijinal matris:")
for satir in matris:
    print(f"  {satir}")
print("Transpoz matris:")
for satir in transpoz:
    print(f"  {satir}")

# For dongusu karsiligi:
transpoz_dongu = []
for i in range(3):
    yeni_satir = []
    for satir in matris:
        yeni_satir.append(satir[i])
    transpoz_dongu.append(yeni_satir)
print("Transpoz (dongu):")
for satir in transpoz_dongu:
    print(f"  {satir}")

# --- Ornek 5.6: Ic ice listeden filtreleme ---
siniflar = [
    ["Ali", "Ayse", "Ahmet"],
    ["Berna", "Burak", "Bilge"],
    ["Can", "Canan", "Cem"]
]

# Tum isimleri duzlestir ve sadece 4+ harflileri al
uzun_isimler = [
    isim for sinif in siniflar
    for isim in sinif
    if len(isim) >= 4
]
print(f"\n4+ harfli isimler: {uzun_isimler}")


# ============================================================================
# BOLUM 6: ILERI DUZEY KALIPLAR
# ============================================================================
# ============================================================================

print("\n" + "=" * 70)
print("BOLUM 6: ILERI DUZEY KALIPLAR")
print("=" * 70)

# --- Ornek 6.1: Walrus Operatoru (:=) - Python 3.8+ ---
# Walrus operatoru, bir degisken atamasini ifade icinde yapmanizi saglar.
# Bu, ayni hesaplamayi iki kez yapmaktan kurtarir.

sayilar = [2, 7, 15, 3, 28, 4, 11, 50]

# Walrus operatoru olmadan: sqrt'yi iki kez hesaplamaniz gerekir
# [math.sqrt(x) for x in sayilar if math.sqrt(x) > 3]

# Walrus operatoru ile: hesaplama bir kez yapilir
kokler = [y for x in sayilar if (y := math.sqrt(x)) > 3]
print(f"\nSayilar: {sayilar}")
print(f"Kokleri 3'ten buyuk olanlar: {[round(k, 2) for k in kokler]}")

# --- Ornek 6.2: Walrus ile uzunluk kontrolu ---
kelimeler = ["a", "Python", "is", "amazing", "go", "language"]
uzun_kelimeler = [
    (k, uzunluk)
    for k in kelimeler
    if (uzunluk := len(k)) > 3
]
print(f"\n3 harften uzun kelimeler: {uzun_kelimeler}")

# --- Ornek 6.3: Birden fazla donusum zinciri ---
veri = ["  Ali  ", "  AYSE  ", "  mehmet  ", "  FATMA  "]

# Bosluk temizle -> kucuk harf -> ilk harf buyuk
temiz = [s.strip().lower().capitalize() for s in veri]
print(f"\nOrijinal: {veri}")
print(f"Temizlenmis: {temiz}")

# --- Ornek 6.4: Comprehension vs map/filter ---
sayilar = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map ile:
kareler_map = list(map(lambda x: x**2, sayilar))
# Comprehension ile:
kareler_comp = [x**2 for x in sayilar]
print(f"\nmap() ile kareler:           {kareler_map}")
print(f"Comprehension ile kareler:   {kareler_comp}")

# filter ile:
ciftler_filter = list(filter(lambda x: x % 2 == 0, sayilar))
# Comprehension ile:
ciftler_comp = [x for x in sayilar if x % 2 == 0]
print(f"filter() ile ciftler:        {ciftler_filter}")
print(f"Comprehension ile ciftler:   {ciftler_comp}")

# map + filter birlikte:
cift_kareler_mf = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, sayilar)))
# Comprehension ile (cok daha okunabilir!):
cift_kareler_comp = [x**2 for x in sayilar if x % 2 == 0]
print(f"map+filter ile cift kareler: {cift_kareler_mf}")
print(f"Comprehension ile:           {cift_kareler_comp}")

# --- Ornek 6.5: enumerate ile comprehension ---
meyveler = ["elma", "armut", "cilek", "muz"]
numarali = {i: meyve for i, meyve in enumerate(meyveler, 1)}
print(f"\nNumarali meyveler: {numarali}")

# --- Ornek 6.6: Kosullu dict deger atama ---
ogrenciler = [
    {"isim": "Ali", "not": 85},
    {"isim": "Ayse", "not": 45},
    {"isim": "Mehmet", "not": 72},
    {"isim": "Fatma", "not": 38},
]

sonuclar = {
    o["isim"]: ("Basarili" if o["not"] >= 50 else "Basarisiz")
    for o in ogrenciler
}
print(f"\nSonuclar: {sonuclar}")

# --- Ornek 6.7: Duz sozlukten gruplu sozluk ---
ogrenci_notlari = [
    ("Ali", "Matematik", 85),
    ("Ali", "Fizik", 72),
    ("Ayse", "Matematik", 92),
    ("Ayse", "Fizik", 88),
]

# Her ogrenci icin notlari gruplama (comprehension sinirlarina ornek)
isimler_tekil = {isim for isim, _, _ in ogrenci_notlari}
gruplu = {
    isim: {ders: nott for i, ders, nott in ogrenci_notlari if i == isim}
    for isim in isimler_tekil
}
print(f"\nGruplu notlar: {gruplu}")


# ============================================================================
# ALISTIRMALAR
# ============================================================================

print("\n" + "=" * 70)
print("ALISTIRMALAR")
print("=" * 70)

# Alistirma 1: Verilen bir cumledeki her kelimenin uzunlugunu iceren
# bir liste olusturun. (List comprehension kullanin)
# Cumle: "Python ile programlama cok eglenceli"
# Beklenen: [6, 3, 11, 3, 10]

cumle_a1 = "Python ile programlama cok eglenceli"
cevap_1 = [len(k) for k in cumle_a1.split()]
print(f"\nAlistirma 1: {cevap_1}")

# Alistirma 2: 1-100 arasi hem 3'e hem 5'e bolunebilen sayilari bulun.
# (List comprehension ile)
# Beklenen: [15, 30, 45, 60, 75, 90]

cevap_2 = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(f"Alistirma 2: {cevap_2}")

# Alistirma 3: Bir kelime listesinden, her kelimenin ilk harfini anahtar,
# kelimenin kendisini deger yapan bir sozluk olusturun.
# Kelimeler: ["araba", "bisiklet", "arsa", "bilgisayar", "cetvel"]
# Beklenen: Son gelen kazanir -> {'a': 'arsa', 'b': 'bilgisayar', 'c': 'cetvel'}

kelimeler_a3 = ["araba", "bisiklet", "arsa", "bilgisayar", "cetvel"]
cevap_3 = {k[0]: k for k in kelimeler_a3}
print(f"Alistirma 3: {cevap_3}")

# Alistirma 4: 3x3 bir matrisi duzlestirip sadece cift sayilari alin.
# Matris: [[2, 7, 4], [1, 8, 3], [6, 5, 9]]
# Beklenen: [2, 4, 8, 6]

matris_a4 = [[2, 7, 4], [1, 8, 3], [6, 5, 9]]
cevap_4 = [
    e for satir in matris_a4
    for e in satir
    if e % 2 == 0
]
print(f"Alistirma 4: {cevap_4}")

# Alistirma 5: Bir sayilar listesindeki tum elemanlarin karesinin
# toplamini, generator expression kullanarak hesaplayin.
# Sayilar: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Beklenen: 385

sayilar_a5 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
cevap_5 = sum(x**2 for x in sayilar_a5)
print(f"Alistirma 5: {cevap_5}")

print("\n" + "=" * 70)
print("DERS 13 SONU - Comprehension'lari ogrendiniz!")
print("=" * 70)
