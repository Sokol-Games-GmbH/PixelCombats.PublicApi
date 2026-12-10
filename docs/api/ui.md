# Ui

Подсказка вверху экрана, главный таймер, счёт команд вверху и всплывающие очки над прицелом.

| | |
|---|---|
| **Импорт** | `import { Ui, ScoreInfo } from 'pixel_combats/room';` и `import { ScoreInformMessage } from 'pixel_combats/basic';` |
| **Что это** | служба `Ui` с контекстами комнаты, команды и игрока; служба `ScoreInfo` |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает; каждая запись — сетевое сообщение всем игрокам |
| **C#-интерфейс** | [`IUiService.cs`](../../Api/RoomServer/Services/Ui/IUiService.cs) (там же `IUIContext`), [`IScoreInformatorService.cs`](../../Api/RoomServer/Services/Ui/IScoreInformatorService.cs), [`ScoreInformMessage.cs`](../../Api/RoomServer/Services/Ui/ScoreInformMessage.cs), [`TeamPropertyBinding.cs`](../../Api/RoomServer/Services/Ui/TeamPropertyBinding.cs) |

## Коротко

- Настройки интерфейса лежат в трёх контекстах: комнаты, команды и игрока. Игрок видит своё значение, если оно задано. Иначе — значение своей команды. Иначе — значение комнаты.
- Записывать значения может только хозяин комнаты. У остальных запись молча ничего не делает.
- `Hint` — самый нужный член. Строка может быть ключом локализации.
- Очки над прицелом: включите `Ui.ScoresTopViewEnable` при запуске скрипта и показывайте их через `ScoreInfo.Show`.

## Содержание

- [Служба `Ui`](#служба-ui): [`ScoresTopViewEnable`](#scorestopviewenable) · [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer)
- [Контекст интерфейса `IUIContext`](#контекст-интерфейса-iuicontext): [`Hint`](#hint) · [`MainTimerId`](#maintimerid) · [`TeamProp1`](#teamprop1) · [`TeamProp2`](#teamprop2) · [`QuadsCount`](#quadscount) · [`Team`](#team) · [`Player`](#player)
- [Свойство-значение](#свойство-значение): [`Value`](#value) · [`IsChanged`](#ischanged) · [`Reset()`](#reset) · [`OnValue`](#onvalue)
- [Служба `ScoreInfo`](#служба-scoreinfo): [`Show(player, message)`](#showplayer-message)
- [Тип `ScoreInformMessage`](#тип-scoreinformmessage): [`Type`](#type) · [`WeaponId`](#weaponid) · [`Scores`](#scores) · [`IsHeadshot`](#isheadshot) · [`ScoreInformType`](#scoreinformtype)
- [Тип `TeamPropertyBinding`](#тип-teampropertybinding): [`Team`](#team-1) · [`Prop`](#prop)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Ui`

### Свойства

#### `ScoresTopViewEnable`

```ts
ScoresTopViewEnable: boolean
```

Показывать над прицелом, сколько очков игрок только что получил. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** у всех

- Задаётся только при запуске скрипта, на верхнем уровне `gamemode.js`.
- Не передаётся по сети: каждый клиент задаёт его сам, когда выполняет скрипт.

> [!CAUTION]
> Запись после запуска скрипта (из обработчика события или таймера) бросает исключение.

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomUIContext
```

Настройки интерфейса для всех.

**Возвращает:** контекст интерфейса комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamUIContext
```

Настройки интерфейса для игроков команды.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** контекст интерфейса команды — тот же объект, что `team.Ui`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerUIContext
```

Настройки интерфейса для одного игрока.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** контекст интерфейса игрока — тот же объект, что `player.Ui`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Контекст интерфейса `IUIContext`

Доступ: `Ui.GetContext()`, `team.Ui`, `player.Ui`. Каждое свойство ниже — [свойство-значение](#свойство-значение): читайте и пишите его через `.Value`.

### Свойства

#### `Hint`

```ts
readonly Hint: IApiProp<string>
```

Подсказка вверху экрана. Обычный текст или ключ локализации.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Длина не ограничена — держите текст коротким.

> [!WARNING]
> Пустая строка — тоже значение. Чтобы снова показать подсказку уровня выше, вызывайте `Hint.Reset()`, а не пишите `''`.

#### `MainTimerId`

```ts
readonly MainTimerId: IApiProp<string>
```

Id таймера, который показывается как главный обратный отсчёт.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Берите таймер из контекста комнаты: `Timers.GetContext().Get(id).Id`.

#### `TeamProp1`

```ts
readonly TeamProp1: IApiProp<TeamPropertyBinding>  // { Team, Prop }
```

Значение свойства команды в левом верхнем углу.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Значение — объект [`TeamPropertyBinding`](#тип-teampropertybinding): id команды и имя её свойства.

#### `TeamProp2`

```ts
readonly TeamProp2: IApiProp<TeamPropertyBinding>  // { Team, Prop }
```

То же, что `TeamProp1`, в правом верхнем углу.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `QuadsCount`

```ts
readonly QuadsCount: IApiProp<boolean>
```

Показывать счётчик квадов. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

> [!NOTE]
> Несмотря на имя, это флаг, а не число. Как выглядит элемент на экране — не проверено.

#### `Team`

```ts
readonly Team: ITeamApi
```

Команда контекста.

**С версии:** ≤1.733 · **Где работает:** у всех

- Есть только у контекста команды.

#### `Player`

```ts
readonly Player: IPlayerApi
```

Игрок контекста.

**С версии:** ≤1.733 · **Где работает:** у всех

- Есть только у контекста игрока.

## Свойство-значение

Так устроены `Hint`, `MainTimerId`, `TeamProp1`, `TeamProp2` и `QuadsCount`. Подробнее о контекстах — в [Свойства и контексты](../concepts/properties-and-contexts.md).

### Свойства

#### `Value`

```ts
Value: T
```

Значение в этом контексте. Если в нём ничего не задано, на экране виден уровень выше.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Читать можно у всех; запись действует только у хозяина и уходит по сети всем игрокам.

#### `IsChanged`

```ts
readonly IsChanged: boolean
```

`true`, если значение задано именно в этом контексте.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `Reset()`

```ts
Reset(): void
```

Убирает значение из этого контекста: снова виден уровень выше (команда или комната). `IsChanged` становится `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

### События

#### `OnValue`

```ts
OnValue: (value: T, context: IUIContext) => void  // событие C#, не ApiEvent
```

Значение изменилось. Аргументы: новое значение и контекст.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> В интерфейсе это событие C#, а не `ApiEvent` с методом `Add`. Подписка из JS не проверена — не рассчитывайте на неё.

## Служба `ScoreInfo`

<a id="scoreinfo-служба"></a>

Уведомления об очках над прицелом. Чтобы их было видно, включите [`Ui.ScoresTopViewEnable`](#scorestopviewenable).

### Методы

#### `Show(player, message)`

```ts
Show(player: IPlayerApi, message: ScoreInformMessage): void
```

Показывает игроку уведомление об очках.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | кому показать; уведомление видит только этот игрок |
| `message` | [`ScoreInformMessage`](#тип-scoreinformmessage) | что показать; можно передать обычный объект с теми же полями |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Уведомления об убийстве (`Type: 2`) уходят по одному на каждое убийство.
- Остальные уведомления за один кадр склеиваются, если совпадают `Type`, `WeaponId` и `IsHeadshot`: очки суммируются.

## Тип `ScoreInformMessage`

Параметры уведомления для [`ScoreInfo.Show`](#showplayer-message). Импорт: `import { ScoreInformMessage } from 'pixel_combats/basic';`. Вместо него можно передать обычный объект с теми же полями.

### Поля

#### `Type`

```ts
Type: number  // 1–5
```

Тип уведомления.

| Значение | Что значит |
|---|---|
| `1` | помощь в убийстве |
| `2` | убийство |
| `3` | постройка |
| `4` | сломан нейтральный блок |
| `5` | сломан блок врага |

**С версии:** ≤1.733 · **Где работает:** у всех

- Названий типов в JS нет — пишите числа и комментарий рядом.

#### `WeaponId`

```ts
WeaponId: number
```

Id оружия для убийства или помощи.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Scores`

```ts
Scores: number
```

Сколько очков показать.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsHeadshot`

```ts
IsHeadshot: boolean
```

Убийство в голову — меняет текст и оформление уведомления.

**С версии:** ≤1.733 · **Где работает:** у всех

### Перечисление

#### `ScoreInformType`

```ts
enum ScoreInformType { Assist = 1, Kill = 2, Build = 3, NeutralBlockDestroy = 4, EnemyBlockDestroy = 5 }
```

Тип уведомления — значения поля [`Type`](#type): помощь в убийстве, убийство, постройка, сломан нейтральный блок, сломан блок врага. В режиме пишите число.

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `TeamPropertyBinding`

Значение для [`TeamProp1`](#teamprop1) и [`TeamProp2`](#teamprop2). В JS — обычный объект `{ Team, Prop }`.

### Поля

#### `Team`

```ts
Team: string
```

Id команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Prop`

```ts
Prop: string
```

Имя свойства команды, которое показывается.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Записывайте значение обычным объектом, как в официальных режимах: `Ui.GetContext().TeamProp1.Value = { Team: 'Blue', Prop: 'Scores' }`. Читать поля обратно не рассчитывайте: тип `TeamPropertyBinding` не помечен как доступный скриптам (`[ScriptAllowed]`), поэтому по коду клиента `TeamProp1.Value.Team` и `.Prop` в JS дадут `undefined`. Запуском не проверено.

## Примеры

```js
// подсказка для всех и отдельная для одной команды
import { Ui, Teams } from 'pixel_combats/room';

Ui.GetContext().Hint.Value = 'Hint/AttackEnemies';
const blue = Teams.Get('Blue');
blue.Ui.Hint.Value = 'Защищайте базу';
// позже: вернуть синим общую подсказку
blue.Ui.Hint.Reset();
```

```js
// главный таймер и счёт команд вверху экрана
import { Ui, Timers, Teams } from 'pixel_combats/room';

const mainTimer = Timers.GetContext().Get('Main');
Ui.GetContext().MainTimerId.Value = mainTimer.Id;

Teams.Get('Blue').Properties.Get('Scores').Value = 0;
Teams.Get('Red').Properties.Get('Scores').Value = 0;
Ui.GetContext().TeamProp1.Value = { Team: 'Blue', Prop: 'Scores' };
Ui.GetContext().TeamProp2.Value = { Team: 'Red', Prop: 'Scores' };
```

```js
// очки над прицелом за убийство
import { Ui, ScoreInfo, Damage } from 'pixel_combats/room';

Ui.ScoresTopViewEnable = true; // только здесь, при запуске скрипта

Damage.OnKill.Add(function (killer, victim) {
	if (!killer || killer === victim) return;
	ScoreInfo.Show(killer, {
		Type: 2, // убийство
		WeaponId: 0,
		Scores: 100,
		IsHeadshot: false
	});
});
```

## Подводные камни

- `Ui.ScoresTopViewEnable` нельзя поменять во время матча. Присваивание после запуска скрипта бросает исключение.
- Запись подсказки у не-хозяина не даёт ошибки и ничего не меняет. Если подсказка «не появляется», проверьте, что код работает у хозяина.
- Подсказка игрока перекрывает подсказку команды и комнаты, пока вы не вызовете `player.Ui.Hint.Reset()`. Забытая подсказка игрока остаётся до конца матча.
- Пустая строка — тоже значение. Чтобы вернуть уровень выше, используйте `Reset()`, а не `''`.
- `ScoreInfo.Show` не вызывайте в цикле без нужды: уведомления об убийствах не склеиваются.
- Каждая запись `Value` уходит по сети. Не обновляйте подсказку каждую секунду, если текст не изменился.
- Имена членов пишите точно как в заголовках, с большой буквы.

## См. также

- [Свойства и контексты](../concepts/properties-and-contexts.md)
- [Timers](timers.md) — таймер для `MainTimerId`
- [LeaderBoard](leaderboard.md)
- [Localization](localization.md) — ключи вместо готового текста
- [Базовые типы](basic-types.md)
- [Как выполняется режим](../concepts/execution-model.md)
