# Skies of Arcadia Legends (RUS) -> PC: отчёт об анализе

## 1. Что сделано с ISO
- ISO полностью разобран (BootROM 0x0, apploader 0x2440, boot DOL 0x1F000, FST 0x328000).
- Игровой ID переписан патчем на "GEAP8P", регион-код 0x02.
- Файловая система (FST): 5616 записей = 5609 файлов + 7 каталогов, 1.44 ГБ.
- ВСЕ 5609 файлов извлечены в папку extracted/ (сохранена структура каталогов).
- Полный список с offset/size: fst_files.json.

## 2. Инвентарь ассетов
- field/ 1926 файлов 1035 МБ (карты/модели .mld), sound/ 1799 (222 МБ, .dsp/.samp),
  battle/ 535 (86 МБ), bchara/ 739 (48 МБ, .mlk/.std), beff/ 579 (35 МБ),
  ending/ 9 (13.8 МБ, .mll), title/ 11. Плюс корневые: opening.bnr, *.sot (тексты 5 языков), FontData.EU.
- 3685 файлов упакованы контейнером AKLZ (магия 41 4B 4C 5A 7E 3F 51 64 3D CC CC CD,
  заголовок 16 байт, распакованный размер BE в байтах 13-15, данные сжаты: энтропия ~7.4).
- .dsp = музыка/эффекты, 22050 Гц; .samp+.info = банки семплов (1:1 пары);
  .bnr = стандартный баннер Nintendo BNR2; .sot = контейнер именованных таблиц данных.

## 3. ГЛАВНАЯ НАХОДКА: готовый нативный порт существует!
- ogdanimal/SkiesOfArcadiaLegends-Recomp (GitHub) — нативный порт SoA Legends на
  Windows/Linux/macOS/Android через статическую рекомпиляцию PowerPC-кода.
  Работает БЕЗ Dolphin: собственный слой железа, D3D12/Vulkan/D3D11/Metal/GLES.
  Возможности: widescreen, 60 fps, камера, save states. Есть Releases (сборки).
  "No build contains the game. You need your own copy of the disc" — то есть нужен ваш образ.
  Поддержка патчей/регионов задокументирована: docs/handoffs/HANDOFF-romhacks.md
  (скачан локально), release/*.dolpatch (jp/eu).
- SoAModTools/SPICE — toolkit импорта/экспорта данных игры: полная документация форматов
  (Docs/MldFileLayout.md, MlkFileLayout.md, MllFileLayout.md, SctFileLayout.md,
  StdFileLayout.md, SstSmlFileLayout.md, EctFileLayout.md, PvmFileLayout.md, BinFileLayout.md)
  и исходники декодера AKLZ (скачаны локально: Aklz.cpp, Aklz.h).
- Также: 3 matching-decompilation игры (ogdanimal, Rainchus, vetusmagnus),
  SALSA (редактор скриптов), ALX (экспорт), soa-editor, SOALE (Encore), HD-текстур паки.

## 4. Пути действий (от простого к сложному)
A. Скачать готовый релиз Recomp + использовать свой ISO -> игра на ПК уже сегодня.
   Проверить совместимость RUS-образа (HANDOFF-romhacks.md + region-маппинг в disc.cpp).
B. Собрать Recomp из исходников (BUILDING.md) — если нужно допилить под RUS-версию
   или contribute. Стек: DolRecomp (lib/) + recompcore + patches/.
C. Полный кастомный порт: взятые из extracted/ ассеты + SPICE-доки + Aklz.cpp
   для распаковки + decompilation для логики. Долгий путь, но полный контроль.

## 5. Локальные файлы проекта
- extracted/ — все 5609 файлов с диска
- fst_files.json — список файлов (путь, offset, size)
- Aklz.cpp, Aklz.h — декодер контейнера AKLZ (из SPICE)
- SPICE_README.md, Recomp_README.md, HANDOFF-romhacks.md, Recomp_tree.txt
- survey1.txt, entropy.txt — записи анализа форматов
