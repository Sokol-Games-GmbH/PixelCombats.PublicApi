# Главное меню (`pixel_combats/mainmenu`)

API главного меню: оформление меню, создание комнаты и список комнат. Сейчас режиму недоступно — всё, что режим настраивает до входа в комнату, задаётся в `gamemode.json`.

| | |
|---|---|
| **Импорт** | `import { menu, RoomConstructor, Rooms } from 'pixel_combats/mainmenu';` — режиму сейчас недоступно |
| **Что это** | службы главного меню клиента: `menu`, `RoomConstructor`, `Rooms` |
| **Запись** | режиму недоступно: скрипт режима в главном меню не выполняется |
| **C#-интерфейс** | [`IMenuApi.cs`](../Api/Client/MainMenu/IMenuApi.cs), [`IMenuItemsService.cs`](../Api/Client/MainMenu/Services/MenuItems/IMenuItemsService.cs), [`IRoomConstructor.cs`](../Api/Client/MainMenu/Services/RoomConstructor/IRoomConstructor.cs), [`RoomCreationParameters.cs`](../Api/Client/MainMenu/Services/RoomConstructor/RoomCreationParameters.cs), [`IRoomListService.cs`](../Api/Client/MainMenu/Services/RoomList/IRoomListService.cs), [`IRoomHandler.cs`](../Api/Client/MainMenu/Services/RoomList/IRoomHandler.cs) |

## Коротко

- Скрипт режима в главном меню не выполняется. Клиент запускает только `client/room/gamemode.js`, и только внутри комнаты.
- Модуль `pixel_combats/mainmenu` описан в API, но режиму сейчас недоступен: объекты меню живут в сцене меню, а скрипт режима — в сцене комнаты. Члены ниже — для справки.
- Всё, что режим настраивает до комнаты, задаётся в `gamemode.json`: название, описание, галочки и списки в окне создания комнаты, списки карт, фильтр карт, версии клиента ([как](#что-настраивать-вместо-меню-gamemodejson)).
- В комнате выбранные значения читаются через `GameMode.Parameters`.

## Содержание

- [Служба `menu`](#служба-menu): [`ItemsService`](#itemsservice--не-работает) · [настройки меню `IMenuItemsService`](#настройки-меню-imenuitemsservice): [`Fireworks`](#fireworks--не-работает) · [`CristmasTree`](#cristmastree--не-работает) · [`SkyColor`](#skycolor--не-работает) · [`OnFireworks`](#onfireworks--не-работает) · [`OnCristmassTree`](#oncristmasstree--не-работает) · [`OnSkyColor`](#onskycolor--не-работает)
- [Служба `RoomConstructor`](#служба-roomconstructor): [`TryCreateRoom(parameters, ct)`](#trycreateroomparameters-ct) · [`OnRoomCreated`](#onroomcreated) · [тип `RoomCreationParameters`](#тип-roomcreationparameters)
- [Служба `Rooms`](#служба-rooms): [`ShowDetails(room)`](#showdetailsroom) · [`GetRoomByNameAsync(roomName)`](#getroombynameasyncroomname) · [`MakeRequestAsync(filter, onlyCompatibleVersions, includeFullRooms)`](#makerequestasyncfilter-onlycompatibleversions-includefullrooms) · [`OnRoomDetailsRequest`](#onroomdetailsrequest) · [типы ответов](#типы-ответов-getroomsresponce-и-roomjoinresult)
- [Комната `IRoomHandler`](#комната-iroomhandler): [`Name`](#name) · [`PlayersMax`](#playersmax) · [`PlayersCount`](#playerscount) · [`HasPassword`](#haspassword) · [`IsExperimental`](#isexperimental) · [`IsOpen`](#isopen) · [`MinLvl`](#minlvl) · [`GameMode`](#gamemode) · [`GameModeParameters`](#gamemodeparameters) · [`Map`](#map) · [`IsFull`](#isfull) · [`IsClientVersionCorrectForGameMode`](#isclientversioncorrectforgamemode) · [`NetworkVersion`](#networkversion) · [`MapListId`](#maplistid) · [`Join(password)`](#joinpassword)
- [Фильтр комнат `IRoomsFilter`](#фильтр-комнат-iroomsfilter): [`FilterRoom(room)`](#filterroomroom)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `menu`

### Свойства

#### `ItemsService` — не работает

```ts
readonly ItemsService: IMenuItemsService
```

Задуман как переключатель оформления меню: фейерверки, ёлка, цвет неба.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации в клиенте нет. Замены пока нет.

## Настройки меню `IMenuItemsService`

Доступ: `menu.ItemsService`. Члены перечислены для справки: служба не работает. Подробнее о каждом — в разделах ниже.

| Член | Тип | Что это |
|---|---|---|
| `Fireworks` | `boolean` | фейерверки на заднем плане |
| `CristmasTree` | `boolean` | новогодняя ёлка (имя пишется так) |
| `SkyColor` | `Color` | цвет неба |
| `OnFireworks` | событие | изменилось `Fireworks` |
| `OnCristmassTree` | событие | изменилось `CristmasTree` |
| `OnSkyColor` | событие | изменилось `SkyColor` |

### Свойства

#### `Fireworks` — не работает

```ts
Fireworks: boolean
```

Фейерверки на заднем плане меню. Свойство для чтения и записи.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

#### `CristmasTree` — не работает

```ts
CristmasTree: boolean
```

Новогодняя ёлка в меню. Имя пишется именно так. Свойство для чтения и записи.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

#### `SkyColor` — не работает

```ts
SkyColor: Color
```

Делает небо меню заданного цвета. Свойство для чтения и записи.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

### События

#### `OnFireworks` — не работает

```ts
OnFireworks.Add((service: IMenuItemsService) => void)
```

Изменилось `Fireworks`. В C# это обычное событие `event Action<IMenuItemsService>`.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

#### `OnCristmassTree` — не работает

```ts
OnCristmassTree.Add((service: IMenuItemsService) => void)
```

Изменилось `CristmasTree`. Имя события пишется с двумя `s`, в отличие от свойства. В C# это обычное событие `event Action<IMenuItemsService>`.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

#### `OnSkyColor` — не работает

```ts
OnSkyColor.Add((service: IMenuItemsService) => void)
```

Изменилось `SkyColor`. В C# это обычное событие `event Action<IMenuItemsService>`.

**С версии:** ≤1.733 · **Где работает:** нигде (реализации в клиенте нет)

> [!CAUTION]
> **Не работает**: реализации `IMenuItemsService` в клиенте нет. Замены пока нет.

## Служба `RoomConstructor`

### Методы

#### `TryCreateRoom(parameters, ct)`

```ts
TryCreateRoom(parameters: RoomCreationParameters, ct?: CancellationToken): Promise<boolean>
```

Пытается создать комнату. Этим пользуется само меню.

| Параметр | Тип | Что это |
|---|---|---|
| `parameters` | `RoomCreationParameters` | параметры комнаты ([тип](#тип-roomcreationparameters)) |
| `ct` | `CancellationToken` | токен отмены; в C# необязательный |

**Возвращает:** обещание `boolean` — удалось ли создать комнату.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- В C# есть второй, необязательный аргумент — токен отмены.

> [!NOTE]
> В интерфейсе `IRoomConstructor` у `ct` есть значение по умолчанию — пустой токен (`new()`), который никогда не отменяется. В JS клиент кладёт под именем `RoomConstructor` сам объект `RoomConstructorService`, а у его метода `TryCreateRoom(parameters, ct)` значения по умолчанию нет. Как движок Jint заполняет пропущенный из JS `ct`, по коду клиента не видно: Jint подключён готовой библиотекой. Если токен отменён, метод возвращает `false` без сообщения об ошибке.

### События

#### `OnRoomCreated`

```ts
OnRoomCreated.Add((parameters: RoomCreationParameters, constructor: RoomConstructor) => void)
```

Комната создана.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

### Тип `RoomCreationParameters`

| Поле | Тип | Что это |
|---|---|---|
| `RoomName` | `string` | имя комнаты |
| `Password` | `string` | пароль комнаты |
| `MaxPlayers` | `number` | максимум игроков |
| `GameMode` | `GameModeMeta` | источник режима |
| `Map` | `MapMeta` | карта при создании комнаты |
| `MapListId` | `number \| null` | id списка карт |
| `MapListSourceType` | `MapListSourceTypes` | тип источника списков карт |
| `Parameters` | `GameModeParametersValues` | параметры для режима |
| `IsCustomMap` | `boolean`, только чтение | карта своя (файл или данные комнаты) |

## Служба `Rooms`

### Методы

#### `ShowDetails(room)`

```ts
ShowDetails(room: IRoomHandler): void
```

Открывает подробности комнаты.

| Параметр | Тип | Что это |
|---|---|---|
| `room` | `IRoomHandler` | комната ([тип](#комната-iroomhandler)) |

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `GetRoomByNameAsync(roomName)`

```ts
GetRoomByNameAsync(roomName: string): Promise<IRoomHandler | null>
```

Ищет комнату по имени.

| Параметр | Тип | Что это |
|---|---|---|
| `roomName` | `string` | имя комнаты |

**Возвращает:** обещание комнаты или `null`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `MakeRequestAsync(filter, onlyCompatibleVersions, includeFullRooms)`

```ts
MakeRequestAsync(filter?: IRoomsFilter | null, onlyCompatibleVersions?: boolean, includeFullRooms?: boolean): Promise<GetRoomsResponce>
```

Запрашивает список комнат.

| Параметр | Тип | Что это |
|---|---|---|
| `filter` | `IRoomsFilter \| null` | фильтр комнат; `null` — все комнаты |
| `onlyCompatibleVersions` | `boolean` | только совместимые версии; по умолчанию `true` |
| `includeFullRooms` | `boolean` | включать полные комнаты; по умолчанию `false` |

**Возвращает:** обещание `GetRoomsResponce` ([тип](#типы-ответов-getroomsresponce-и-roomjoinresult)).

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- В C# есть второй вариант с четвёртым аргументом — токеном отмены.

### События

#### `OnRoomDetailsRequest`

```ts
OnRoomDetailsRequest.Add((room: IRoomHandler, service: Rooms) => void)
```

Запрошены подробности комнаты.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

## Комната `IRoomHandler`

Элемент списка комнат. Все поля только для чтения. Подробнее о каждом — в разделах ниже.

| Член | Тип | Что это |
|---|---|---|
| `Name` | `string` | имя комнаты |
| `PlayersMax` | `number` | максимум игроков |
| `PlayersCount` | `number` | игроков сейчас |
| `HasPassword` | `boolean` | у комнаты есть пароль |
| `IsExperimental` | `boolean` | экспериментальная комната разработчика |
| `IsOpen` | `boolean` | `false` — войти нельзя |
| `MinLvl` | `number` | минимальный уровень или `0` |
| `GameMode` | `GameModeMeta` | режим |
| `GameModeParameters` | `GameModeParametersValues` | значения параметров режима |
| `Map` | `MapMeta` | карта |
| `IsFull` | `boolean` | комната полная |
| `IsClientVersionCorrectForGameMode` | `boolean` | версия режима подходит этому клиенту |
| `NetworkVersion` | `string` | версия сетевого протокола |
| `MapListId` | `number \| null` | выбранный официальный список карт |
| `Join(password?)` | `Promise<RoomJoinResult>` | войти в комнату |

### Свойства

#### `Name`

```ts
readonly Name: string
```

Имя комнаты.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `PlayersMax`

```ts
readonly PlayersMax: number
```

Максимум игроков в комнате. Если данных о комнате нет, клиент возвращает `0`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `PlayersCount`

```ts
readonly PlayersCount: number
```

Сколько игроков в комнате сейчас. Если данных о комнате нет, клиент возвращает `0`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `HasPassword`

```ts
readonly HasPassword: boolean
```

`true`, если у комнаты есть пароль. Тогда `Join()` без аргумента сначала просит игрока ввести пароль.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `IsExperimental`

```ts
readonly IsExperimental: boolean
```

`true`, если это экспериментальная комната, созданная разработчиком.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `IsOpen`

```ts
readonly IsOpen: boolean
```

Если `false`, войти в комнату нельзя никак. Если данных о комнате нет, клиент возвращает `false`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `MinLvl`

```ts
readonly MinLvl: number
```

Минимальный уровень игрока для входа или `0`. Если уровень игрока ниже, `Join` показывает сообщение и не входит в комнату.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `GameMode`

```ts
readonly GameMode: GameModeMeta
```

Игровой режим комнаты. Если данных о комнате нет, клиент возвращает пустой `GameModeMeta`, а не `null`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `GameModeParameters`

```ts
readonly GameModeParameters: GameModeParametersValues
```

Значения параметров игрового режима, выбранные при создании комнаты. Если данных нет, клиент возвращает пустой набор значений.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `Map`

```ts
readonly Map: MapMeta
```

Карта комнаты. Если данных о комнате нет, клиент возвращает пустой `MapMeta`, а не `null`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `IsFull`

```ts
readonly IsFull: boolean
```

`true`, если комната полная. Клиент считает так: `PlayersCount` равно `PlayersMax`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

#### `IsClientVersionCorrectForGameMode`

```ts
readonly IsClientVersionCorrectForGameMode: boolean
```

`true`, если версия режима подходит этому клиенту. Клиент сравнивает свою версию со `StartClientVersion` и `EndClientVersion` режима; `0` означает «без ограничения».

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- Если значение `false`, `Join` не входит в комнату и возвращает ошибку о несовместимой версии режима.

#### `NetworkVersion`

```ts
readonly NetworkVersion: string
```

Версия сетевого протокола комнаты.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- Если она не совпадает с версией сетевой игры клиента, `Join` не входит в комнату и возвращает ошибку о несовместимой версии клиента.

#### `MapListId`

```ts
readonly MapListId: number | null
```

Выбранный официальный список карт, если он есть; иначе `null`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

### Методы

#### `Join(password)`

```ts
Join(password: string): Promise<RoomJoinResult>
Join(): Promise<RoomJoinResult>
```

Пытается войти в комнату. Есть два варианта: с паролем и без аргумента.

| Параметр | Тип | Что это |
|---|---|---|
| `password` | `string` | пароль комнаты; во втором варианте не передаётся |

**Возвращает:** обещание `RoomJoinResult` ([тип](#типы-ответов-getroomsresponce-и-roomjoinresult)): `IsJoined` и текст ошибки в `Error`.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- `Join()` без аргумента: если у комнаты есть пароль, клиент просит игрока ввести его; если игрок отменил ввод, результат — `IsJoined: false`.
- Пока идёт вход в одну комнату, новый вызов `Join` завершается исключением.

### Типы ответов `GetRoomsResponce` и `RoomJoinResult`

| Тип | Поле | Тип поля | Что это |
|---|---|---|---|
| `GetRoomsResponce` | `IsError` | `boolean` | произошла ошибка |
| `GetRoomsResponce` | `ErrorString` | `string` | текст ошибки |
| `GetRoomsResponce` | `Rooms` | `IRoomHandler[]` | список комнат |
| `RoomJoinResult` | `IsJoined` | `boolean` | войти удалось |
| `RoomJoinResult` | `Error` | `string \| null` | ошибка входа |

## Фильтр комнат `IRoomsFilter`

Фильтр для `MakeRequestAsync`: решает, попадёт ли комната в список.

### Методы

#### `FilterRoom(room)`

```ts
FilterRoom(room: IRoomHandler): boolean
```

Проверяет комнату из списка комнат.

| Параметр | Тип | Что это |
|---|---|---|
| `room` | `IRoomHandler` | проверяемая комната ([тип](#комната-iroomhandler)) |

**Возвращает:** `true`, если комната подходит.

**С версии:** ≤1.733 · **Где работает:** режиму недоступно

- В C# есть готовый фильтр по имени: `RoomFilters.Name(roomName)` оставляет комнаты, у которых `Name` совпадает с `roomName`.

## Примеры

`gamemode.json` с галочкой и выпадающим списком в окне создания комнаты:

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

```js
// client/room/gamemode.js: прочитать выбор игрока при создании комнаты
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
- Если API главного меню станет доступно режимам, это появится в [журнале изменений](../CHANGELOG.md) и на этой странице.

### Что настраивать вместо меню: `gamemode.json`

| Поле | Где видно игроку | Как прочитать в режиме |
|---|---|---|
| `Name`, `Description` | каталог режимов, список комнат | — |
| `Parameters.Bool` | галочки в окне создания комнаты | `GameMode.Parameters.GetBool(name)` |
| `Parameters.Dropdown` | выпадающие списки в окне создания комнаты | `GameMode.Parameters.GetString(name)` |
| `ParametersDeclaration` | не видно; тип и значение по умолчанию | `GetInt`, `GetFloat`, `GetBool`, `GetString` |
| `MapLists` | выбор списка карт при создании комнаты | `MapLists[].Parameters` — тем же `GetString` и т. п. |
| `MapFilter` | какие карты можно выбрать | — |
| `StartClientVersion`, `EndClientVersion` | режим недоступен на неподходящей версии клиента | — |

Все поля подробно описаны в [Пакете режима](mode-package.md#gamemodejson).

### Откуда берётся значение параметра

Клиент собирает значение в таком порядке, каждый следующий шаг перекрывает предыдущий:

1. Значение по умолчанию из `ParametersDeclaration` и из `Default` у `Parameters.Bool` и `Parameters.Dropdown`.
2. Параметры выбранного списка карт из `MapLists[].Parameters`.
3. То, что игрок выбрал при создании комнаты.

Если параметра нет ни в одном источнике, `GetBool` вернёт `false`, `GetInt` и `GetFloat` — `0`, `GetString` — пустую строку. Ошибки не будет, поэтому опечатку в имени легко не заметить.

`GameMode.Parameters.GameLength` — то же, что `GetString('GameLength')`. Так официальные режимы получают размер карты (`S`, `M`, `L`, `XL`) из списка карт.

## См. также

- [Пакет режима](mode-package.md) — `gamemode.json`
- [GameMode](api/game-mode.md) — `Parameters`
- [Первый режим за 10 минут](getting-started.md)
