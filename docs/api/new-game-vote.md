# NewGameVote

Голосование игроков за следующую карту в конце матча.

| | |
|---|---|
| **Импорт** | `import { NewGameVote } from 'pixel_combats/room';` и `import * as vote_types from 'pixel_combats/types/new_game_vote';` |
| **Что это** | служба комнаты; `NewGameVoteStartParameters` и запросы вариантов — типы |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`INewGameVoteService.cs`](../../Api/RoomServer/Services/NewGameVote/INewGameVoteService.cs) (там же все типы этой страницы), [`NewGameData.cs`](../../Api/RoomServer/Services/NewGame/NewGameData.cs) |

## Коротко

- Хозяин комнаты запускает голосование с вариантами следующей игры и временем. Игроки голосуют в интерфейсе игры; из скрипта голосовать нельзя.
- Когда время выходит, хозяин записывает итог, и у всех срабатывает `OnResult`. Обычно в нём вызывают `NewGame.RestartGame(vote.Result)`.
- Удобнее всего задавать варианты запросами из `pixel_combats/types/new_game_vote`: игра сама подберёт карты.
- `Votes` бросает исключение, если в матче не было голосования. Сначала проверяйте `Data !== null` или `IsActive`.

## Содержание

- [Служба `NewGameVote`](#служба-newgamevote): [`IsActive`](#isactive) · [`Data`](#data) · [`Votes`](#votes) · [`Result`](#result) · [`LapsedTime`](#lapsedtime) · [`Start(variants, timer)`](#startvariants-timer) · [`Start(arg)`](#startarg) · [`Start(arg, extraVariantsCount)`](#startarg-extravariantscount) · [`OnData`](#ondata) · [`OnVote`](#onvote) · [`OnResult`](#onresult)
- [Параметры запуска `NewGameVoteStartParameters`](#параметры-запуска-newgamevotestartparameters): [`Variants`](#variants) · [`Timer`](#timer)
- [Данные голосования `NewGameVoteDTO`](#данные-голосования-newgamevotedto): [`Variants`](#variants-1) · [`EndTime`](#endtime)
- [Запросы вариантов `pixel_combats/types/new_game_vote`](#запросы-вариантов-pixel_combatstypesnew_game_vote): [`SameVariant`](#new-samevariant) · [`Variant`](#new-variantmapid-maplistid) · [`FromSameMapList`](#new-fromsamemaplistcount) · [`FromOfficialMapLists`](#new-fromofficialmaplistscount-excludesamemaplist) · [`OnlyUniqueVariants`](#new-onlyuniquevariantsmapunique-maplistunique)
- Поля объектов-запросов: [Тип `Variant`](#тип-variant): [`MapId`](#mapid) · [`MapListId`](#maplistid) · [Тип `OnlyUniqueVariants`](#тип-onlyuniquevariants): [`MapUnique`](#mapunique) · [`MapListUnique`](#maplistunique) · [Тип `FromSameMapList`](#тип-fromsamemaplist): [`Count`](#count) · [Тип `FromOfficialMapLists`](#тип-fromofficialmaplists): [`Count`](#count-1) · [`ExcludeSameMapList`](#excludesamemaplist)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `NewGameVote`

### Свойства

#### `IsActive`

```ts
readonly IsActive: boolean
```

`true`, пока идёт голосование.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Data`

```ts
readonly Data: NewGameVoteDTO | null
```

Текущее или последнее голосование: варианты и время конца. Поля — в разделе [`NewGameVoteDTO`](#данные-голосования-newgamevotedto).

**Возвращает:** данные или `null`, если в этом матче голосования не было.

**С версии:** ≤1.733 · **Где работает:** у всех

- Только для чтения: изменения объекта никуда не уходят.

#### `Votes`

```ts
readonly Votes: number[]
```

Число голосов за каждый вариант. `Votes[i]` — голоса за `Data.Variants[i]`, последний элемент — голоса за «пропустить».

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Если в матче не было голосования (`Data === null`), чтение бросает исключение. Перед чтением проверяйте `Data !== null`.

#### `Result`

```ts
readonly Result: NewGameData | null
```

Итог голосования: выбранный вариант ([`NewGameData`](new-game.md#данные-новой-игры-newgamedata)).

**Возвращает:** вариант или `null`, если победил «пропустить» или итога ещё нет.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `LapsedTime`

```ts
readonly LapsedTime: number
```

Сколько секунд **осталось** до конца голосования, несмотря на имя.

**Возвращает:** секунды или `0`, если голосование не идёт.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `Start(variants, timer)`

```ts
Start(variants: INewGameVariantsRequest[], timer: number): void
```

Запускает голосование. Варианты подбираются по [запросам](#запросы-вариантов-pixel_combatstypesnew_game_vote). Рекомендуемый способ.

| Параметр | Тип | Что это |
|---|---|---|
| `variants` | `INewGameVariantsRequest[]` | запросы вариантов по порядку |
| `timer` | `number` | длительность в секундах |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Подобранных карт (`FromSameMapList`, `FromOfficialMapLists`) всего не больше 10. Варианты `SameVariant` и `Variant` добавляются как есть.
- Если `variants` равен `null` или ничего не подобралось, будет один вариант — «то же самое».
- Если голосование уже идёт, ничего не происходит.

#### `Start(arg)`

```ts
Start(arg: NewGameVoteStartParameters): void
```

Запускает голосование с готовым списком вариантов.

| Параметр | Тип | Что это |
|---|---|---|
| `arg` | `NewGameVoteStartParameters` | варианты и длительность, см. [раздел](#параметры-запуска-newgamevotestartparameters) |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Если голосование уже идёт, ничего не происходит.

> [!WARNING]
> Варианты и длительность не проверяются. Пустой список или `null` в `Variants` ломает голосование.

#### `Start(arg, extraVariantsCount)`

```ts
Start(arg: NewGameVoteStartParameters, extraVariantsCount: number): void
```

То же, что `Start(arg)`, плюс до 10 случайных карт: сначала из текущего списка карт, если не хватило — из списков карт режима (`MapLists` в `gamemode.json`).

| Параметр | Тип | Что это |
|---|---|---|
| `arg` | `NewGameVoteStartParameters` | начальные варианты и длительность |
| `extraVariantsCount` | `number` | сколько карт добавить, не больше 10 |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!WARNING]
> Добавленные карты приходят без `MapListId`: при победе такого варианта сменится карта, но ротация и параметры останутся от старого списка. Используйте `Start(variants, timer)` с `FromOfficialMapLists`.

### События

#### `OnData`

```ts
OnData.Add((vote: NewGameVote) => void)
```

Голосование началось (изменился `Data`).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnVote`

```ts
OnVote.Add((vote: NewGameVote) => void)
```

Кто-то проголосовал (изменился `Votes`).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnResult`

```ts
OnResult.Add((vote: NewGameVote) => void)
```

Появился итог (`Result`).

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Итог может не прийти или прийти дважды. Как с этим жить — в [подводных камнях](#подводные-камни).

## Параметры запуска `NewGameVoteStartParameters`

Создаётся через `new NewGameVoteStartParameters()` (импорт из `pixel_combats/room`) или обычным объектом `{ Variants, Timer }`.

### Свойства

#### `Variants`

```ts
Variants: NewGameData[]
```

Варианты голосования по порядку.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Timer`

```ts
Timer: number
```

Длительность голосования в секундах.

**С версии:** ≤1.733 · **Где работает:** у всех

## Данные голосования `NewGameVoteDTO`

Доступ: `NewGameVote.Data`.

### Свойства

#### `Variants`

```ts
readonly Variants: NewGameData[]
```

Варианты голосования по порядку.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `EndTime`

```ts
readonly EndTime: number
```

Сетевое время конца голосования. Сколько осталось — удобнее читать из `LapsedTime`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Запросы вариантов `pixel_combats/types/new_game_vote`

Передаются массивом в [`Start(variants, timer)`](#startvariants-timer) и обрабатываются по порядку.

### Методы

#### `new SameVariant()`

```ts
new SameVariant()
```

Вариант «играть то же самое»: та же карта и список карт.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `new Variant(mapId, mapListId)`

```ts
new Variant(mapId: number, mapListId: number)
```

Конкретная карта и список карт.

| Параметр | Тип | Что это |
|---|---|---|
| `mapId` | `number` | id карты, `0` — текущая |
| `mapListId` | `number` | id списка карт, `0` — текущий |

**С версии:** ≤1.733 · **Где работает:** у всех

#### `new FromSameMapList(count)`

```ts
new FromSameMapList(count: number)
```

До `count` случайных карт из текущего списка карт, без повторов.

| Параметр | Тип | Что это |
|---|---|---|
| `count` | `number` | сколько карт запросить |

**С версии:** ≤1.733 · **Где работает:** у всех

- Если у комнаты нет списка карт, ничего не добавит.
- Ждёт ответа сервера, не отпуская кадр: у хозяина возможна заметная пауза (оценка по коду, не проверено).

#### `new FromOfficialMapLists(count, excludeSameMapList)`

```ts
new FromOfficialMapLists(count: number, excludeSameMapList?: boolean)
```

До `count` случайных карт из списков карт этого режима (`MapLists` в `gamemode.json`).

| Параметр | Тип | Что это |
|---|---|---|
| `count` | `number` | сколько карт запросить |
| `excludeSameMapList` | `boolean` | `true` — не брать текущий список; по умолчанию `false` |

**С версии:** ≤1.733 · **Где работает:** у всех

- Если у режима нет `MapLists`, ничего не добавит.

#### `new OnlyUniqueVariants(mapUnique, mapListUnique)`

```ts
new OnlyUniqueVariants(mapUnique?: boolean, mapListUnique?: boolean)
```

Убирает из итогового набора повторы по карте и (или) по списку карт.

| Параметр | Тип | Что это |
|---|---|---|
| `mapUnique` | `boolean` | убрать повторы карт; по умолчанию `true` |
| `mapListUnique` | `boolean` | убрать повторы списков карт; по умолчанию `true` |

**С версии:** ≤1.733 · **Где работает:** у всех

- В наборе действует только первый такой запрос, остальные пропускаются.

## Тип `Variant`

Объект, который создаёт [`new Variant(mapId, mapListId)`](#new-variantmapid-maplistid). У [`new SameVariant()`](#new-samevariant) те же поля, оба равны `0`.

### Свойства

#### `MapId`

```ts
MapId: number
```

Id карты; `0` — та же карта, что сейчас.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `MapListId`

```ts
MapListId: number
```

Id списка карт; `0` — тот же список карт, что сейчас.

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `OnlyUniqueVariants`

Объект, который создаёт [`new OnlyUniqueVariants(mapUnique, mapListUnique)`](#new-onlyuniquevariantsmapunique-maplistunique).

### Свойства

#### `MapUnique`

```ts
MapUnique: boolean
```

`true` — в итоговом наборе карты не повторяются.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `MapListUnique`

```ts
MapListUnique: boolean
```

`true` — в итоговом наборе списки карт не повторяются.

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `FromSameMapList`

Объект, который создаёт [`new FromSameMapList(count)`](#new-fromsamemaplistcount).

### Свойства

#### `Count`

```ts
Count: number
```

Сколько вариантов запросить из текущего списка карт.

**С версии:** ≤1.733 · **Где работает:** у всех

- Повторы исключаются: если `Count` не меньше числа карт в списке, вернутся все карты списка.

## Тип `FromOfficialMapLists`

Объект, который создаёт [`new FromOfficialMapLists(count, excludeSameMapList)`](#new-fromofficialmaplistscount-excludesamemaplist).

### Свойства

#### `Count`

```ts
Count: number
```

Сколько вариантов запросить из всех официальных списков карт режима.

**С версии:** ≤1.733 · **Где работает:** у всех

- Повторы исключаются: если `Count` не меньше числа карт во всех списках, вернутся все карты.

#### `ExcludeSameMapList`

```ts
ExcludeSameMapList: boolean
```

`true` — текущий список карт не учитывается.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// голосование в конце матча, как в официальном командном режиме
import { NewGame, NewGameVote, GameMode } from 'pixel_combats/room';
import * as vote_types from 'pixel_combats/types/new_game_vote';

const VoteTime = 15;
const MapRotation = GameMode.Parameters.GetBool('MapRotation');

function startVote() {
	const variants = [
		new vote_types.SameVariant(),                 // то же, что сейчас
		new vote_types.OnlyUniqueVariants(true, false) // без повторов карт
	];
	if (MapRotation) variants.push(new vote_types.FromOfficialMapLists(3));
	NewGameVote.Start(variants, VoteTime);
}

NewGameVote.OnResult.Add(function (vote) {
	if (vote.Result === null) return; // победил «пропустить»
	NewGame.RestartGame(vote.Result);
});
```

```js
// показать текущий счёт голосов
import { NewGameVote } from 'pixel_combats/room';

NewGameVote.OnVote.Add(function (vote) {
	if (!vote.IsActive) return;
	const votes = vote.Votes;
	// votes[i] — голоса за vote.Data.Variants[i], последний элемент — «пропустить»
});
```

## Подводные камни

- Правила итога: при равенстве голосов побеждает вариант с меньшим номером; если никто не проголосовал, побеждает первый вариант. Если больше всего голосов за «пропустить», `Result` равен `null` — решите сами, что делать (например, `NewGame.RestartGame()`).
- Итог может не прийти: если у хозяина что-то пошло не так в момент подсчёта, `OnResult` не сработает, и матч застрянет на экране конца. Обход: вместе с голосованием запустите страховочный таймер на `VoteTime + 5` секунд и в нём вызовите `NewGame.RestartGame()`.
- Итог может прийти дважды: если хозяин сменился в конце голосования, новый хозяин может записать итог ещё раз (поведение не проверено). Перед перезапуском ставьте свой флаг в свойстве комнаты и не перезапускайте повторно.
- Задавайте хотя бы один вариант и время не меньше нескольких секунд: `Start(arg)` их не проверяет.
- Повторный запуск во время идущего голосования ничего не делает.

## См. также

- [NewGame](new-game.md) — перезапуск по итогу голосования
- [Game](game.md) — конец матча
- [GameMode](game-mode.md) — параметр ротации карт
