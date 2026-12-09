# Build и BuildBlocksSet

`Build` — что игрокам разрешено строить и какими инструментами: набор блоков, полёт, режим строительства, заливка и т. п. `BuildBlocksSet` — готовые наборы блоков. Импорт: `import { Build, BuildBlocksSet } from 'pixel_combats/room';`

## Коротко
- Настройки задаются в контексте: `Build.GetContext()` — для всех, `team.Build` или `Build.GetContext(team)` — для команды, `player.Build` или `Build.GetContext(player)` — для игрока.
- Игрок берёт значение из своего контекста, если его нет — из команды, затем из комнаты.
- Каждая настройка — свойство с `.Value` (чтение и запись) и `.Reset()` (сбросить к значению уровня выше). Записывать может только хозяин комнаты.
- По умолчанию всё запрещено, а набор блоков пустой (`BuildBlocksSet.NullSet`).
- Ставить блоки из скрипта — через [MapEditor](map-editor.md), ломкость блоков — через [BreackGraph](breack-graph.md).

## Члены

### Build
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `GetContext()` | метод → контекст комнаты | настройки для всех | ≤1.733 | |
| `GetContext(team)` | метод → контекст команды | настройки для команды | ≤1.733 | то же, что `team.Build` |
| `GetContext(player)` | метод → контекст игрока | настройки для игрока | ≤1.733 | то же, что `player.Build` |

### Контекст строительства
Все свойства ниже — `IApiProp`: читайте и пишите `.Value`, запись только у хозяина.

| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `BlocksSet` | `IApiProp<IBlocksSet>` | Какими блоками можно строить. | ≤1.733 | По умолчанию `NullSet` (ничем). Блок не из набора игрок поставить не сможет. |
| `BuildModeEnable` | `IApiProp<bool>` | Режим строительства. | ≤1.733 | По умолчанию `false`. |
| `FlyEnable` | `IApiProp<bool>` | Полёт. | ≤1.733 | По умолчанию `false`. |
| `Pipette` | `IApiProp<bool>` | Пипетка (взять блок с карты). | ≤1.733 | По умолчанию `false`. |
| `FloodFill` | `IApiProp<bool>` | Инструмент заливки. | ≤1.733 | По умолчанию `false`. Комментарии в интерфейсе у `FloodFill` и `FillQuad` перепутаны; точное поведение инструментов не проверено. |
| `FillQuad` | `IApiProp<bool>` | Инструмент заливки квада. | ≤1.733 | По умолчанию `false`. См. `FloodFill`. |
| `RemoveQuad` | `IApiProp<bool>` | Удаление квадов. | ≤1.733 | По умолчанию `false`. |
| `QuadChangeEnable` | `IApiProp<bool>` | Рисование квадами. | ≤1.733 | По умолчанию `false`. |
| `BuildRangeEnable` | `IApiProp<bool>` | Строительство областями и правка зон на карте. | ≤1.733 | По умолчанию `false`. Также открывает редактор зон в игре. |
| `BalkLenChange` | `IApiProp<bool>` | Менять длину балки. | ≤1.733 | По умолчанию `false`. |
| `BalkLen` | `IApiProp<int>` | Длина балки. | ≤1.733 | По умолчанию `10`. **Не работает**: значение нигде не используется. |
| `CollapseChangeEnable` | `IApiProp<bool>` | Менять, сколько блоков может обрушиться. | ≤1.733 | По умолчанию `false`. |
| `SetSkyEnable` | `IApiProp<bool>` | Менять небо. | ≤1.733 | По умолчанию `false`. |
| `GenMapEnable` | `IApiProp<bool>` | Генерировать карту. | ≤1.733 | По умолчанию `false`. |
| `ChangeCameraPointsEnable` | `IApiProp<bool>` | Менять точки обзора камеры. | ≤1.733 | По умолчанию `false`. |
| `RenameMapEnable` | `IApiProp<bool>` | Переименовывать карту. | ≤1.733 | По умолчанию `false`. |
| `ChangeMapAuthorsEnable` | `IApiProp<bool>` | Менять список авторов карты. | ≤1.733 | По умолчанию `false`. |
| `LoadMapEnable` | `IApiProp<bool>` | Загружать карту. | ≤1.733 | По умолчанию `false`. |
| `ChangeSpawnsEnable` | `IApiProp<bool>` | Менять точки возрождения. | ≤1.733 | По умолчанию `false`. |
| `BuildBlockId` | `IApiProp<ushort>` | Блок в руках игрока. | ≤1.733 | Только в контексте игрока. |

### BuildBlocksSet
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `NullSet` | свойство (чтение) → `IBlocksSet` | пустой набор: строить нельзя | ≤1.733 | |
| `All` | свойство (чтение) → `IBlocksSet` | все блоки | ≤1.733 | |
| `AllClear` | свойство (чтение) → `IBlocksSet` | все целые (не сломанные) блоки | ≤1.733 | так делают редакторские режимы |
| `Blue` | свойство (чтение) → `IBlocksSet` | набор синей команды | ≤1.733 | в комментарии интерфейса цвета `Blue`/`Red` перепутаны; официальные режимы дают `Blue` синей команде |
| `Red` | свойство (чтение) → `IBlocksSet` | набор красной команды | ≤1.733 | см. `Blue` |
| `Get(id)` | метод → `IBlocksSet` | набор по номеру | ≤1.733 | неизвестный номер даёт пустой набор без ошибки |

### IBlocksSet (набор блоков)
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `Id` | свойство (чтение) → число | номер набора | ≤1.733 | |
| `Count` | свойство (чтение) → число | сколько блоков в наборе | ≤1.733 | |
| `Contains(blockId)` | метод → bool | есть ли блок в наборе | ≤1.733 | |
| `GetByIndex(index)` | метод → число | номер блока по порядку в наборе | ≤1.733 | за пределами набора даёт 0 |

## Примеры
```js
import { Build, BuildBlocksSet, Teams } from 'pixel_combats/room';

// командный бой со стройкой: каждой команде свои блоки
const blue = Teams.Get('Blue');
const red = Teams.Get('Red');
blue.Build.BlocksSet.Value = BuildBlocksSet.Blue;
red.Build.BlocksSet.Value = BuildBlocksSet.Red;
```

```js
import { Build, BuildBlocksSet } from 'pixel_combats/room';

// режим-редактор: всё разрешено всем
const b = Build.GetContext();
b.BlocksSet.Value = BuildBlocksSet.AllClear;
b.BuildModeEnable.Value = true;
b.FlyEnable.Value = true;
b.Pipette.Value = true;
b.FloodFill.Value = true;
b.FillQuad.Value = true;
b.RemoveQuad.Value = true;
b.BuildRangeEnable.Value = true;
```

```js
// одному игроку запретить полёт, остальным оставить
player.Build.FlyEnable.Value = false;
// вернуть как у команды/комнаты
player.Build.FlyEnable.Reset();
```

## Подводные камни
- Пока `BlocksSet` равен `NullSet`, строить нечем, даже если `BuildModeEnable = true`.
- Значение в контексте игрока перекрывает команду и комнату. Если правка в комнате «не действует» на игрока, проверьте, не записано ли что-то в его контексте, и вызовите `Reset()`.
- `BalkLen` ничего не меняет.
- Подписка на изменение свойства (`OnValue`) из скрипта не проверена — читайте `.Value`, когда нужно.

## Связанные страницы
- [MapEditor](map-editor.md) — ставить и читать блоки
- [BreackGraph](breack-graph.md) — ломкость блоков
- [Команды](teams.md)
- [Игроки](players.md)
