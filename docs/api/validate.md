# Validate

Сообщение о том, что режим не может работать в этой комнате (например, на карте нет нужных зон).

| | |
|---|---|
| **Импорт** | `import { Validate } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IValidateService.cs`](../../Api/RoomServer/Services/ValidateService/IValidateService.cs) |

## Коротко

- Задумка: режим один раз сообщает «всё в порядке» (`ReportValid`) или «режим сломан» (`ReportInvalid`). После «сломан» игрокам показывается сообщение, и комната закрывается.
- **Сейчас это работает только частично.** Игроки, которые уже в комнате, ничего не увидят. Сообщение и закрытие сработают только у тех, кто войдёт позже или после перезапуска игры.
- Событие `Validate.OnValid` **не работает**: оно не вызывается никогда.
- Для сообщения об ошибке лучше подходят подсказка в интерфейсе и `Room.Close()` (см. [обход](#примеры)).

## Содержание

- [Служба `Validate`](#служба-validate): [`IsValid`](#isvalid) · [`Message`](#message) · [`ReportInvalid(message)`](#reportinvalidmessage) · [`ReportValid()`](#reportvalid) · [`OnValid`](#onvalid--не-работает)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Validate`

### Свойства

#### `IsValid`

```ts
readonly IsValid: boolean | null
```

`true` — режим сообщил «в порядке», `false` — «сломан», `null` — ещё ничего не сообщал.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Message`

```ts
readonly Message: string
```

Текст из `ReportInvalid`.

**С версии:** ≤1.733 · **Где работает:** у всех

### Методы

#### `ReportInvalid(message)`

```ts
ReportInvalid(message: string): void
```

Сообщает, что режим сломан.

| Параметр | Тип | Что это |
|---|---|---|
| `message` | `string` | сообщение игроку; может быть ключом локализации |

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Работает частично (см. [Коротко](#коротко)).

> [!WARNING]
> Срабатывает один раз за всё время жизни комнаты: результат не сбрасывается и в следующей игре.

#### `ReportValid()`

```ts
ReportValid(): void
```

Сообщает, что режим в порядке. После этого `ReportInvalid` игнорируется.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Срабатывает один раз за всё время жизни комнаты.

### События

#### `OnValid` — не работает

```ts
OnValid.Add((validate: Validate) => void)
```

Должно было срабатывать после отчёта.

**С версии:** ≤1.733 · **Где работает:** нигде (никогда не срабатывает)

> [!CAUTION]
> **Не работает**: не вызывается никогда. Читайте `IsValid` напрямую.

## Примеры

Обход: показать ошибку всем и закрыть комнату средствами, которые работают.

```js
// обход Validate: подсказка всем игрокам и закрытие комнаты через 10 секунд
import { Ui, Room, Permissions, Timers, AreaService } from 'pixel_combats/room';

const closeTimer = Timers.GetContext().Get('InvalidClose');

function reportBrokenMode(hintKey) {
	Ui.GetContext().Hint.Value = hintKey; // подсказка у всех игроков
	closeTimer.Restart(10);
}

closeTimer.OnTimer.Add(function () {
	if (Permissions.Value.CloseRoom) Room.Close(); // нужен "CloseRoom": true в permissions.json
});

// пример проверки: на карте нет зон с тегом "capture"
if (AreaService.GetByTag('capture').length === 0) {
	reportBrokenMode('Hint/NoCaptureAreas');
}
```

## Подводные камни

- **Текущие игроки ничего не видят.** После `ReportInvalid` комната не закрывается для тех, кто в ней уже есть. Не полагайтесь на эту службу как на единственный способ сообщить об ошибке.
- **Только один отчёт.** Первый вызов `ReportValid` или `ReportInvalid` фиксирует результат, пока комната существует, в том числе в следующих играх. Следующие вызовы игнорируются.
- **`OnValid` молчит.** Подписка на него ничего не даст.

## См. также

- [Room](room.md)
- [Permissions](permissions.md)
- [Ui](ui.md) — подсказки
- [Localization](localization.md)
