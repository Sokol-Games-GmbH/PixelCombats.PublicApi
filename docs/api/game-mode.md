# GameMode

Описание текущего режима и значения его параметров, которые выбрал создатель комнаты.

| | |
|---|---|
| **Импорт** | `import { GameMode } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | записи нет, только чтение |
| **C#-интерфейс** | [`IGameModeService.cs`](../../Api/RoomServer/Services/GameMode/IGameModeService.cs) (типы `GameModeParametersValues` и `GameModeMeta` в `Api/` не входят) |

## Коротко

- `GameMode.Parameters` — значения параметров режима в этой комнате. Ими пользуются все официальные режимы.
- Значение складывается так: значение по умолчанию из `gamemode.json` → значения выбранного списка карт → значения, сохранённые в комнате.
- Неизвестное имя параметра не вызывает ошибку: возвращается значение по умолчанию для типа.
- Читать можно у любого игрока.

## Содержание

- [Служба `GameMode`](#служба-gamemode): [`Parameters`](#parameters) · [`Value`](#value)
- [Параметры `GameModeParametersValues`](#параметры-gamemodeparametersvalues): [`GameLength`](#gamelength) · [`GetBool(name)`](#getboolname) · [`GetInt(name)`](#getintname) · [`GetFloat(name)`](#getfloatname) · [`GetString(name)`](#getstringname)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `GameMode`

### Свойства

#### `Parameters`

```ts
readonly Parameters: GameModeParametersValues
```

Значения параметров режима в комнате. Члены — в разделе [`GameModeParametersValues`](#параметры-gamemodeparametersvalues).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Value`

```ts
readonly Value: GameModeMeta
```

Описание режима: имя, отображаемое имя, версия и другие поля.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Официальные режимы его не используют. Какие поля доступны из JS, не проверено.

## Параметры `GameModeParametersValues`

Доступ: `GameMode.Parameters`.

### Свойства

#### `GameLength`

```ts
readonly GameLength: string
```

Длительность матча: `"S"`, `"M"`, `"L"` или `"XL"`. То же, что `GetString("GameLength")`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Если параметр не задан — пустая строка.

### Методы

#### `GetBool(name)`

```ts
GetBool(name: string): boolean
```

Логический параметр.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя параметра из `gamemode.json` |

**Возвращает:** значение или `false`, если такого параметра нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetInt(name)`

```ts
GetInt(name: string): number
```

Целочисленный параметр.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя параметра из `gamemode.json` |

**Возвращает:** значение или `0`, если такого параметра нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetFloat(name)`

```ts
GetFloat(name: string): number
```

Дробный параметр.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя параметра из `gamemode.json` |

**Возвращает:** значение или `0`, если такого параметра нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetString(name)`

```ts
GetString(name: string): string
```

Строковый параметр, в том числе значение из выпадающего списка.

| Параметр | Тип | Что это |
|---|---|---|
| `name` | `string` | имя параметра из `gamemode.json` |

**Возвращает:** значение или пустую строку, если такого параметра нет.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// прочитать флаг и длительность матча из параметров режима
import { GameMode } from 'pixel_combats/room';

const MapRotation = GameMode.Parameters.GetBool('MapRotation');

function getGameTime() {
	switch (GameMode.Parameters.GameLength) {
		case 'S': return 300;
		case 'L': return 900;
		case 'XL': return 1200;
		default: return 600; // 'M' и незаданное значение
	}
}
```

## Подводные камни

- Опечатка в имени не видна: `GetBool('MapRotaton')` вернёт `false` без ошибки. Держите имена параметров в константах.
- Регистр важен: имена сравниваются посимвольно.
- Список карт задаёт значения. Когда в окне создания комнаты выбирают список карт или режим вызывает `NewGame.RestartGame(data)` со сменой списка, значения списка перекрывают прежние.
- Параметры объявляются в `gamemode.json`. Как объявить параметр и его отображаемое имя — в [Пакет режима](../mode-package.md).

## См. также

- [Пакет режима](../mode-package.md) — `gamemode.json` и объявление параметров
- [Localization](localization.md) — отображаемые имена параметров
- [NewGame](new-game.md) — смена списка карт пересчитывает параметры
