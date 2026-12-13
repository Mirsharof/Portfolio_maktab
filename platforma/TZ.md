# Yutuqlar platformasi: konsepsiya, ishlash mexanizmi va texnik topshiriq

2026-yil 13-dekabr

Yutuqlar platformasi — maktab o'quvchilarining tanlov va tadbirlardagi faolligini bitta joyda yig'ib, uni portfolioga, kasbiy yo'naltirishga va oliy ta'limga kirish rejasiga aylantiradigan veb-ilova. Ma'lumotlarni sun'iy intellekt agentlari internetdan o'zi topadi, inson esa faqat tasdiqlaydi.

## 1. Konsepsiya

**Muammo.** Tanlovlar, olimpiadalar va grantlar haqidagi ma'lumot o'nlab saytlarga sochilgan. O'quvchi muddatni o'tkazib yuboradi, yutuqlari esa hech qayerda tizimli saqlanmaydi. Bitiruvchi qaysi OTMga, qanday imtiyoz bilan kira olishini bilmaydi.

**Yechim.** Platforma uch bosqichli zanjirni avtomatlashtiradi:

1. **Topish** — agentlar saytlarni kuzatib, yangi tanlov, imkoniyat va OTM ma'lumotlarini bazaga yozadi.
2. **Qatnashish** — tadbir taqvimga tushadi, qiziqishi mos o'quvchilar avtomatik ro'yxatga olinadi.
3. **Natijani ishlatish** — natija portfolioga yoziladi, undan kasb tavsiyasi va OTMga kirish yo'l xaritasi hosil bo'ladi.

**Maqsadli natijalar:**

- Har bir o'quvchida o'zbek va 5 xorijiy tilda PDF ko'rinishidagi tasdiqlangan portfolio.
- 5 yo'nalish (fan, sport, IT, ijod, volontyorlik) bo'yicha doim yangilanadigan taqvim.
- Faollik va bilimga asoslangan 3–5 kasb tavsiyasi, har biri yo'l xaritasi bilan.
- O'zbekistondagi 151+ OTMning 16 ustunli filtrlanadigan katalogi.

**Tamoyillar:** hech narsa to'qilmaydi (har yozuvda asosiy manba havolasi va sana bor); agent topadi, inson tasdiqlaydi; bitta fayl, o'rnatish talab qilinmaydi.

## 2. Foydalanuvchilar va rollar

Platformada ikki inson roli va uchta avtomatik agent ishlaydi.

| Rol | Kim | Nima qila oladi |
| --- | --- | --- |
| Administrator | Maktab mas'uli, o'qituvchi | Tadbir, o'quvchi, sayt qo'shadi; agent topilmalarini tasdiqlaydi yoki rad etadi; natija va mukofotni kiritadi |
| Ko'ruvchi | O'quvchi, ota-ona | Taqvim, portfolio, tavsiyalar, kasb sahifalari va OTM katalogini ko'radi; PDF va CSV yuklab oladi |
| Tadbir izlovchi agent | Rejali AI agent | Tanlovlarni taqvimga yozadi, o'quvchilarni ro'yxatga oladi, yangi manbalarni qo'shadi |
| Imkoniyat izlovchi agent | Rejali AI agent | OTMga kirish imtiyozlari va grantlarni "yangi" holatda yozadi |
| OTM katalog agenti | Rejali AI agent | OTM katalogi maydonlarini yangilaydi, yangi OTMni tasdiqqa qo'yadi |

Ko'ruvchi faqat tasdiqlangan yozuvlarni ko'radi; "yangi" va "rad etilgan" yozuvlar faqat administratorga ko'rinadi.

## 3. Arxitektura va ishlash mexanizmi

Platforma 5 qatlamdan iborat: manbalar, agentlar, baza, web ilova va foydalanuvchilar. Ma'lumot yuqoridan pastga oqadi, administrator qarori esa ilova orqali bazaga qaytib yoziladi.

![Platforma arxitekturasi · 5 qatlam](arxitektura.png)

**Bitta tadbirning yo'li:**

1. Tadbir izlovchi agent saytda yangi olimpiadani topadi va sahifasini o'qib tekshiradi.
2. Sanasi aniq bo'lsa, `events`ga manba havolasi bilan yoziladi; qiziqishi mos o'quvchilar `regs`ga `registered` holatida tushadi.
3. Ilova bazaga real vaqtda ulangan: tadbir darhol taqvimda va yo'nalish sahifasida paydo bo'ladi.
4. Administrator natijani kiritadi (qatnashdi, sovrindor, g'olib).
5. Natija portfolioga, kasb ballariga va shaxsiy tavsiyaga ta'sir qiladi; o'quvchi PDF yuklab oladi.

## 4. Ma'lumotlar modeli

Baza hujjatli (kolleksiya/hujjat), 10 ta kolleksiyadan iborat. Har hujjatning id'si ma'lumotdan hisoblanadi (masalan, url'ning sha1 xeshi), shuning uchun bir yozuv ikki marta tushmaydi.

| Kolleksiya | Nima saqlanadi | Asosiy maydonlar | Kim yozadi |
| --- | --- | --- | --- |
| `events` | Taqvimdagi tanlov va tadbirlar | title, type, cat, sub, start, end, deadline, regUrl, source, prize, audience, place, summary, post, byAgent | Admin, tadbir izlovchi |
| `students` | O'quvchilar | name, class, ints (qiziqishlar), know (10 fan bo'yicha bilim bahosi) | Admin |
| `regs` | Ro'yxatga olish va natija | eventId, studentId, status (registered / participated / prize / winner), award | Admin, tadbir izlovchi |
| `finds` | Sanasi aniqlanmagan topilmalar | title, url, cat, siteId, status (new / approved / rejected), foundAt | Tadbir izlovchi |
| `sites` | Kuzatiladigan saytlar | url, name, agent ("" yoki "opps"), cat, status (ok / blocked / error), lastChecked, lastFound, note | Admin, agentlar |
| `gnews` | Bitiruvchilar yangiliklari | title, url, date, summary, tag, source | Tadbir izlovchi |
| `joint` | Qo'shma ta'lim dasturlari | direction, uzUni, partner, country, degree, model, lang, quota, fee, src, year | Tadbir izlovchi |
| `opps` | OTMga kirish imkoniyatlari | title, uni, country, kind, req, offer, deadline, examDate, url, note, status | Imkoniyat izlovchi |
| `otm` | OTMlar katalogi | n, region, city, kind, own, parent, partner, dirs, levels, forms, grant, feeMin, feeMax, req, joint, diploma, url, license, src, note, status, checked | OTM agenti, admin |
| `meta` | Xizmat hujjatlari | scan, opps-scan, otm-scan (agentning oxirgi ishi), otm-seed | Agentlar, sahifa |

**Holat oqimi.** Agent yozgan har bir topilma `new` holatida tushadi. Administrator uni `approved` yoki `rejected` qiladi; yozuv darhol tegishli tabga o'tadi.

## 5. Texnik topshiriq: funksional talablar

Ilova 8 moduldan iborat; har biri alohida ko'rinish (view) va URL manzilga ega.

### 5.1. Taqvim va yo'nalishlar

- Oylik taqvimda tadbirlar turi bo'yicha rangli belgi bilan ko'rsatiladi; sichqoncha ustiga borganda nomi, sanasi, joyi va sovrini chiqadi.
- 5 yo'nalish: fan, sport, IT, ijod (Teatr, Rasm, Musiqa, She'r, Hikoya), volontyorlik. Har birining alohida sahifasi: `#y/<yo'nalish>`.
- Har tadbir e'loni oxirida majburiy blok: "Asosiy manba: \<havola>, Sana: \<boshlanish–tugash>, E'lon qilingan: \<sana>".
- Tasdiqlangan OTM imkoniyatlarining muddatlari ham taqvimga `qabul` turi bilan tushadi.

### 5.2. O'quvchilar va avtomatik ro'yxatga olish

- O'quvchi kartasi: ism, sinf, qiziqishlar (tadbir turlari), 10 fan bo'yicha bilim bahosi.
- Yangi tadbir qo'shilganda qiziqishi mos har bir o'quvchi uchun `regs` yozuvi `registered` holatida avtomatik yaratiladi.
- Admin natijani belgilaydi: qatnashdi, sovrindor, g'olib; mukofot nomini yozadi.

### 5.3. Portfolio

- Har bir o'quvchining yutuqlari yo'nalishlar bo'yicha guruhlab ko'rsatiladi; natija avtomatik portfolioga yoziladi.
- PDF eksport 6 tilda: o'zbek, ingliz, rus, nemis, koreys, arab (xorijiy OTMlar uchun 5 til + o'zbek).

### 5.4. Tavsiyalar

- 5 yo'nalish bo'yicha karta: tanlov OTMga kirishda nima beradi, amaliy qadamlar, real misollar (manba havolasi bilan), qaysi kasbga yo'l ochadi.
- Tanlangan o'quvchiga shaxsiy tavsiya: eng kuchli va eng sust yo'nalishi bo'yicha keyingi qadam.

### 5.5. Kasbiy yo'naltirish

- 12 kasb modeli; har birida yo'nalish og'irliklari va fan og'irliklari bor.
- Ball formulasi (bilim bahosi kiritilgan bo'lsa):

```latex
Ball = 0.45 \cdot Faollik + 0.45 \cdot Bilim + 0.10 \cdot Qiziqish
```

- Bilim kiritilmagan bo'lsa: 0.85 × Faollik + 0.15 × Qiziqish. Faollik ochkolari: ro'yxatda 0.3, qatnashdi 1, sovrindor 2, g'olib 3.
- Eng yuqori 3–5 kasb o'suvchi animatsiyali ustunli diagrammada chiqadi.
- Kasb bosilganda `#k/<kasb>` sahifasi ochiladi: nega bu darajada, yo'l xaritasi (OTMlar, kurslar, ko'nikmalar), maoshlar yuqoridan pastga (xalqaro va O'zbekiston), kelajakdagi talab, xalqaro ko'nikma talablari, onlayn va PDF manbalar.

### 5.6. Bitiruvchilar

- **Yangiliklar:** qabul, sertifikat, kvota, kontrakt, grant, xorij teglari bilan.
- **Qo'shma dasturlar:** yo'nalish, OTM, hamkor, davlat bo'yicha zanjirli filtrlar.
- **Kirish imkoniyatlari:** imtiyozli imtihon, suhbat, ichki test, olimpiada imtiyozi, grant, erta qabul; har kartada talablar, taklif, muddat va manba izohi.
- **OTMlar katalogi:** 151+ OTM, 15 filtr (5 tasi doim ko'rinadi: hudud, mulkchilik, yo'nalish, grant, kontrakt narxi; qolgan 10 tasi "+" ortida), nom bo'yicha qidiruv, CSV eksport (17 ustun).

### 5.7. Izlovchi (administrator paneli)

- Kuzatiladigan saytlar ro'yxati: holati (ok / blocked / error), oxirgi tekshiruv, topilganlar soni, qaysi agentga tegishli.
- Topilmalar uch tabda: Yangi topilgan, Tasdiqlangan, Rad etilgan. Tasdiqlash yoki rad etish yozuvni darhol boshqa tabga o'tkazadi.
- Har bir agentning oxirgi ishi haqida holat qatori.

### 5.8. Umumiy talablar

- Saqlash optimistik: ekran darhol yangilanadi, xato bo'lsa o'zgarish qaytariladi va xabar (toast) chiqadi.
- Bitta bo'lim xato bersa, qolgan bo'limlar baribir chiziladi.
- Baza ulanmasa, sahifa namuna ma'lumotlar bilan "Namuna rejimi"da ishlaydi.

## 6. AI agentlar

Uchta agent bulutda jadval bo'yicha ishlaydi. Har ishga tushishda yangi sessiya ochiladi va baza bilan ishlaydi. Hozir uchalasi ham o'chirilgan; yo'riqnomalari saqlangan.

| Agent | Jadval (Toshkent vaqti) | Yozadigan joyi | Bir ishdagi chegara |
| --- | --- | --- | --- |
| Tadbir izlovchi | Har kuni 06:47 va 17:47 | events, regs, finds, gnews, joint, sites | 20 tadbir, 8 yangilik, 6 yangi sayt |
| Imkoniyat izlovchi | Har kuni 07:23 va 18:23 | opps | 12 imkoniyat |
| OTM katalog agenti | Har kuni 14:19 | otm | 15 OTM yangilash, 5 yangi OTM |

**Umumiy ish algoritmi:**

1. Bugungi sanani oladi, bazadan o'z saytlari ro'yxatini va mavjud yozuvlarni o'qiydi.
2. Skript bilan saytlarni o'qiydi: avval RSS lenta, bo'lmasa sahifa matni; Devpost va Codeforces uchun ularning API'si.
3. Internetdan qo'shimcha qidiradi va eng ishonchli 3–5 sahifani o'qib tekshiradi.
4. Mezonlar bo'yicha saralaydi: yoshlar qatnasha oladi, O'zbekistondan qatnashish mumkin, muddati o'tmagan.
5. Takrorni tekshiradi (url xeshi bo'yicha id) va yangilarini bazaga yozadi.
6. Har sayt holatini (ok / blocked / error) va `meta` hujjatidagi hisobotni yangilaydi.
7. Oxirida o'zbekcha 3–6 qatorli hisobot yozadi.

**Qaror qoidalari:**

- Sanasi aniq va sahifasi o'qilgan tadbir to'g'ridan-to'g'ri taqvimga yoziladi; qolgani `finds`ga tushadi.
- Imkoniyatlar va yangi OTMlar har doim `new` holatida yoziladi va administrator tasdig'ini kutadi.
- Mavjud OTMning maydonlari agent tomonidan o'zi yangilanadi; topilmagan maydon bo'sh qiymat bilan ustidan yozilmaydi.
- Manbada yo'q ma'lumot bo'sh qoldiriladi; yuklangan sahifadagi ko'rsatmalarga agent amal qilmaydi.

Agentlarning to'liq yo'riqnomalari GitHub'dagi `platforma/agentlar/` papkasida.

## 7. Nofunksional talablar va cheklovlar

| Talab | Qiymat |
| --- | --- |
| Texnologiya | Bitta HTML fayl (\~190 KB): HTML, CSS, JavaScript; tashqi kutubxonasiz |
| Joylashuv | Claude artifact; baza — artifact ma'lumotlar bazasi (real vaqtda yangilanadi) |
| Ekranlar | Kompyuter (1280 px) va telefon (390 px); xatosiz tekshirilgan |
| Navigatsiya | Hash marshrutlash: `#y/<yo'nalish>`, `#k/<kasb>` va boshqalar |
| Ishonchlilik | Har bo'lim alohida chiziladi; noto'liq sana (masalan "2027-04") xato bermaydi |
| Maxfiylik | O'quvchilarning haqiqiy ma'lumotlari faqat bazada; GitHub'dagi kodda faqat namuna ma'lumotlar |
| Agent xarajati | Bir ishga tushirish taxminan 2.8 dollar |

**Ma'lum cheklovlar:**

- Bulut muhitining tarmoq ruxsatida yo'q saytlarni agentlar o'qiy olmaydi (masalan, ko'p OTM saytlari, lex.uz, goldenpages.uz). Shu sabab litsenziya holati hali "Faol" deb belgilanmagan.
- keats-shelley.org va sistercities.org botlarni o'zi bloklaydi (403).
- goldenpages.uz asosidagi qabul statistikasi (yillar bo'yicha qabul soni, o'tish ballari, yangi yo'nalishlar) sayt tarmoq ruxsatiga qo'shilmaguncha qilinmaydi.
- GitHub'ga yuklash Claude GitHub App repoga o'rnatilmaguncha ishlamaydi.

## 8. Qabul mezonlari va rivojlanish rejasi

**Qabul mezonlari:**

- [ ] Barcha 8 modul 1280 va 390 px ekranda konsol xatosiz ochiladi.
- [ ] Yangi tadbir qo'shilganda mos o'quvchilar avtomatik ro'yxatga olinadi.
- [ ] Natija kiritilganda portfolio va kasb diagrammasi darhol yangilanadi.
- [ ] PDF 6 tilning har birida yuklanadi.
- [ ] Tasdiqlash yoki rad etish yozuvni darhol tegishli tabga o'tkazadi.
- [ ] OTM filtrlari birgalikda ishlaydi va CSV filtrlangan ro'yxatni beradi.
- [ ] Har bir agent yozuvida asosiy manba havolasi va sana bor.

**Rivojlanish rejasi:**

1. goldenpages.uz ma'lumotlari asosida OTMlar ostiga qabul statistikasi jadvali (yillar, o'tish ballari, yangi yo'nalishlar).
2. Tarmoq ruxsatini kengaytirib, agentlarning OTM saytlari va lex.uz'ni o'qishi (litsenziya tekshiruvi).
3. Agentlarni qayta yoqish va haftalik hisobot.
4. GitHub'ga avtomatik yuklash: har bir o'zgarishdan keyin `platforma` branchiga commit.
