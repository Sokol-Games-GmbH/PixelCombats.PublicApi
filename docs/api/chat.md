# Chat

Чтение чата комнаты: например, для текстовых команд режима.

| | |
|---|---|
| **Импорт** | `import { Chat } from 'pixel_combats/room';` |
| **Что это** | служба комнаты |
| **Запись** | служба только читает чат; отправить сообщение из скрипта нельзя |
| **C#-интерфейс** | [`IRoomChatService.cs`](../../Api/RoomServer/Services/RoomChat/IRoomChatService.cs), [`RoomMessageData.cs`](../../Api/RoomServer/Services/RoomChat/RoomMessageData.cs) |

## Коротко

- `Chat.OnMessage` срабатывает на каждое новое сообщение в чате комнаты.
- `Chat.GetAllMessages()` возвращает сообщения, которые этот клиент получил с момента входа в комнату.
- Отправлять сообщения в чат из скрипта нельзя.
- Сообщение приходит каждому игроку, и обработчик выполняется у всех. Изменения состояния (свойства, таймеры) применит только хозяин комнаты.

## Содержание

- [Служба `Chat`](#служба-chat): [`GetAllMessages()`](#getallmessages) · [`OnMessage`](#onmessage)
- [Сообщение `RoomMessageData`](#сообщение-roommessagedata): [`NickName`](#nickname) · [`Text`](#text) · [`Sender`](#sender) · [`TeamId`](#teamid)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Chat`

### Методы

#### `GetAllMessages()`

```ts
GetAllMessages(): RoomMessageData[]
```

Сообщения, которые этот клиент получил с момента входа в комнату.

**Возвращает:** `RoomMessageData[]` — массив сообщений.

**С версии:** ≤1.733 · **Где работает:** у всех

- Хранятся последние 300 сообщений.
- У каждого игрока своя история: в ней нет сообщений до его входа и сообщений игроков, которых он заблокировал.

### События

#### `OnMessage`

```ts
OnMessage.Add((message: RoomMessageData, chat: Chat) => void)
```

Пришло новое сообщение в чат комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Обработчик выполняется у каждого игрока. Записи в свойства, таймеры и другие службы подействуют только у хозяина комнаты.

## Сообщение `RoomMessageData`

Приходит в `OnMessage` и в массиве `GetAllMessages()`.

### Свойства

#### `NickName`

```ts
readonly NickName: string | null
```

Ник отправителя. `null`, если отправитель — сервер.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!WARNING]
> Ник не уникален. Не проверяйте права по `NickName` — используйте `Sender` ([подводные камни](#подводные-камни)).

#### `Text`

```ts
readonly Text: string | null
```

Текст сообщения. Может быть `null`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Sender`

```ts
readonly Sender: number
```

Номер отправителя в комнате — то же, что `player.IdInRoom`. `0` — сообщение от сервера.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `TeamId`

```ts
readonly TeamId: string | null
```

Id команды отправителя в момент отправки или `null`.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// команда /restart только для владельца режима
import { Chat, Players, Game } from 'pixel_combats/room';

const ADMIN_IDS = ['ID_ВАШЕГО_АККАУНТА']; // player.Id, а не ник

Chat.OnMessage.Add(function (message) {
	if (!message.Text || message.Sender === 0) return;
	const player = Players.GetByRoomId(message.Sender);
	if (!player) return;
	if (ADMIN_IDS.indexOf(player.Id) < 0) return;

	if (message.Text.trim() === '/restart') {
		Game.RestartGame(); // подействует только у хозяина комнаты
	}
});
```

## Подводные камни

- Ник не уникален. Такой же ник может взять любой игрок. Находите игрока по `Sender` через `Players.GetByRoomId` и сверяйте `player.Id`.
- Проверяйте `Text` на `null` и обрезайте пробелы перед сравнением.
- Если хозяин комнаты лично заблокировал игрока, сообщения этого игрока до скрипта хозяина не дойдут, и его команды выполнены не будут.
- `GetAllMessages()` не содержит сообщений, отправленных до входа этого клиента, и сообщений игроков, которых этот клиент заблокировал.

## См. также

- [Players](players.md) — `GetByRoomId`, `player.Id`
- [Game](game.md) — `RestartGame()`
- [Как выполняется скрипт режима](../concepts/execution-model.md)
