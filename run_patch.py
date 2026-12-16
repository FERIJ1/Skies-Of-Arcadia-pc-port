# -*- coding: utf-8 -*-
# Запускает patch_ru.py и применяет результат к menu.cpp (UTF-8 с BOM, чтобы MSVC
# корректно прочитал кириллицу; переводы строк исходника сохраняются).
import sys

ns = {"__name__": "__main__"}
exec(compile(open("patch_ru.py", encoding="utf-8").read(), "patch_ru.py", "exec"), ns)
fails = ns["fails"]
if fails:
    print("FAILED replacements:")
    for f in fails:
        print("  found=%d want=%d: %s" % (f[1], f[2], f[0]))
    sys.exit(1)
src, crlf, PATH = ns["src"], ns["crlf"], ns["PATH"]
out = src.replace("\n", "\r\n") if crlf else src
open(PATH, "wb").write(b"\xef\xbb\xbf" + out.encode("utf-8"))
print("menu.cpp patched OK (BOM utf-8, %s)" % ("CRLF" if crlf else "LF"))
