<p align="center">
  <img alt="Арсений Лаунчер" src="/program_info/io.github.arseniylauncher.ArseniyLauncher.svg" width="160">
</p>

<h1 align="center">Арсений Лаунчер</h1>

<p align="center">
  Лаунчер Minecraft — <b>форк</b> <a href="https://github.com/ElyPrismLauncher/Launcher">PineconeMC</a>,
  который сам является форком <a href="https://prismlauncher.org">Prism Launcher</a>.<br/>
  Арсений Лаунчер <b>не</b> связан с PineconeMC, Prism Launcher или Ely.by и не одобрен ими.
</p>

## Что умеет

Всё, что умеет PineconeMC:

- вход через аккаунты Ely.by (OAuth2) и Microsoft;
- скины Ely.by на любых серверах благодаря официальным патчам Authlib;
- несколько независимых сборок Minecraft, установка Forge / Fabric / Quilt / NeoForge;
- установка и обновление модпаков и модов (Modrinth, CurseForge и др.).

## Что изменено относительно PineconeMC

| Что | Было | Стало |
|---|---|---|
| Название | PineconeMC | Арсений Лаунчер |
| Исполняемый файл | `elyprismlauncher` | `arseniylauncher` |
| App ID | `io.github.elyprismlauncher.ElyPrismLauncher` | `io.github.arseniylauncher.ArseniyLauncher` |
| Префикс переменных окружения | `PINECONEMC_` | `ARSENIYLAUNCHER_` |
| Иконка | шишка | пиксельная «А» (`tools/make_icon.py`) |
| Автообновление | релизы PineconeMC | выключено (см. ниже) |
| Установщик Windows | `PineconeMC-Setup.exe` | `ArseniyLauncher-Setup.exe` |

Сервера метаданных (`meta.pineconemc.ru`), новости и Ely.by Client ID оставлены
от PineconeMC — без них лаунчер не сможет скачивать версии игры и входить в Ely.by.
Их можно заменить своими через параметры CMake (`Launcher_META_URL`,
`Launcher_NEWS_RSS_URL`, `Launcher_ELY_CLIENT_ID` и т. д. в `CMakeLists.txt`).

## Сборка

Нужны CMake ≥ 3.25, компилятор C++20, Qt 6, Java (JDK 17+) и Ninja.
Подробная инструкция по зависимостям — в
[документации Prism Launcher](https://prismlauncher.org/wiki/development/build-instructions/).

```sh
git submodule update --init --recursive
cmake --preset windows_msvc      # или linux / macos / windows_mingw
cmake --build --preset windows_msvc --config Release
cmake --install build --prefix install
```

Готовый лаунчер окажется в папке `install`.

### Свой репозиторий

Перед публикацией укажите адрес своего репозитория:

```sh
cmake --preset windows_msvc \
  -DLauncher_Git=https://github.com/ВАШ_НИК/ArseniyLauncher \
  -DLauncher_BUG_TRACKER_URL=https://github.com/ВАШ_НИК/ArseniyLauncher/issues \
  -DLauncher_UPDATER_GITHUB_REPO=https://github.com/ВАШ_НИК/ArseniyLauncher
```

Последний параметр включает автообновление из ваших релизов на GitHub
(нужен ещё `-DLauncher_BUILD_ARTIFACT=...`, как в `.github/workflows`).

## Иконка

Иконка рисуется скриптом, поменять цвета или букву можно прямо в нём:

```sh
python tools/make_icon.py
```

## Лицензия

GPL-3.0, как и у PineconeMC и Prism Launcher (см. `LICENSE` и `COPYING.md`).
Если вы распространяете сборки Арсений Лаунчера, вы обязаны также открыть
исходный код со всеми изменениями. Исходный README PineconeMC сохранён в
`README.PineconeMC.md`.
