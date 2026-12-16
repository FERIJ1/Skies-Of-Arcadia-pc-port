# STATE — порт SoA Legends, вариант B (сборка Recomp из исходников)

## Что за образ (проверено 12.12.2026)
- Файл: `Skies of Arcadia Legends (RUS 60).iso` (1 459 978 240 байт), GameID в 0x0000 = **GEAP8P** (Европа).
- DOL по offset из 0x420 = **0x1F000**, размер из заголовка = **3 181 888 байт** (совпадает с input-size в skies-widescreen-eu.dolpatch).
- **SHA-256 main.dol = d8a5e55e94d82dbb037b64a70c92b90449d4f786a4d63d3a8a2037839f1353ea**
  - оригинал EU pin (BUILDING.md / dolpatch): d0e9fc91bd477d5cf1da24261de4c606893979ada0a7fef3c741c0c2470d96c3 → **НЕ совпадает**.
- **FST** (offset 0x328000, size 135830 по u32 из 0x424/0x428): sha256 840ec59e... ≠ pin input-fst-sha256 977fe693... → **тоже изменён**.
- Russкого текста НЕ найдено: english.sot (120036 б) — кириллица только случайные байты; 5609 файлов просканированы на cp1251/koi8/utf-8 — реальных русских слов нет.
- Артефакты сборки: `eudvd.bat` (47 байт: "setodenv dvdroot d:\dvd-eu", "setcountrycode eu") — образ собран авторингом из папки dvd-eu.
- В репозитории есть `standalone/src/dreamcast/DiscIO/SkiesPal60Data.inc` ("Pal60") — версия: "60" в имени =, возможно, 60Hz/Pal60-патч DOL.
- Вывод: образ = самодельная пересборка EU-диска с изменёнными DOL+FST, но без русского перевода. Официальный лаунчер такой DOL ОТКАЖЕТ (проверяет REQUIRED_DOL_SHA256).

## Машина (Windows, юзер FERIJ, Desktop\порт skies of arcadia)
- ADMIN=NO (UAC-запросы возможны только кликом юзера), 885 ГБ свободно.
- НЕТ: git, cmake, cl/clang, python в PATH, WSL-дистрибутива, VS, Windows SDK, mingw.
- ЕСТЬ: winget v1.30.320, tar.exe (bsdtar), curl.exe. Сеть есть (GitHub API/raw работают).
- Python-песочница инструмента python работает (сеть, файлы).

## Пайплайн сборки (из BUILDING.md + build-win.bat + build-release-win.bat)
1. Клон `ogdanimal/SkiesOfArcadiaLegends-Recomp` (--recurse-submodules; ~сотни МБ: ModernGekko вендорит Dolphin) + ветка **dev** (romhack-поддержка: tools/mkdolpatch.py, dolknown.py, applydolpatch.py, patches/game/*.known). Submodule'ы: ExpansionPak/ModernGekko, ExpansionPak/DolRecomp, kode54/Highly_Theoretical, rtissera/libchdr. Репозитории малые: Recomp 11.6 МБ, Decomp 1.3 МБ.
2. tools/apply-patches.sh (bash — есть в MinGit/git-bash).
3. Зависимости Windows: VS Build Tools 2022+ ("Desktop development with C++", vcvars64), CMake, Ninja, Python 3. LLVM 20.1.8 tarball (clang+llvm-20.1.8-x86_64-pc-windows-msvc) — нужен только для clang-бэкенда/PGO; путь `--backend c --toolchain msvc` обходится без него ("половина скорости").
4. applydolpatch.py: original main.dol + release/skies-widescreen-eu.dolpatch → patched main-eu.dol (output-sha256 84a0c7b6..., output-size 3187488).
5. moderngekko-port.exe build extracted\SkiesOfArcadiaLegends --backend c --toolchain msvc → модуль gGEAP8P_recomp.dll.
6. build-release-win.bat configure (REGIONS="eu") + build → launcher + runner. STANDALONE=DIR — вариант без Dolphin-раннера (tools\build-standalone-release.bat).
7. Для ИЗМЕНЁННОГО (rus) DOL нужна ветка dev + свой .known/патч-манифест (механизм "known changes"; для EU-romoов ещё не было). ЛИБО чистый GEAP8P-образ.

## Решения/дальние шаги
- [ ] Спросить юзера: откуда образ, есть ли ЧИСТЫЙ GEAP8P/GEAE8P образ или零售-диск (для сравнения/импорта).
- [ ] Юзер должен быть готов кликнуть UAC для VS Build Tools (winget install Microsoft.VisualStudio.2022.BuildTools --override ... VCTools) ИЛИ альтернатива: portable llvm-mingw/zig без админки (рискованнее для CMake-скриптов проекта).
- [ ] Portable-тулзы без админки: MinGit zip (GitHub git-for-windows/git releases), CMake zip, ninja-win.zip, python embeddable zip. (Попытка MinGit через API-asset не сработала — точное имя asset'а уточнить: MinGit-*-64-bit.zip.)
- [ ] Склонировать main+dev, прочитать patches/README.md, tools/mkdolpatch.py, docs про Romhacks, SkiesPal60Data.inc.
- Сохранённые артефакты: main-eu-disc.dol (3181888 б), skies-widescreen-eu.dolpatch, BUILDING.md, build-win.bat, build-release-win.bat, gitmodules.txt, fst_files.json, extracted/, REPORT.md.


## НАХОДКА (главное)
- Папка «для порта»: 7z = Skies of Arcadia 1 (Disc 1/2, BIN/CUE) — ДРУГАЯ игра, нам не подходит.
- «для порта/Skies_of_Arcadia_Legends_Rus.iso» — ДРУГОЙ образ, чем старый: GameID GEAP8P (EU Legends), 5617 файлов.
- Boot DOL (0x1F000, 3181888 байт) сохранён как newrus_full_main.dol. code_sha256 = d9c2cad4964be4e1... = ТОЧНО чистый EU-пин из skies-widescreen-eu.dolpatch (input-code-sha256). Т.е. КОД ЧИСТЫЙ, данные русские.
- Полный sha256 newrus_full_main.dol = d7241961... (отличается от d0e9fc91 только из-за RU-данных — это нормально).
- Вывод: этот образ годится для codegen/импорта (механизм data-only hacks сверяет текст, не весь файл).
- extract_dol.py — парсер GC ISO (FST по 0x424/0x428, boot DOL по 0x420).

## 2026-12-13: DolRecomp собран + чистый DOL найден
- В «для порта» нашёлся ДРУГОЙ образ: Skies_of_Arcadia_Legends_Rus.iso (GEAP8P). Его boot-DOL (0x1f000, 3181888 б, сохранён newrus_full_main.dol) имеет code_sha256 = d9c2cad4... = ТОЧНЫЙ пин чистого EU из dolpatch => годится для codegen/импорта (данные русские, код чистый).
- 7z Disc1/Disc2 в «для порта» = первая Skies of Arcadia (BIN/CUE), не Legends — не нужны.
- VS BuildTools 2022 найден в C:\Program Files (x86)\...\BuildTools; LLVMExports.cmake запатчен (старый путь 2019 DIA SDK -> 2022 BuildTools DIA SDK, diaguids.lib там есть).
- Кириллица в пути ломала link.exe (LNK1181) -> build_dolrecomp.bat делает subst S: и собирает с ASCII-пути.
- РЕЗУЛЬТАТ: BUILD_RC=0, recomp\build\dolrecomp\dolrecomp.exe (42.6 MB, x64) — работает (--help rc=0) на Windows 11 (10.0.26200). Ошибок нет, только безобидные warning C4996/C4244.
- Использование: dolrecomp.exe [opts] <input DOL> [title-id] <output.c|dir>; --cpu broadway (GC, default), --backend c|llvm.
- СЛЕДУЮЩИЙ ШАГ: прогнать dolrecomp на newrus_full_main.dol (GEAP8P), затем пайплайн модуля+лаунчера по BUILDING.md.

## 2026-12-13: CODEGEN УСПЕШЕН
- dolrecomp на newrus_full_main.dol (GEAP8P) -> RC=0, out_gen/generated/: generated.h + 172 чанка + generated_smc.txt.
- Сохранения ВСТРОЕНЫ (не надо писать): runtime = CEXIMemoryCard (EXI-порт эмы), карта памяти = GCI-образы GC/<регион>/Card A/8P-GEAP-SA_LEGENDS.000-002 в datadir; плюс save states GXRuntime; Continue грузит свежайшее; AutoLoadCard ([Skies] AutoLoadCard) пропускает заставки. EU-карты уже используются (HANDOFF-android).
- СЛЕД: собрать модуль/лаунчер по recomp/BUILDING.md (standalone/GXRuntime) и подключить out_gen.

## 2026-12-13 (2): EU-рецепт по BUILDING.md
- Официальный пайплайн: applydolpatch.py (widescreen EU) -> dolrecomp --backend=llvm --state-in-memory -> gen_module_tables.py -> module-win.bat (MODULE_TABLES_INC) -> gGEAP8P_recomp.dll.
- TABLES=lib/ModernGekko/vendor/dolphin/module-template/gen_module_tables.py (аргументы: generated.h generated_smc.txt <dol> module_tables.inc).
- Widescreen-патч применён к newrus_full_main.dol -> main-eu-patched.dol.
- Графика (ответ пользователю): настройки ВСТРОЕНЫ (Graphics tab в меню+лаунчер: filtering, anisotropic, scaling, resolution, windowed/fullscreen, [Skies] Widescreen 16:9/Match 4:3..32:9); HD-текстуры = импорт пакетов (SoA HD v0.06, 732MB), Full HD+ достижимо.

## 2026-12-13 (3): патч применён к русскому DOL (свой applier)
- applydolpatch.py отклоняет (вся-файла хэш != чистому EU). Написал аналог: прогоняет runs в наш DOL; 684/695 runs в коде, 11 в данных; НО ни один data-run не пересекается с русскими изменениями (0 расхождений) -> данные не страдают.
- main-eu-patched.dol (3187488 б): code_sha256 == output-code-sha256 официального патча (89ae5d82) => код идентичен официальному widescreen-EU, данные русские.
- Запущен build_eu_pipeline.bat: dolrecomp --backend=llvm --state-in-memory -> gen_module_tables.py -> module-win.bat (GAME_ID=GEAP8P) -> build\module-eu. Лог eu_pipeline.log.

## 2026-12-13 (4): EU codegen+tables OK; модуль пересобран с clang
- CODEGEN_RC=0 (LLVM, 5490 чанков), TABLES_RC=0. MODULE_RC=1: cmake требовал clang в PATH (module-win.bat строит шаблон clang'ом).
- run_module.bat: vcvars64 + clang-20 tarball bin в PATH + MODULE_TABLES_INC + GAME_ID=GEAP8P -> build\module-eu (gGEAP8P_recomp.dll). Лог module_eu.log.
- 4K/HD текстуры (запрос юзера "вшить с отключением"): рантайм умеет --import-texture-pack PATH (CLI, без окна); "HD textures On/Off" в Settings->Graphics и в игровом меню. План: кладём .7z рядом с игрой, автоимпорт при первом запуске, Off = отключение. Пакеты: SoA_HD_v0.06_DDS.7z (92MB->732MB, 535 BC7) или "4x Upscaled DDS v1" (CC BY-NC-ND). Нужен URL скачивания (dolphin forums тред).

## 2026-12-13 (5)
- MODULE провал: template ждал codegen-eu/generated/main.dol -> скопирован из main-eu-patched.dol, run_module.bat перезапущен (module_eu.log).
- 4x Upscaled DDS v1 = archive.org item skies-of-arcadia-legends-hd-texture-pack-4x-upscaled-dds-v1 (Shoopkid, CC BY-NC-ND, личное исп.), 6 архивов 7.31GB (06_Unsorted 6.5GB в конце очереди). dl_pack.py -> hd_pack\ + dl_pack.log.
- Дальше: dll готов -> standalone runner + лаунчер; автоимпорт hd_pack --import-texture-pack + HD On/Off (уже в настройках).

## 2026-12-13 (6): MODULE DLL ГОТОВ + план папки запуска
- Причина MODULE_RC=1: vendor/dolphin@10f7ac4 (PR#21 "mirror cycle_budget, ABI 4") добавил в DolRecomp/cpu.c+hh ppc_native_region_available + константы PPC_HOST_CALL_NATIVE_REGION_QUERY/PPC_NATIVE_REGION_QUERY_PENDING/_HANDLED, но в GXRuntime/src/core/cpu.c+include/core/cpu.h mirror НЕ влили -> 5490 LLVM-chunk ссылались на undefined symbol.
- ФИКС (faithful mirror): в GXRuntime/include/core/cpu.h добавил 3 константы (после PPCHostCall typedef) + объявление ppc_native_region_available (после ppc_host_call); в GXRuntime/src/core/cpu.c добавил определение функции (после ppc_host_call). CPUState GXRuntime уже имел external_addr/value/rid+host_call.
- РЕЗУЛЬТАТ: run_module.bat -> MODULE_RC=0, build\module-eu\gGEAP8P_recomp.dll (135567872 байт) + .lib. Единственный warning безобидный (/* внутри block-comment).
- 4x Upscaled DDS v1: 5/5 основных архивов скачаны (822MB) в hd_pack\; 06_Unsorted (6.5GB) качается (.part растёт).
- СЛЕД (папка "Skies Of Arcadia PC"): собрать standalone runner (tools\build-standalone-release.bat -> skies-standalone.exe + webgpu_dawn.dll/dxil.dll/dxcompiler.dll/libpng) ИЛИ Dolphin-runner; + launcher; + game data (DOL/FST/filesystem); + автоимпорт hd_pack.
- ВНИМАНИЕ: standalone backend = WebGPU/Dawn, нужен DAWN_PACKAGE (-DSKIES_DAWN_PROVIDER=package) или системный provider. Уточнить provider-опции + есть ли prebuilt Dawn DLLs.


## ФИКС: запуск игры (15.12.2026, ночь) — ПОДТВЕРЖДЕНО И ИСПРАВЛЕНО
**Причина падения (0xC0000409 / abort):** кириллица в пути папки проекта
(`C:\Users\FERIJ\Desktop\порт skies of arcadia`) ломала преобразование Unicode→ANSI
в цепочке инициализации хоста/Dawn (aurora → WebGPU). Исключение:
"No mapping for the Unicode character exists in the target multi-byte code page".
Падение происходило до первого кадра и на D3D11, и на Vulkan.
Диагностика: добавлен std::set_terminate в main.cpp (pch/main.cpp), который печатает
текст исключения; стек указывал на колбэк Dawn → код хоста.

**Что сделано:**
1. Папка переименована: `порт skies of arcadia` → `port skies of arcadia` (только ASCII).
2. `subst S:` перепривязан на новый путь (для скриптов сборок).
3. Ярлыки (.lnk) на рабочем столе и в папке игры обновлены на новый путь.
4. exe с terminate-хендлером (сборка 15.12 23:38) + свежие Dawn DLL (15.12 22:18) — рабочая пара.

**Результат:** игра запускается, окно "Skies of Arcadia Legends | 59.0 FPS", процесс жив.

**ВАЖНО:** НЕ переименовывать папку обратно в кириллицу — игра снова упадёт до окна.
Если захочешь кириллический путь — нужно чинить код конвертации строк в хосте/AKE (долгие
манипуляции с WideCharToMultiByte / манифестом активации).
