# PLAN — SoA Legends native port (option B: build from source)
## Status 2026-12-12
- Toolchain READY (no admin needed further): tools/git (MinGit), tools/cmake/.../bin/cmake.exe,
  tools/ninja/ninja.exe, tools/bin/python.bat shim (py -3 = 3.12.10), VS BuildTools 2022 installed,
  LLVM 20.1.8 extracted at tools/clang+llvm-20.1.8-x86_64-pc-windows-msvc.
- Repo: recomp/ = ogdanimal/SkiesOfArcadiaLegends-Recomp @ dev (romhack support).
- User ISO: "Skies of Arcadia Legends (RUS 60).iso" (GEAP8P). DOL extracted: main-eu-disc.dol.
## BLOCKER (decisive test done)
- code_sha256(disc)=26f6b924... vs clean EU input-code-sha256=d9c2cad4... -> CODE differs.
- data_sha256(disc)=b054baf9... vs d1bed82d... -> DATA differs.
- Hash d8a5e55e... found nowhere in repo (no known-change entry). No clean DOL on disc (scanned).
- => applydolpatch.py refuses (pins clean original hashes). Codegen NEEDS the clean EU main.dol
  (d0e9fc91...). tools/dolknown.py makes the original<->hacked diff if BOTH DOLs are available.
## Unblock options (need user)
1. Torrent extras: patch files (.ips/.bps/.xdelta), NFO describing changes -> reverse-apply on
   main-eu-disc.dol recovers clean original (or dolknown.py gives known-change lines directly).
2. Clean GEAP8P dump by user (own disc + GC drive dump; or any legit clean image).
3. Clean EU disc -> full pipeline: build DolRecomp -> ci-codegen(REGIONS=eu,TARGETS=windows) ->
   tools/module-win.bat (GAME_ID=GEAP8P) -> build-release-win.bat configure/build/package -> import ISO.
## In progress
- DolRecomp build started in background (build_dolrecomp.bat -> dolrecomp_build.log); DOL-independent.
