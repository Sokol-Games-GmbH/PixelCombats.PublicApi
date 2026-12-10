# Permissions

Разрешения режима, которые задаются файлом в пакете режима.

| | |
|---|---|
| **Импорт** | `import { Permissions } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | из скрипта нельзя: разрешения задаёт файл `client/room/permissions.json` |
| **C#-интерфейс** | [`IPermissionsService.cs`](../../Api/RoomServer/Services/Permissions/IPermissionsService.cs) (там же `RoomPermissions`) |

## Коротко

- Разрешения читаются из файла `client/room/permissions.json` в пакете режима.
- Сейчас есть одно разрешение — `CloseRoom`: можно ли режиму закрывать комнату через [`Room.Close()`](room.md).
- Нет файла или в нём ошибка — действуют разрешения по умолчанию: всё запрещено.
- Из скрипта разрешения можно только прочитать.

## Содержание

- [Служба `Permissions`](#служба-permissions): [`Value`](#value) · [файл `permissions.json`](#файл-permissionsjson) · [`GAME_MODE_ROOM_PERMISSIONS`](#game_mode_room_permissions)
- [Разрешения `RoomPermissions`](#разрешения-roompermissions): [`CloseRoom`](#closeroom)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Permissions`

### Свойства

#### `Value`

```ts
readonly Value: RoomPermissions
```

Разрешения режима. Поля — в разделе [`RoomPermissions`](#разрешения-roompermissions).

**С версии:** ≤1.733 · **Где работает:** у всех

- Файл читается один раз, при первом обращении.

### Файл `permissions.json`

Путь в пакете режима: `client/room/permissions.json`.

```json
{
	"CloseRoom": true
}
```

Поля, которых нет в файле, берутся по умолчанию (`false`).

#### `GAME_MODE_ROOM_PERMISSIONS`

```ts
const GAME_MODE_ROOM_PERMISSIONS = "client/room/permissions.json"  // константа C#-интерфейса
```

Путь к файлу разрешений в пакете режима. По нему клиент читает файл для [`Value`](#value).

**С версии:** ≤1.733 · **Где работает:** недоступно из JS

> [!NOTE]
> Это константа C#-интерфейса `IPermissionsService`, а не член объекта `Permissions`: из скрипта `Permissions.GAME_MODE_ROOM_PERMISSIONS` её не даёт. Путь пишите строкой: `client/room/permissions.json`.

## Разрешения `RoomPermissions`

Доступ: `Permissions.Value`.

### Свойства

#### `CloseRoom`

```ts
readonly CloseRoom: boolean
```

`true`, если режиму можно закрывать комнату через `Room.Close()`.

**С версии:** ≤1.733 · **Где работает:** у всех

- По умолчанию `false`.

> [!WARNING]
> По коду клиента это поле из JS может быть не видно: тип `RoomPermissions` не помечен как доступный скриптам (`[ScriptAllowed]`), а движок отдаёт скрипту только члены интерфейсов API и таких типов. Тогда `Permissions.Value.CloseRoom` вернёт `undefined`, и проверка из примера ниже не пропустит `Room.Close()`. Запуском в комнате не проверено. Надёжнее держать флаг в своём коде режима рядом с `permissions.json`.

## Примеры

```js
// закрыть комнату, только если режим это разрешил
import { Permissions, Room } from 'pixel_combats/room';

function tryCloseRoom() {
	if (!Permissions.Value.CloseRoom) return; // режим не разрешил закрытие
	Room.Close();
}
```

## Подводные камни

- Ошибка в JSON не видна. При синтаксической ошибке файл молча не применяется, и все разрешения становятся `false`. Проверяйте файл валидатором JSON перед публикацией.
- Разрешение проверяет каждый игрок у себя. Решение о выходе из комнаты принимает клиент каждого игрока по своему экземпляру пакета режима. У всех он одинаковый, если режим не менялся во время матча.

## См. также

- [Room](room.md) — `Close()`
- [Пакет режима](../mode-package.md) — файлы в папке `client/`
