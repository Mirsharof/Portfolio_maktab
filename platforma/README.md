# Yutuqlar platformasi

Maktab o'quvchilari uchun yutuqlar portfoliosi va tanlovlar platformasi. Butun ilova bitta fayl: `index.html`.

- **TZ.md**: to'liq konsepsiya, ishlash mexanizmi va texnik topshiriq.

## Bo'limlar
- **Taqvim**: 5 yo'nalish (fan, sport, IT, ijod, volontyorlik) bo'yicha tanlovlar; har yo'nalishning alohida sahifasi bor (`#y/<yo'nalish>`).
- **O'quvchilar va portfolio**: tadbirlarga avtomatik ro'yxatdan o'tkazish, natijalar, 5 tilda PDF eksport.
- **Tavsiyalar**: tanlovlar OTMga kirishda qanday yordam berishi, manbalari bilan.
- **Kasbiy yo'naltirish**: 3–5 kasb diagrammasi. Har bir kasb sahifasida (`#k/<kasb>`): yo'l xaritasi, maoshlar, talab, manbalar.
- **Bitiruvchilar**: yangiliklar, qo'shma dasturlar, kirish imkoniyatlari, OTMlar katalogi (15 filtr, CSV eksport).
- **Izlovchi**: kuzatiladigan saytlar va agent topilmalari (tasdiqlash / rad etish).

## Ma'lumotlar
Sahifa Claude artifact sifatida ishlaydi va uning ma'lumotlar bazasidan foydalanadi. Kolleksiyalar: `events`, `students`, `regs`, `finds`, `sites`, `gnews`, `joint`, `opps`, `otm`, `meta`.
Baza ulanmagan bo'lsa (masalan, oddiy brauzerda ochilganda), sahifa namuna ma'lumotlar bilan "Namuna rejimi"da ishlaydi.

## Agentlar
`agentlar/` papkasida 3 ta rejalashtirilgan agentning to'liq yo'riqnomalari bor. Ular yordamchi skriptlardan foydalanadi (`agentlar/skriptlar/`):
- `tadbir-izlovchi.md`: tanlovlar, bitiruvchilar yangiliklari, qo'shma dasturlar.
- `imkoniyat-izlovchi.md`: OTMlarga kirish imtiyozlari, grantlar.
- `otm-katalog.md`: OTMlar katalogini rasmiy manbalardan yangilash.
