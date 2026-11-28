# NAIOM Compatibility Patcher (NieR:Automata)

A simple open-source patcher that fixes **NAIOM (NieR:Automata Input Overhaul Mod)** on the latest Steam version of **NieR:Automata**.

> **Note:** This repo does **not** include any original NAIOM files (`dinput8.dll`). You still download the mod from its official Nexus Mods page — this tool just updates the offsets in your local copy.

## What's the problem?

After the Steam language update for NieR:Automata, the game's internal code shifted, so NAIOM can no longer find the 11 functions it hooks into and throws a `The mod is not compatible with this version of the game` error on startup.

Instead of downgrading the game or installing heavy third-party frameworks, this patcher updates all 11 patterns directly inside `dinput8.dll` in one click.

## How to use

1. Install the original **NAIOM** mod from Nexus Mods into your `NieRAutomata` folder (where `NieRAutomata.exe` and `dinput8.dll` are located).
2. Download `NAIOM_Patcher.exe` from the [Releases](../../releases) page and drop it into the same folder.
3. Make sure the game is closed and run `NAIOM_Patcher.exe`.
4. It will automatically create a backup (`dinput8.dll.bak`) and patch all 11 patterns.
5. Launch the game and play!

### Run from source (optional)

Requires Python 3.10+ (standard library only):

```bash
python patcher_naiom.py
```

---

# Патчер совместимости NAIOM (NieR:Automata)

Простой патчер с открытым исходным кодом, который чинит работу **NAIOM (NieR:Automata Input Overhaul Mod)** на актуальной версии **NieR:Automata** в Steam.

> **Важно:** В этом репозитории **нет** оригинальных файлов мода (`dinput8.dll`). Вы качаете сам мод с официальной страницы на Nexus Mods — патчер лишь обновляет смещения в вашей локальной копии.

## В чём проблема?

После языкового обновления NieR:Automata в Steam адреса функций внутри игры сдвинулись, поэтому NAIOM больше не может найти 11 нужных участков кода и при запуске выдаёт ошибку `The mod is not compatible with this version of the game`.

Чтобы не откатывать версию игры и не ставить лишние тяжёлые моды, этот патчер в один клик обновляет все 11 паттернов прямо внутри `dinput8.dll`.

Чтобы не откатывать версию игры и не ставить лишние тяжёлые моды, этот патчер в один клик обновляет все 11 сигнатур прямо внутри `dinput8.dll`.

## Как пользоваться

1. Установите оригинальный мод **NAIOM** с Nexus Mods в папку с игрой `NieRAutomata` (где лежат `NieRAutomata.exe` и `dinput8.dll`).
2. Скачайте `NAIOM_Patcher.exe` из раздела [Releases](../../releases) и закиньте в ту же папку.
3. Убедитесь, что игра закрыта, и запустите `NAIOM_Patcher.exe`.
4. Патчер сам сделает резервную копию (`dinput8.dll.bak`) и обновит все 11 паттернов.
5. Запускайте игру и играйте!
