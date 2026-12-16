# -*- coding: utf-8 -*-
# patch_ru.py — переводит меню standalone-сборки на русский, добавляет подтверждение
# изменения настроек (A — применить, B/Esc — отмена) и вотермарку FERIJ при запуске.
# Модули добавляются отдельно; запуск через run_patch.py из корня проекта.
import sys

PATH = r"recomp\standalone\src\menu.cpp"
data = open(PATH, "rb").read()
crlf = b"\r\n" in data
src = data.decode("utf-8-sig").replace("\r\n", "\n")

fails = []

def rep(old, new, count=1):
    global src
    n = src.count(old)
    if n != count:
        fails.append((old[:80].replace("\n", " | "), n, count))
        return
    src = src.replace(old, new)


# ---- модуль 1A: вкладки, текстовые хелперы, сообщения ---------------------------------
rep("""constexpr std::array TABS{Tab{"Saves", SAVES_ROWS}, Tab{"Graphics", GRAPHICS_ROWS},
                          Tab{"Gameplay", GAMEPLAY_ROWS}, Tab{"Language", LANGUAGE_ROWS},
                          Tab{"Sound", SOUND_ROWS}, Tab{"Dreamcast", DREAMCAST_ROWS},
                          Tab{"Controls", CONTROLS_ROWS}};""",
"""constexpr std::array TABS{Tab{"Сохранения", SAVES_ROWS}, Tab{"Графика", GRAPHICS_ROWS},
                          Tab{"Игра", GAMEPLAY_ROWS}, Tab{"Язык", LANGUAGE_ROWS},
                          Tab{"Звук", SOUND_ROWS}, Tab{"Dreamcast", DREAMCAST_ROWS},
                          Tab{"Управление", CONTROLS_ROWS}};""")

rep('? "OpenGL ES" : "Auto";', '? "OpenGL ES" : "Авто";')
rep('return "30 fps (original)";', 'return "30 к/с (оригинал)";')
rep('return "60 fps (interpolated)";', 'return "60 к/с (интерполяция)";')
rep('return "Display refresh (interpolated)";', 'return "Частота экрана (интерполяция)";')
rep('"Display refresh (%.0f fps)"', '"Частота экрана (%.0f к/с)"')
rep('return "Match window";', 'return "Под окно";')
rep('return "Native (480p)";', 'return "Родное (480p)";')
rep('  case 0:\n    return "Off";', '  case 0:\n    return "Выкл";')
rep('return "Normal";', 'return "Обычно";')
rep('? "Normal (Z in battle)" : std::to_string(speed) + "x (Z in battle)";',
    '? "Обычная (Z в бою)" : std::to_string(speed) + "x (Z в бою)";')
rep('? "Normal (Z+X)" : Decimal(speed / 100.0) + "x (Z+X)";',
    '? "Обычная (Z+X)" : Decimal(speed / 100.0) + "x (Z+X)";')
rep('return "empty";', 'return "пусто";')
rep('return "saved";', 'return "сохранено";')
rep('return value ? "On" : "Off";', 'return value ? "Вкл" : "Выкл";')

rep('"Saved to slot "', '"Сохранено в слот "', count=2)
rep('"Loaded the auto-save"', '"Загружено автосохранение"')
rep('"Loaded slot "', '"Загружен слот "')
rep('"Battle speed: normal"', '"Скорость боя: обычная"')
rep('"Battle speed: "', '"Скорость боя: "')
rep('"Field speed: normal"', '"Скорость мира: обычная"')
rep('"Field speed: "', '"Скорость мира: "')
rep('"Invincible: on (HP, MP and Spirit full in battle)"', '"Бессмертие: вкл. (HP, MP и дух полны в бою)"')
rep('"Invincible: off"', '"Бессмертие: выкл."')
rep('"Controller buttons reset"', '"Кнопки контроллера сброшены"')
rep('"Keyboard keys reset"', '"Клавиши клавиатуры сброшены"')
rep('"No memory card save to continue from"', '"Нет сохранения с карты памяти для продолжения"')
rep("This game patch can't load a save directly: load it on the title screen",
    "Этот патч не может загрузить сохранение напрямую: загрузите его на титульном экране")
rep('"Save states need a user folder (start with --user)."',
    '"Для состояний игры нужна папка пользователя (запуск с --user)."')
rep('"Preparing shaders"', '"Подготовка шейдеров"')
rep('touch ? "Tap to skip" : "Press any button to skip"',
    'touch ? "Коснитесь, чтобы пропустить" : "Нажмите любую кнопку, чтобы пропустить"')

# ---- модуль 1B-1: row_of, часть 1 (SaveState .. Uncensored), ссылки vals. --------------
rep("""      return {"Save state", "Slot " + std::to_string(s_save_slot) + "   " + SlotTime(s_save_slot),
              saves ? "Left / Right picks a slot, A saves to it." : no_saves};""",
"""      return {"Сохранить состояние", "Слот " + std::to_string(s_save_slot) + "   " + SlotTime(s_save_slot),
              saves ? "Влево / Вправо — выбрать слот, A — сохранить в него." : no_saves};""")

rep("""      return {"Load state",
              s_load_confirm   ? "Press " + keys.a + " again to load" :
              s_load_slot == 0 ? "Auto-save   " + SlotTime(0) :
                                 "Slot " + std::to_string(s_load_slot) + "   " + SlotTime(s_load_slot),
              saves ? "Left / Right picks a slot or the newest auto-save, A twice loads it." : no_saves};""",
"""      return {"Загрузить состояние",
              s_load_confirm   ? "Нажмите " + keys.a + " ещё раз — загрузить" :
              s_load_slot == 0 ? "Автосохранение   " + SlotTime(0) :
                                 "Слот " + std::to_string(s_load_slot) + "   " + SlotTime(s_load_slot),
              saves ? "Влево / Вправо — слот или новое автосохранение, два A — загрузить." : no_saves};""")

rep("""      return {"Auto-save",
              v.auto_save <= 0 ? std::string("Off") : "Every " + std::to_string(v.auto_save) + " min",
              saves ? "Saves your place at quiet moments." : no_saves};""",
"""      return {"Автосохранение",
              vals.auto_save <= 0 ? std::string("Выкл") : "Каждые " + std::to_string(vals.auto_save) + " мин",
              saves ? "Сохраняет текущее место в тихие моменты." : no_saves};""")

rep("""      return {"Picture",
              v.widescreen == 2 ? "Match screen" :
              v.widescreen      ? "Widescreen 16:9" :
                                  "Original 4:3",
              patched ? "Widescreen fills a 16:9 screen; Match screen fills any shape, ultrawide too; "
                        "Original keeps the GameCube's 4:3 picture." :
                        "Needs the game patch (widescreen DOL): this game runs unpatched, in 4:3."};""",
"""      return {"Изображение",
              vals.widescreen == 2 ? "Под экран" :
              vals.widescreen      ? "Широкий 16:9" :
                                     "Оригинал 4:3",
              patched ? "Широкий заполняет экран 16:9; «Под экран» — любую форму, включая изогнутую; "
                        "«Оригинал» оставляет картинку GameCube 4:3." :
                        "Нужен патч игры (widescreen DOL): она запущена без патча, в 4:3."};""")

rep("""      return {"HUD",
              v.hud == 3 ? "21:9 area" :
              v.hud == 1 ? "16:9 area" :
              v.hud == 0 ? "Original 4:3" :
                           "Screen edges",
              "Where the HUD sits on a wide picture: at the edges, or nearer the middle in a 16:9 "
              "or 21:9 area (easier to see on an ultrawide). Original keeps the GameCube's layout."};""",
"""      return {"HUD",
              vals.hud == 3 ? "Область 21:9" :
              vals.hud == 1 ? "Область 16:9" :
              vals.hud == 0 ? "Оригинал 4:3" :
                              "Края экрана",
              "Где размещается HUD на широкой картинке: по краям или ближе к центру в области 16:9 "
              "или 21:9 (лучше видно на изогнутом экране). «Оригинал» оставляет раскладку GameCube."};""")

rep("""      return {"Ship battle HUD",
              v.ship_hud == 1 ? "Centred" : v.ship_hud == 2 ? "Bar + grid centred" : "Spread out",
              "Spread out moves the ship battle HUD to the sides with the rest. Bar + grid centred keeps "
              "the Spirit bar and the grid under it in the middle and spreads out the rest. Centred keeps "
              "the game's own layout."};""",
"""      return {"HUD корабельного боя",
              vals.ship_hud == 1 ? "По центру" : vals.ship_hud == 2 ? "Полоса и сетка по центру" : "Раздвинут",
              "«Раздвинут» переносит HUD корабельного боя по краям вместе с остальным. «Полоса и сетка по "
              "центру» оставляет полосу духа и сетку под ней в середине, остальное раздвигает. "
              "«По центру» — раскладка самой игры."};""")

rep("""      return {"Cutscene bars", v.cutscene_bars == 1 ? "Hidden" : "Shown",
              "The black bars above and below some cutscenes, like the intro that plays at the title "
              "screen. Hidden lets the picture and its effects fill the screen. Widescreen only."};""",
"""      return {"Полосы в заставках", vals.cutscene_bars == 1 ? "Скрыты" : "Показаны",
              "Чёрные полосы сверху и снизу некоторых роликов, как в заставке на титульном экране. "
              "«Скрыты» — картинка и эффекты заполняют весь экран. Только в широком режиме."};""")

rep("""      return {"Frame rate", FrameRateText(v.frame_mode),
              "60 fps adds in-between frames for smoother motion. Display refresh adds one for every "
              "refresh of the screen (120 Hz, 144 Hz and up), a frame later than 60 fps. 30 fps is the "
              "original."};""",
"""      return {"Частота кадров", FrameRateText(vals.frame_mode),
              "60 к/с добавляет промежуточные кадры — движение плавнее. «Частота экрана» добавляет кадр на "
              "каждый отклик монитора (120 Гц, 144 Гц и выше) — на кадр позже, чем 60 к/с. 30 к/с — "
              "оригинал."};""")

rep("""      s_text = "Higher is sharper but needs a faster graphics chip. Match window draws at the window's own size.";""",
"""      s_text = "Чем выше, тем резче, но нужна мощнее видеокарта. «Под окно» рисуется в размере окна.";""")

rep("""        s_text += " Drawing at " + std::to_string(width) + "x" + std::to_string(height) + " now.";
      return {"Resolution", ResolutionText(v.efb_scale), s_text.c_str()};""",
"""        s_text += " Сейчас рисуется в " + std::to_string(width) + "x" + std::to_string(height) + ".";
      return {"Разрешение", ResolutionText(vals.efb_scale), s_text.c_str()};""")

rep("""      return {"Anti-aliasing", v.msaa > 1 ? std::to_string(v.msaa) + "x MSAA" : "Off",
              "Smooths jagged edges. Higher settings need a faster graphics chip."};""",
"""      return {"Сглаживание", vals.msaa > 1 ? std::to_string(vals.msaa) + "x MSAA" : "Выкл",
              "Сглаживает зубчатые края. Более высокие значения требуют мощнее видеокарту."};""")

rep("""      return {"Texture filtering",
              v.texture_filter == 2 ? "Smooth" : v.texture_filter == 1 ? "Sharp" : "Original",
              "Smooth blends textures' pixels; Sharp shows them as crisp pixels."};""",
"""      return {"Фильтрация текстур",
              vals.texture_filter == 2 ? "Мягкое" : vals.texture_filter == 1 ? "Резкое" : "Оригинал",
              "«Мягкое» смешивает пиксели текстур; «Резкое» показывает их чёткими."};""")

rep("""      return {"Anisotropic filtering",
              v.anisotropy < 1 ? std::string("Off") : std::to_string(1 << v.anisotropy) + "x",
              "Keeps textures seen at a slant sharp."};""",
"""      return {"Анизотропная фильтрация",
              vals.anisotropy < 1 ? std::string("Выкл") : std::to_string(1 << vals.anisotropy) + "x",
              "Делает чёткими текстуры, видимые под углом."};""")

rep("""      return {"Scaling",
              v.scaling == 5 ? "Sharp" : v.scaling == 6 ? "Smooth" : v.scaling == 4 ? "Bicubic" :
                                                                          "Default",
              "How the picture fits the screen. Sharp keeps a low Resolution crisp."};""",
"""      return {"Масштабирование",
              vals.scaling == 5 ? "Резкое" : vals.scaling == 6 ? "Мягкое" : vals.scaling == 4 ? "Бикубическое" :
                                                                                               "По умолчанию",
              "Как картинка вписывается в экран. «Резкое» сохраняет низкое «Разрешение» чётким."};""")

rep("""      if (!v.texture_pack)
      {
        return {"HD textures", "Off",
                "Needs a texture pack you downloaded: import it in the launcher's Settings, "
                "Graphics tab."};
      }""",
"""      if (!vals.texture_pack)
      {
        return {"HD-текстуры", "Выкл",
                "Нужен скачанный пак текстур: импортируйте его в настройках лаунчера, "
                "вкладка «Графика»."};
      }""")

rep("""        s_bc7_note = "Replaces the game's textures with the imported pack's. This graphics chip "
                     "can't draw its " +
                     std::to_string(v.texture_pack_bc7) +
                     " BC7 DDS textures: import the pack's PNG download instead.";
        return {"HD textures", OnOff(v.hd_textures != 0), s_bc7_note.c_str()};
      }
      return {"HD textures", OnOff(v.hd_textures != 0),
              "Replaces the game's textures with the imported pack's."};""",
"""        s_bc7_note = "Заменяет текстуры игры на текстуры из импортированного пака. Эта видеокарта "
                     "не может отрисовать " +
                     std::to_string(vals.texture_pack_bc7) +
                     " DDS-текстур BC7: импортируйте вместо них PNG-версию пака.";
        return {"HD-текстуры", OnOff(vals.hd_textures != 0), s_bc7_note.c_str()};
      }
      return {"HD-текстуры", OnOff(vals.hd_textures != 0),
              "Заменяет текстуры игры на текстуры из импортированного пака."};""")

rep("""      if (!v.dc_music_installed)
      {
        return {"Music", "GameCube",
                "The Dreamcast version's music needs your Dreamcast disc: import it in the "
                "launcher's Settings, Dreamcast tab."};
      }
      return {"Music", v.music ? "Dreamcast" : "GameCube",
              "Dreamcast plays the original Dreamcast music, from your own disc."};""",
"""      if (!vals.dc_music_installed)
      {
        return {"Музыка", "GameCube",
                "Музыка Dreamcast-версии требует ваш диск Dreamcast: импортируйте его в "
                "настройках лаунчера, вкладка «Dreamcast»."};
      }
      return {"Музыка", vals.music ? "Dreamcast" : "GameCube",
              "Dreamcast — оригинальная музыка Dreamcast-версии с вашего диска."};""")

rep("""      if (!v.uncensor_available)
      {
        return {"Uncensored", "Off",
                "Needs Eternal Arcadia, the Japanese Dreamcast release: import it in the "
                "launcher's Settings, Dreamcast tab."};
      }
      return {"Uncensored", v.uncensored ? "On" : "Off",
              "The original Japanese models and textures the Western releases changed (cigars, "
              "Bellena's outfit, the tavern sign, the drinks, Gilder's victory pose, Vigoro's "
              "outfit), from the next area or scene."};""",
"""      if (!vals.uncensor_available)
      {
        return {"Без цензуры", "Выкл",
                "Нужна Eternal Arcadia — японский релиз Dreamcast: импортируйте её в "
                "настройках лаунчера, вкладка «Dreamcast»."};
      }
      return {"Без цензуры", vals.uncensored ? "Вкл" : "Выкл",
              "Оригинальные японские модели и текстуры, которые изменили западные версии (сигары, "
              "наряд Беллены, вывеска таверны, напитки, победная поза Гильдера, наряд Вигоро) — "
              "с следующей зоны или сцены."};""")

# ---- модуль 1B-2: row_of, часть 2 (VSync .. Mapping) ------------------------------------
rep("""      return {"V-Sync", OnOff(v.vsync), "Stops screen tearing. Can add a little input delay."};""",
"""      return {"V-Sync", OnOff(vals.vsync), "Убирает разрывы кадра. Может добавить немного задержки ввода."};""")

rep("""      return {"Show FPS", OnOff(v.show_fps), "Show the frame rate in a corner of the screen."};""",
"""      return {"Показывать FPS", OnOff(vals.show_fps), "Показывать частоту кадров в углу экрана."};""")

rep("""      s_text = std::string("The graphics API, from the next start. Auto picks the best that works; try another "
                           "if the game crashes or draws wrong. In use now: ") +
               VideoRendererName() + ".";
      return {"Renderer", RendererText(v.renderer), s_text.c_str()};""",
"""      s_text = std::string("Графический API — с самого следующего запуска. «Авто» выбирает лучший работающий; "
                           "попробуйте другой, если игра вылетает или рисует неправильно. Сейчас: ") +
               VideoRendererName() + ".";
      return {"Рендерер", RendererText(vals.renderer), s_text.c_str()};""")

rep("""      return {"Camera", v.camera ? "Hold Z to move" : "Original",
              "Hold Z, then tilt with the C-stick and zoom with L / R. Original keeps the game's "
              "fixed camera."};""",
"""      return {"Камера", vals.camera ? "Удерживайте Z" : "Оригинал",
              "Удерживайте Z, наклоняйте C-стиком и приближайте L / R. «Оригинал» оставляет фиксированную "
              "камеру игры."};""")

rep("""      return {"Mouse camera", v.mouse_camera ? "On" : "Off",
              "Click the picture to turn the camera with the mouse (the wheel zooms). Esc or the menu "
              "lets the mouse go."};""",
"""      return {"Камера мышью", vals.mouse_camera ? "Вкл" : "Выкл",
              "Нажмите на картинку, чтобы вращать камеру мышью (колесо — приближение). Esc или меню "
              "освобождает мышь."};""")

rep("""      return {"Battle speed", SpeedText(v.battle_speed),
              "Plays battles faster. Tap Z during a battle to switch speeds."};""",
"""      return {"Скорость боёв", SpeedText(vals.battle_speed),
              "Ускоряет бои. Нажмите Z во время боя, чтобы переключить скорость."};""")

rep("""      return {"Field speed", FieldSpeedText(v.field_speed),
              "Plays cutscenes, walking and sailing faster. Hold Z and press X outside battle to "
              "switch speeds."};""",
"""      return {"Скорость мира", FieldSpeedText(vals.field_speed),
              "Ускоряет ролики, ходьбу и плавание. Удерживайте Z и нажмите X вне боя, чтобы "
              "переключить скорость."};""")

rep("""      return {"Encounters", RateText(v.encounters), "How often random battles happen. Off means none."};""",
"""      return {"Случайные бои", RateText(vals.encounters), "Как часто случаются случайные бои. «Выкл» — боёв не будет."};""")

rep("""      return {"Hold B", v.hold_b ? "No battles while held" : "Off",
              "While you hold B, on foot or sailing, no random battle starts."};""",
"""      return {"Удержание B", vals.hold_b ? "Без боёв при удержании" : "Выкл",
              "Пока вы держите B — пешком или на корабле — случайный бой не начинается."};""")

rep("""      return {"EXP", RateText(v.exp), "Experience from battles, for levelling up."};""",
"""      return {"EXP", RateText(vals.exp), "Опыт из боёв — для повышения уровня."};""")

rep("""      return {"Gold", RateText(v.gold), "Gold won from battles."};""",
"""      return {"Золото", RateText(vals.gold), "Золото, получаемое в боях."};""")

rep("""      return {"Magic EXP", RateText(v.magic_exp), "Magic experience from battles, for learning new spells."};""",
"""      return {"Маг. опыт", RateText(vals.magic_exp), "Магический опыт из боёв — для изучения новых заклинаний."};""")

rep("""      return {"Invincible", v.invincible ? "On (L3 / R3)" : "Off (L3 / R3)",
              "Keeps the party's HP and MP full. L3 or R3 switches it in game."};""",
"""      return {"Бессмертие", vals.invincible ? "Вкл (L3 / R3)" : "Выкл (L3 / R3)",
              "Держит HP и MP отряда полными. L3 или R3 переключает это в игре."};""")

rep("""      std::string value = v.cheats ? "On" : "Off";
      if (n > 0)
        value += " (" + std::to_string(n) + (n == 1 ? " code)" : " codes)");""",
"""      std::string value = vals.cheats ? "Вкл" : "Выкл";
      if (n > 0)
        value += " (" + std::to_string(n) + (n == 1 ? " код)" : " кодов)");""")

rep("""      s_text = n == 0 && skipped == 0 ?
                  "Action Replay / Gecko memory codes from " + file + " in the data folder, Dolphin's format "
                  "(none enabled there yet)." :
                  "The enabled Action Replay / Gecko memory codes in " + file +
                      (skipped ? " (" + std::to_string(skipped) + " skipped: they patch game code or are encrypted; "
                                 "see the log)." : ".");
      return {"Cheats", value, s_text.c_str()};""",
"""      s_text = n == 0 && skipped == 0 ?
                  "Коды памяти Action Replay / Gecko из " + file + " в папке данных, формат Dolphin "
                  "(там пока ничего не включено)." :
                  "Включённые коды Action Replay / Gecko в " + file +
                      (skipped ? " (пропущено: " + std::to_string(skipped) + " — они правят код игры или "
                                 "зашифрованы; см. лог)." : ".");
      return {"Читы", value, s_text.c_str()};""")

rep("""      return {"Volume", v.volume == 0 ? std::string("0% (muted)") : std::to_string(v.volume) + "%",
              "Music and sound effects."};""",
"""      return {"Громкость", vals.volume == 0 ? std::string("0% (тишина)") : std::to_string(vals.volume) + "%",
              "Музыка и звуковые эффекты."};""")

rep("""      return {"Stick dead zone", v.dead_zone <= 0 ? std::string("Off") : std::to_string(v.dead_zone) + "%",
              "Ignores small stick movements. Raise it if a stick drifts."};""",
"""      return {"Мёртвая зона стиков", vals.dead_zone <= 0 ? std::string("Выкл") : std::to_string(vals.dead_zone) + "%",
              "Игнорирует мелкие движения стиков. Поднимите значение, если стик дрейфует."};""")

rep("""      return {"Controller light", v.controller_light ? "By the game" : "Off",
              "A controller with a colour light (DualSense, DualShock 4, Switch Pro) glows sky blue in the "
              "field and on the world map and red in battle. Off leaves the light to the controller."};""",
"""      return {"Подсветка контроллера", vals.controller_light ? "Как у игры" : "Выкл",
              "Контроллер с цветной подсветкой (DualSense, DualShock 4, Switch Pro) светится голубым в поле "
              "и на карте мира и красным в бою. «Выкл» — подсветкой управляет сам контроллер."};""")

rep("""      return {"Rumble", v.rumble ? "On" : "Off", "Controller vibration."};""",
"""      return {"Вибрация", vals.rumble ? "Вкл" : "Выкл", "Вибрация контроллера."};""")

rep("""      return {"Touch controls", v.touch == 1 ? "Always" : v.touch == 2 ? "Off" : "Auto",
              "Auto shows them while no controller is in use (a touch brings them back). Always keeps them "
              "on screen; Off hides them while a controller is connected."};""",
"""      return {"Сенсорное управление", vals.touch == 1 ? "Всегда" : vals.touch == 2 ? "Выкл" : "Авто",
              "«Авто» показывает их, когда контроллер не используется (косновение возвращает). «Всегда» "
              "держит их на экране; «Выкл» скрывает при подключённом контроллере."};""")

rep("""      return {"Touch controls opacity", std::to_string(v.touch_opacity) + "%",
              "How solid the touch controls are drawn: lower shows more of the game through them."};""",
"""      return {"Прозрачность сенсорного управления", std::to_string(vals.touch_opacity) + "%",
              "Насколько плотные сенсорные элементы: чем ниже значение, тем больше игры видно сквозь них."};""")

rep("""      return {"Touch controls size", std::to_string(v.touch_size) + "%",
              "How big the touch controls are (and how far in from the screen's edges)."};""",
"""      return {"Размер сенсорного управления", std::to_string(vals.touch_size) + "%",
              "Насколько большие сенсорные элементы (и как далеко от краёв экрана)."};""")

rep("""      if (GameRegion() == Region::Japan)
        return {"Language", "Japanese", "The Japanese disc is in Japanese only."};
      if (!IsEurope())
        return {"Language", "English", "Other languages need the European disc."};
      if (v.language == s_current.language)
        return {"Language", LANGUAGES[v.language],
                "The game's text. The European disc has English, German, French and Spanish."};
      if (s_restart_confirm)
        return {"Language", "Press " + keys.a + " again to restart",
                "The game starts again at its title screen: play since your last save is lost."};
      return {"Language", LANGUAGES[v.language],
              CanRestart() ? "Restart the game to use it now, or it changes when the game next starts." :
                             "Changes when the game next starts."};""",
"""      if (GameRegion() == Region::Japan)
        return {"Язык", "Японский", "Японский диск только на японском."};
      if (!IsEurope())
        return {"Язык", "Английский", "Другие языки нужны для европейского диска."};
      if (vals.language == s_current.language)
        return {"Язык", LANGUAGES[vals.language],
                "Текст игры. Европейский диск: английский, немецкий, французский и испанский."};
      if (s_restart_confirm)
        return {"Язык", "Нажмите " + keys.a + " ещё раз — перезапустить",
                "Игра начнётся заново с титульного экрана: прогресс после последнего сохранения будет потерян."};
      return {"Язык", LANGUAGES[vals.language],
              CanRestart() ? "Перезапустите игру, чтобы применить сейчас, или изменится со следующего запуска." :
                             "Изменится со следующего запуска."};""")

rep("""      return {"Quit game", s_quit_confirm ? "Press " + keys.a + " again to quit" : std::string("Quit..."),
              "Ends the game: play since your last save is lost."};""",
"""      return {"Выйти из игры", s_quit_confirm ? "Нажмите " + keys.a + " ещё раз — выйти" : std::string("Выйти..."),
              "Завершает игру: прогресс после последнего сохранения будет потерян."};""")

rep("""      return {"Button mapping", "Change...",
              s_keyboard_hints || !s_has_keyboard ?
                  "The controller button and keyboard key for each GameCube button." :
                  "The controller button and keyboard key for each GameCube button. "
                  "The keyboard plays too: Esc opens this menu."};""",
"""      return {"Назначение кнопок", "Изменить...",
              s_keyboard_hints || !s_has_keyboard ?
                  "Кнопка контроллера и клавиша клавиатуры для каждой кнопки GameCube." :
                  "Кнопка контроллера и клавиша клавиатуры для каждой кнопки GameCube. "
                  "С клавиатуры тоже можно играть: Esc открывает это меню."};""")

# --- 1C: hints, mapping page, row_of signature & call sites -------------------------------
rep("""  const auto row_of = [&](Option option) -> Row {""",
    """  const auto row_of = [&](Option option, const Values& vals) -> Row {""")
rep("""        h += row_height(row_of(option), unit);""",
    """        h += row_height(row_of(option, v), unit);""")
rep("""    const Row row = row_of(options[i]);""",
    """    const Row row = row_of(options[i], v);""")
rep("""  const std::string tabs = keys.l + " / " + keys.r + ": tab    ";
  const std::string close = "    " + keys.b + " or Esc: close";""",
    """  const std::string tabs = keys.l + " / " + keys.r + ": \u0432\u043a\u043b\u0430\u0434\u043a\u0430    ";
  const std::string close = "    " + keys.b + " \u0438\u043b\u0438 Esc: \u0437\u0430\u043a\u0440\u044b\u0442\u044c";""")
rep("""      mapping   ? (s_capturing ? std::string("Press the new button or key (Esc, Back or wait: keep the old one)") :
                                 "Up / Down: choose    Left / Right: column    " + keys.a +
                                     (map_row < input_count ? ": change    " : ": reset    ") +
                                     (InputClearable(map_row, map_slot) ? keys.x + ": clear    " : "") +
                                     keys.b + ": back") :
      on_tabs   ? "Left / Right or " + keys.l + " / " + keys.r + ": tab    Down or " + keys.a + ": settings" + close :
      current == Option::SaveState ? tabs + "Up / Down: choose    Left / Right: slot    " + keys.a + ": save" + close :
      current == Option::LoadState ? tabs + "Up / Down: choose    Left / Right: slot    " + keys.a + ": load" + close :
      current == Option::Mapping   ? tabs + "Up / Down: choose    " + keys.a + ": open" + close :
      current == Option::Quit      ? tabs + "Up / Down: choose    " + keys.a + ": quit" + close :
      current == Option::Language && v.language != s_current.language && CanRestart() ?
                                     tabs + "Up / Down: choose    Left / Right: change    " + keys.a + ": restart" + close :
                                     tabs + "Up / Down: choose    Left / Right or " + keys.a + ": change" + close;""",
    """      mapping   ? (s_capturing ? std::string("\u041d\u0430\u0436\u043c\u0438\u0442\u0435 \u043d\u043e\u0432\u0443\u044e \u043a\u043d\u043e\u043f\u043a\u0443 \u0438\u043b\u0438 \u043a\u043b\u0430\u0432\u0438\u0448\u0443 (Esc, Back \u0438\u043b\u0438 \u043e\u0436\u0438\u0434\u0430\u043d\u0438\u0435: \u043e\u0441\u0442\u0430\u0432\u0438\u0442\u044c \u0441\u0442\u0430\u0440\u0443\u044e)") :
                                 "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    \u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e: \u043a\u043e\u043b\u043e\u043d\u043a\u0430    " + keys.a +
                                     (map_row < input_count ? ": \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c    " : ": \u0441\u0431\u0440\u043e\u0441    ") +
                                     (InputClearable(map_row, map_slot) ? keys.x + ": \u043e\u0447\u0438\u0441\u0442\u0438\u0442\u044c    " : "") +
                                     keys.b + ": \u043d\u0430\u0437\u0430\u0434") :
      on_tabs   ? "\u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e \u0438\u043b\u0438 " + keys.l + " / " + keys.r + ": \u0432\u043a\u043b\u0430\u0434\u043a\u0430    \u0412\u043d\u0438\u0437 \u0438\u043b\u0438 " + keys.a + ": \u043d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438" + close :
      current == Option::SaveState ? tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    \u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e: \u0441\u043b\u043e\u0442    " + keys.a + ": \u0441\u043e\u0445\u0440\u0430\u043d\u0438\u0442\u044c" + close :
      current == Option::LoadState ? tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    \u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e: \u0441\u043b\u043e\u0442    " + keys.a + ": \u0437\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c" + close :
      current == Option::Mapping   ? tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    " + keys.a + ": \u043e\u0442\u043a\u0440\u044b\u0442\u044c" + close :
      current == Option::Quit      ? tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    " + keys.a + ": \u0432\u044b\u0439\u0442\u0438" + close :
      current == Option::Language && v.language != s_current.language && CanRestart() ?
                                     tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    \u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e: \u0441\u043c\u0435\u043d\u0430    " + keys.a + ": \u043f\u0435\u0440\u0435\u0437\u0430\u043f\u0443\u0441\u043a" + close :
                                     tabs + "\u0412\u0432\u0435\u0440\u0445 / \u0412\u043d\u0438\u0437: \u0432\u044b\u0431\u043e\u0440    \u0412\u043b\u0435\u0432\u043e / \u0412\u043f\u0440\u0430\u0432\u043e \u0438\u043b\u0438 " + keys.a + ": \u0438\u0437\u043c\u0435\u043d\u0438\u0442\u044c" + close;""")
rep("""  draw->AddText(bold, px(TITLE), at(PAD, y), white, mapping ? "Button mapping" : "Settings");""",
    """  draw->AddText(bold, px(TITLE), at(PAD, y), white, mapping ? "\u041d\u0430\u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435 \u043a\u043d\u043e\u043f\u043e\u043a" : "\u041d\u0430\u0441\u0442\u0440\u043e\u0439\u043a\u0438");""")
rep("""    draw->AddText(ui, px(SMALL), at(column_x[0] + 4.0f, header_y), map_column == 0 ? gold : dim, "Controller");
    draw->AddText(ui, px(SMALL), at(column_x[1] + 4.0f, header_y), map_column == 1 ? gold : dim, "Keyboard");""",
    """    draw->AddText(ui, px(SMALL), at(column_x[0] + 4.0f, header_y), map_column == 0 ? gold : dim, "\u041a\u043e\u043d\u0442\u0440\u043e\u043b\u043b\u0435\u0440");
    draw->AddText(ui, px(SMALL), at(column_x[1] + 4.0f, header_y), map_column == 1 ? gold : dim, "\u041a\u043b\u0430\u0432\u0438\u0430\u0442\u0443\u0440\u0430");""")
rep("""        const char* label = i == input_count ? "Reset controller buttons" : "Reset keyboard keys";""",
    """        const char* label = i == input_count ? "\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c \u043a\u043d\u043e\u043f\u043a\u0438 \u043a\u043e\u043d\u0442\u0440\u043e\u043b\u043b\u0435\u0440\u0430" : "\u0421\u0431\u0440\u043e\u0441\u0438\u0442\u044c \u043a\u043b\u0430\u0432\u0438\u0448\u0438 \u043a\u043b\u0430\u0432\u0438\u0430\u0442\u0443\u0440\u044b";""")
rep("""          const std::string& text = waiting ? std::string(column ? "Press a key..." : "Press a button...") :""",
    """          const std::string& text = waiting ? std::string(column ? "\u041d\u0430\u0436\u043c\u0438\u0442\u0435 \u043a\u043b\u0430\u0432\u0438\u0448\u0443..." : "\u041d\u0430\u0436\u043c\u0438\u0442\u0435 \u043a\u043d\u043e\u043f\u043a\u0443...") :""")

# --- 2: confirm dialog for setting changes ------------------------------------------------
rep("""bool s_capturing = false;
std::vector<std::array<std::string, 2>> s_map_labels;  // the bindings as shown""",
    """bool s_capturing = false;
std::vector<std::array<std::string, 2>> s_map_labels;  // the bindings as shown
// Settings confirm dialog: left/right (and plain A) on a setting row stages the dialog
bool s_setting_confirm = false;
Option s_setting_option = Option::Picture;""")
rep("""void Change(Option option, int direction, bool wrap)
{
  Values& v = s_staged;""",
    """// Rows that apply immediately: changing them opens the confirm dialog instead
bool SettingConfirmable(Option option)
{
  switch (option)
  {
  case Option::SaveState:
  case Option::LoadState:
  case Option::Mapping:
  case Option::Quit:
    return false;
  default:
    return true;
  }
}

void Change(Values& v, Option option, int direction, bool wrap)
{""")
rep("""    Change(option, -1, false);""", """    Change(s_staged, option, -1, false);""")
rep("""    Change(option, 1, false);""", """    Change(s_staged, option, 1, false);""")
rep("""    Change(option, 1, true);""", """    Change(s_staged, option, 1, true);""")
# gate the value-changing keys: dialog instead of an instant change
rep("""  const Option option = rows[s_selected];
  if (pressed & PAD_BUTTON_LEFT)
    Change(s_staged, option, -1, false);
  if (pressed & PAD_BUTTON_RIGHT)
    Change(s_staged, option, 1, false);""",
    """  const Option option = rows[s_selected];
  if (pressed & PAD_BUTTON_LEFT || pressed & PAD_BUTTON_RIGHT)
  {
    if (SettingConfirmable(option))
    {
      s_setting_option = option;
      s_setting_confirm = true;
      return Released(raw);
    }
    if (pressed & PAD_BUTTON_LEFT)
      Change(s_staged, option, -1, false);
    else
      Change(s_staged, option, 1, false);
    return Released(raw);
  }""")
rep("""  else if (pressed & PAD_BUTTON_A)
    Change(s_staged, option, 1, true);""",
    """  else if (pressed & PAD_BUTTON_A)
  {
    if (SettingConfirmable(option))
    {
      s_setting_option = option;
      s_setting_confirm = true;
      return Released(raw);
    }
    Change(s_staged, option, 1, true);
  }""")
# dialog input at the top of the settings-page handler
rep("""  if (pressed & (PAD_BUTTON_UP | PAD_BUTTON_DOWN))
  {
    s_load_confirm = false;
    s_restart_confirm = false;
    s_quit_confirm = false;
  }""",
    """  // Confirm dialog: A applies, B or Esc cancels; nothing else passes through
  if (s_setting_confirm)
  {
    if (pressed & (PAD_BUTTON_A | PAD_BUTTON_B | PAD_BUTTON_START))
    {
      if (pressed & PAD_BUTTON_A)
      {
        Values tmp = s_staged;
        Change(tmp, s_setting_option, 1, true);
        const bool lang_restart =
            s_setting_option == Option::Language && tmp.language != s_current.language && CanRestart();
        s_current = tmp;
        if (lang_restart)
        {
          Close();
          s_restart_requested = true;
          Log("[menu] restart for the language\n");
        }
      }
      s_setting_confirm = false;
    }
    return Released(raw);
  }
  if (pressed & (PAD_BUTTON_UP | PAD_BUTTON_DOWN))
  {
    s_load_confirm = false;
    s_restart_confirm = false;
    s_quit_confirm = false;
  }""")
# dialog rendering at the end of Draw
rep("""  // Footer: the controls for the selected row
  draw->AddRectFilled(at(PAD, footer_y), at(PAD + CONTENT_W, footer_y + 1.0f), IM_COL32(255, 255, 255, 40));
  draw->AddText(ui, px(SMALL), at(PAD, footer_y + 9.0f), dim, hint.c_str());
}""",
    """  // Footer: the controls for the selected row
  draw->AddRectFilled(at(PAD, footer_y), at(PAD + CONTENT_W, footer_y + 1.0f), IM_COL32(255, 255, 255, 40));
  draw->AddText(ui, px(SMALL), at(PAD, footer_y + 9.0f), dim, hint.c_str());

  // Confirm dialog over the menu: A applies the change, B / Esc cancels it
  if (s_setting_confirm)
  {
    Values tmp = s_staged;
    Change(tmp, s_setting_option, 1, true);
    const Row before = row_of(s_setting_option, v);
    const Row after = row_of(s_setting_option, tmp);
    const ImVec2 center = origin + size * 0.5f;
    const float bw = 440.0f * u, bh = 200.0f * u;
    draw->AddRectFilled(origin, origin + size, IM_COL32(0, 0, 0, 150));
    const ImVec2 ba = center - ImVec2(bw * 0.5f, bh * 0.5f);
    const ImVec2 bb = center + ImVec2(bw * 0.5f, bh * 0.5f);
    draw->AddRectFilled(ba, bb, IM_COL32(20, 30, 56, 250), 8.0f * u);
    draw->AddRect(ba, bb, gold, 8.0f * u, 0, std::max(1.0f, 2.0f * u));
    const std::string qtitle = std::string("\u0418\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u00ab") + before.label + "\u00bb?";
    draw->AddText(bold, px(TEXT + 3.0f), ImVec2(ba.x + 20.0f * u, ba.y + 16.0f * u), white, qtitle.c_str());
    const float vy = ba.y + 56.0f * u;
    draw->AddText(ui, px(SMALL), ImVec2(ba.x + 20.0f * u, vy), dim, "\u0411\u044b\u043b\u043e:");
    draw->AddText(ui, px(TEXT), ImVec2(ba.x + 100.0f * u, vy - 2.0f * u), white, before.value.c_str());
    draw->AddText(ui, px(SMALL), ImVec2(ba.x + 20.0f * u, vy + 28.0f * u), dim, "\u0421\u0442\u0430\u043d\u0435\u0442:");
    draw->AddText(ui, px(TEXT), ImVec2(ba.x + 100.0f * u, vy + 26.0f * u), gold, after.value.c_str());
    const std::string qhint = keys.a + ": \u043f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c    " + keys.b + " / Esc: \u043e\u0442\u043c\u0435\u043d\u0430";
    draw->AddText(ui, px(SMALL), ImVec2(ba.x + 20.0f * u, bb.y - 36.0f * u),
                  IM_COL32(190, 200, 220, 255), qhint.c_str());
  }
}""")


# ---- модуль 3: кириллица в шрифтах, вотермарка FERIJ, экран подготовки шейдеров --------
rep("""  const auto add = [](std::initializer_list<std::string> candidates) -> ImFont* {""",
"""  // Menu text is Russian: cover the Cyrillic block and the punctuation it uses
  static constexpr ImWchar k_menu_ranges[] =
      {0x0020, 0x00FF, 0x0400, 0x045F, 0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2022, 0x2026, 0};
  const auto add = [](std::initializer_list<std::string> candidates) -> ImFont* {""")

rep("""        return ImGui::GetIO().Fonts->AddFontFromFileTTF(path.c_str());""",
"""        return ImGui::GetIO().Fonts->AddFontFromFileTTF(path.c_str(), 0.0f, nullptr, k_menu_ranges);""")

rep("""  std::snprintf(count, sizeof(count), "%u of %u", done, total);""",
"""  std::snprintf(count, sizeof(count), "%u из %u", done, total);""")

rep("""          touch ? "Коснитесь, чтобы пропустить" : "Нажмите любую кнопку, чтобы пропустить");
  ImGui::Render();""",
"""          touch ? "Коснитесь, чтобы пропустить" : "Нажмите любую кнопку, чтобы пропустить");
  // FERIJ watermark in the corner
  {
    const float ws = std::floor(15.0f * unit);
    const float ww = title->CalcTextSizeA(ws, FLT_MAX, 0.0f, "FERIJ").x;
    draw->AddText(title, ws,
                  ImVec2(std::floor(static_cast<float>(width) - ww - 14.0f * unit),
                         std::floor(static_cast<float>(height) - ws - 12.0f * unit)),
                  IM_COL32(255, 255, 255, 205), "FERIJ");
  }
  ImGui::Render();""")

rep("""  if (s_mode == Mode::Open)
    Draw(1.0f);""",
"""  if (s_mode == Mode::Open)
  {
    // FERIJ watermark in the corner while the menu is open
    ImFont* wf = s_ui_font ? s_ui_font : ImGui::GetFont();
    const float ws = std::floor(14.0f * unit);
    const float ww = wf->CalcTextSizeA(ws, FLT_MAX, 0.0f, "FERIJ").x;
    ImGui::GetForegroundDrawList()->AddText(
        wf, ws, ImVec2(std::floor(static_cast<float>(width) - ww - 14.0f * unit),
                       std::floor(static_cast<float>(height) - ws - 12.0f * unit)),
        IM_COL32(255, 255, 255, 190), "FERIJ");
    Draw(1.0f);
  }""")
