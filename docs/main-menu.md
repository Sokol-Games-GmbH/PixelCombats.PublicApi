# Главное меню и настройка комнаты

Что режим может настроить до входа в комнату. Модуль API главного меню: `pixel_combats/mainmenu`.

## Коротко
- **Скрипт режима в главном меню не выполняется.** Клиент запускает только `client/room/gamemode.js`, и только внутри комнаты.
- Модуль `pixel_combats/mainmenu` описан в API, но режиму сейчас недоступен. Объекты меню живут в сцене меню, а скрипт режима — в сцене комнаты.
- Всё, что режим настраивает до комнаты, задаётся в `gamemode.json`: название, описание, галочки и списки в окне создания комнаты, списки карт, фильтр карт, версии клиента.
- В комнате выбранные значения читаются через `GameMode.Parameters`.

## Что настраивается в `gamemode.json`

| Поле | Где видно игроку | Как прочитать в режиме |
|---|---|---|
| `Name`, `Description` | Каталог режимов, список комнат | — |
| `Parameters.Bool` | Галочки в окне создания комнаты | `GameMode.Parameters.GetBool(name)` |
| `Parameters.Dropdown` | Выпадающие списки в окне создания комнаты | `GameMode.Parameters.GetString(name)` |
| `ParametersDeclaration` | Не видно; задаёт тип и значение по умолчанию | `GetInt`, `GetFloat`, `GetBool`, `GetString` |
| `MapLists` | Выбор списка карт при создании комнаты | Параметры из `MapLists[].Parameters` — тем же `GetString` и т. п. |
| `MapFilter` | Какие карты можно выбрать | — |
| `StartClientVersion`, `EndClientVersion` | Комната с режимом недоступна на неподходящей версии клиента | — |

Все поля подробно описаны в [Пакете режима](mode-package.md#gamemodejson).

### Откуда берётся значение параметра
Клиент собирает значение в таком порядке, каждый следующий шаг перекрывает предыдущий:
1. Значение по умолчанию из `ParametersDeclaration` и из `Default` у `Parameters.Bool` и `Parameters.Dropdown`.
2. Параметры выбранного списка карт из `MapLists[].Parameters`.
3. То, что игрок выбрал при создании комнаты.

Если параметра нет ни в одном источнике, `GetBool` вернёт `false`, `GetInt` и `GetFloat` — `0`, `GetString` — пустую строку. Ошибки не будет, поэтому опечатку в имени легко не заметить.

`GameMode.Parameters.GameLength` — то же, что `GetString('GameLength')`. Так официальные режимы получают размер карты (`S`, `M`, `L`, `XL`) из списка карт.

## Члены модуля `pixel_combats/mainmenu`
Для справки. Из режима эти объекты сейчас не вызываются.

| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `menu.ItemsService` | свойство → настройки меню | Фейерверки, ёлка, цвет неба в меню. | ≤1.733 | **Не работает**: реализации в клиенте нет. |
| `RoomConstructor.TryCreateRoom(params)` | метод → обещание bool | Создать комнату. | ≤1.733 | Используется самим меню. Режиму недоступен. |
| `RoomConstructor.OnRoomCreated` | событие `(params, constructor)` | Комната создана. | ≤1.733 | Режиму недоступно. |
| `Rooms.MakeRequestAsync(...)` | метод → обещание списка комнат | Запросить список комнат. | ≤1.733 | Режиму недоступно. |
| `Rooms.GetRoomByNameAsync(name)` | метод → обещание комнаты | Найти комнату по имени. | ≤1.733 | Режиму недоступно. |
| `Rooms.ShowDetails(room)` | метод | Открыть подробности комнаты. | ≤1.733 | Режиму недоступно. |
| `Rooms.OnRoomDetailsRequest` | событие `(room, service)` | Запрошены подробности комнаты. | ≤1.733 | Режиму недоступно. |

Если API главного меню когда-нибудь станет доступно режимам, это появится в [журнале изменений](../CHANGELOG.md) и на этой странице.

## Примеры

`gamemode.json` с галочкой и выпадающим списком:

```json
{
  "ApiVersion": 2,
  "Name": "Моя арена",
  "Description": "Бой двух команд",
  "StartClientVersion": 733,
  "MapLists": [
    { "MapListId": 324, "Name": "Официальные карты" }
  ],
  "Parameters": {
    "Bool": [
      { "Name": "FriendlyFire", "DisplayName": "GmParams/FriendlyFire", "Default": false, "Order": 1 }
    ],
    "Dropdown": [
      {
        "Name": "RoundLength",
        "DisplayName": "Длина раунда",
        "Default": "Short",
        "Order": 2,
        "Variants": [
          { "Name": "Short", "DisplayName": "Короткий" },
          { "Name": "Long", "DisplayName": "Длинный" }
        ]
      }
    ]
  }
}
```

Чтение в `client/room/gamemode.js`:

```js
import { GameMode, Damage } from 'pixel_combats/room';

Damage.GetContext().FriendlyFire.Value = GameMode.Parameters.GetBool('FriendlyFire');

const length = GameMode.Parameters.GetString('RoundLength');
const roundSeconds = length === 'Long' ? 600 : 300;
```

## Подводные камни
- Не пишите код для главного меню в `client/`: клиент его не запустит. Папки вроде `client/mainmenu/` ничего не дают.
- Имена параметров чувствительны к регистру. `GetBool('friendlyfire')` не найдёт `FriendlyFire` и вернёт `false`.
- `MapListId` — id существующего списка карт в игре. `324` — официальные карты, этот список используют официальные режимы. Как узнать id своего списка, здесь пока не описано.
- Новые поля `gamemode.json` применяются после обновления режима кнопкой «ИЗ GITHUB». Применяются ли они к уже открытым комнатам — не проверено.

## Связанные страницы
- [Пакет режима](mode-package.md)
- [GameMode](api/game-mode.md)
- [Первый режим за 10 минут](getting-started.md)
