# Skies of Arcadia Legends — нативный порт на ПК

> 🎮 Нативный порт **Skies of Arcadia Legends** (GameCube, диск GEAP8P) на Windows-ПК **без эмулятора**:
> код игры рекомпилируется в нативный x86-64 машинный код через тулчейн **DolRecomp / ModernGekko** (LLVM),
> поверх — собственный exe-загрузчик с рендером D3D11 и поддержкой HD-текстур.
> **С русской локализацией** (полный перевод текста меню, боя, диалогов).

![Титульный экран](docs/screenshot-title.png)
![Настройки графики](docs/screenshot-settings.png)
*Титульный экран и настройки графики на русском (сборка v0.0.2, D3D11, 60 FPS)*

## Статус

| | |
|---|---|
| ✅ Запуск, титры, меню | работают, всё на русском |
| ✅ Бой, команды, сундуки, диалоги | работают, перевод на месте |
| ✅ Сохранения/загрузки | работают (чистые сейвы) |
| ✅ WideScreen-патч | применён (`skies-widescreen-eu.dolpatch`) |
| ✅ Производительность | 100+ FPS, шейдерный кэш, D3D11 |
| 🔄 Финальная QA-проходка | в процессе (все главы, миниигры, звук, геймпад) |

Контрольная точка: **v0.0.2 от 17.12.2026** — игра полностью играбельна, багов SOT ERROR нет.
Рабочая DLL: `gGEAP8P_recomp.dll`, SHA256 `f77944e395a2bf2641af18ac6a58359186eca5e181f3e2e66a090cea6d02b7b0`.

## Как это работает

1. С EU-диска (GEAP8P) извлекается `main.dol` → накладывается widescreen-патч → `main-eu-patched.dol`.
2. **DolRecomp** (из `recomp/`, вендорен в ModernGekko) рекомпилирует DOL через LLVM IR в нативный модуль
   `gGEAP8P_recomp.dll` + генерирует таблицы модулей.
3. **Standalone-загрузчик** (`recomp/standalone`) — exe с рендером D3D11 (опц. WebGPU/Dawn), вводом,
   виртуальным диском на основе FST-таблицы оригинального диска (`sys/fst.bin`), поддержкой HD-текстур.
4. Игровые данные (файлы диска, FST, языковые SOT-таблицы) отдаются из папки `game/GEAP8P/`.

## Сборка с нуля

**Требования:** Windows x64, Visual Studio 2022 BuildTools, CMake 4.5.1, Ninja, Python 3.13, LLVM 20.1.8.
Все .bat-скрипты ожидают корень проекта как диск `S:` (делают `subst S:` сами).

```bat
build_dolrecomp.bat     :: 1. собрать DolRecomp (llvm-бэкенд)
build_eu_pipeline.bat   :: 2. main-eu-patched.dol -> codegen -> build\module-eu\gGEAP8P_recomp.dll
standalone_build.bat    :: 3. собрать exe-загрузчик skies-standalone
```

Затем собирается игровая папка: файлы диска + `sys/fst.bin` + DLL + рантайм-библиотеки
(dxcompiler, dxil, webgpu_dawn, vcruntime и т.д.). Подробности — в [BUILDING.md](BUILDING.md).

## 🌍 Локализация (важно!)

Игра читает файлы диска **не по имени, а по offset/размеру из FST** (`sys/fst.bin`).
Размер в FST — источник истины: `english.sot` прописан как **ровно 120 036 байт** (русская версия).

* Если подложить EU- (113 750 Б) или FR-файл (134 921 Б) — игра прочитает **обрезанный SOT** → «SOT ERROR» по всему тексту.
* Файлы перевода: `_RUS60_english_sot_REAL.sot` (рабочий RU), `_EU_english.sot` (оригинал).
* Причина бага «SOT ERROR» и путь к фиксу — в [REPORT.md](REPORT.md) и [SOT_DIAGNOSIS.txt](SOT_DIAGNOSIS.txt).

## Структура репозитория

| Путь | Что это |
|---|---|
| `recomp/` | исходники инструмента рекомпиляции (вложенный репозиторий: ModernGekko + DolRecomp + standalone-порт) |
| `build_*.bat`, `standalone_build*.bat`, `run_*.bat` | скрипты пайплайна сборки |
| `*.py` | утилиты: извлечение DOL, патчи, SOT, DL-пак |
| `main-eu-disc.dol`, `main-eu-patched.dol` | DOL игры (оригинал / с widescreen-патчем) |
| `skies-widescreen-eu.dolpatch` | патч широких экранов |
| `*.sot` | языковые таблицы (RU/EU/промежуточные) |
| `Aklz.cpp/.h`, `DiscUtils.cpp/.h`, `FileSystemGCWii.cpp`, `VolumeDisc.cpp`, `VolumeGC.cpp`, `menu_backup_before_closefix.cpp` | отдельные исходники/заготовки |
| `docs/` | скриншоты: титульный экран и настройки графики |
| `BUILDING.md`, `PLAN.md`, `STATE.md`, `REPORT.md`, `Recomp_README.md`, `SPICE_README.md`, `HANDOFF-romhacks.md`, `forks.json`, `hotfixes.txt` | документация проекта |

## Чего НЕТ в репозитории (и не будет)

Образы дисков (.iso/.7z), бинарные DLL игры, HD-текстуры, кэши — исключены `.gitignore`-ом.
Для сборки нужны **свои законные образы дисков** (EU GEAP8P + русский перевод).
Полный офлайн-набор для пересборки лежит вне git в папке проекта (`Skies Of Arcadia Release/что потребовалось/`).

## Документация

* [BUILDING.md](BUILDING.md) — сборка
* [PLAN.md](PLAN.md) — план работ
* [STATE.md](STATE.md) — текущее состояние
* [REPORT.md](REPORT.md) — отчёт/разбор бага SOT ERROR
* [Recomp_README.md](Recomp_README.md), [SPICE_README.md](SPICE_README.md), [HANDOFF-romhacks.md](HANDOFF-romhacks.md) — инструменты

---
*Проект фанатский, некоммерческий. Skies of Arcadia © SEGA. Репозиторий не распространяет игровые данные.*
