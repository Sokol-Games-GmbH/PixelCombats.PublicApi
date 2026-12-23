# Первый режим за 10 минут

Сделаем простой бой двух команд: создадим репозиторий, напишем два файла, загрузим режим в игру и проверим его.

## Коротко

- Режим — это репозиторий GitHub с файлом `gamemode.json` и скриптом `client/room/gamemode.js`.
- Загружается в игру кнопками «СОЗДАТЬ» → «GITHUB» → «ИЗ GITHUB».
- Скрипт выполняется у каждого игрока, а изменения в игре применяет только хозяин комнаты.
- Новая версия после «ИЗ GITHUB» сразу заменяет старую у всех игроков.

## Содержание

- [Что понадобится](#что-понадобится)
- [1. Создайте репозиторий](#1-создайте-репозиторий)
- [2. Добавьте gamemode.json](#2-добавьте-gamemodejson)
- [3. Добавьте client/room/gamemode.js](#3-добавьте-clientroomgamemodejs)
- [4. Загрузите режим в игру](#4-загрузите-режим-в-игру)
- [5. Проверьте](#5-проверьте)
- [6. Обновите](#6-обновите)
- [См. также](#см-также)

## Что понадобится

- Аккаунт в Pixel Combats, с которым вы входите в игру.
- Аккаунт GitHub.
- Любой текстовый редактор.

## 1. Создайте репозиторий

Создайте на GitHub новый репозиторий, например `my-first-mode`. Он может быть публичным или закрытым.

> [!NOTE]
> Код режима всё равно скачивается на устройство каждого игрока.

## 2. Добавьте gamemode.json

В корень репозитория положите `gamemode.json`:

```json
{
  "ApiVersion": 2,
  "Name": "Моя первая арена",
  "Description": "Синие против красных",
  "StartClientVersion": 733,
  "MapLists": [
    { "MapListId": 324, "Name": "Официальные карты" }
  ],
  "Parameters": {
    "Bool": [
      { "Name": "FriendlyFire", "DisplayName": "Огонь по своим", "Default": false, "Order": 1 }
    ]
  }
}
```

`MapListId: 324` — список официальных карт, его используют официальные режимы.

## 3. Добавьте client/room/gamemode.js

Создайте файл `client/room/gamemode.js`:

```js
import { DisplayValueHeader, Color } from 'pixel_combats/basic';
import { Teams, Spawns, Damage, Ui, LeaderBoard, GameMode } from 'pixel_combats/room';

// команды и точки появления
Teams.Add('Blue', 'Teams/Blue', new Color(0, 0, 1, 0));
Teams.Add('Red', 'Teams/Red', new Color(1, 0, 0, 0));
Teams.Get('Blue').Spawns.SpawnPointsGroups.Add(1);
Teams.Get('Red').Spawns.SpawnPointsGroups.Add(2);

// параметр из окна создания комнаты
Damage.GetContext().FriendlyFire.Value = GameMode.Parameters.GetBool('FriendlyFire');

// игрок выбрал команду — добавляем и сразу выпускаем на карту
Teams.OnRequestJoinTeam.Add(function (player, team) {
	team.Add(player);
});
Teams.OnPlayerChangeTeam.Add(function (player) {
	player.Spawns.Spawn();
});

// быстрое возрождение
Spawns.GetContext().RespawnTime.Value = 3;

// счёт: убийства и смерти
Damage.OnKill.Add(function (killer, victim) {
	if (!killer || !victim || killer === victim) return;
	killer.Properties.Kills.Value += 1;
});
Damage.OnDeath.Add(function (player) {
	player.Properties.Deaths.Value += 1;
});

// таблица лидеров
LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort')
];
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Kills.Value;
});

// подсказка вверху экрана
Ui.GetContext().Hint.Value = 'Атакуйте врагов';
```

Отправьте оба файла в ветку по умолчанию.

> [!NOTE]
> Этот код выполняется у каждого игрока в комнате, но изменения в игре применяет только хозяин комнаты. Для простого режима это не мешает. Почему так и что из этого следует — в [Как выполняется режим](concepts/execution-model.md).

## 4. Загрузите режим в игру

1. Откройте в игре каталог режимов и нажмите «СОЗДАТЬ».
2. Нажмите «GITHUB»: сначала привяжите аккаунт GitHub, затем выберите репозиторий `my-first-mode`.
3. Нажмите «ИЗ GITHUB». Сервер прочитает `gamemode.json` и скачает папку `client/`.

Если появилась ошибка, проверьте JSON на опечатки и что файл входа лежит ровно по пути `client/room/gamemode.js`.

Подписи кнопок взяты из текущего интерфейса и могут меняться.

## 5. Проверьте

1. Создайте комнату со своим режимом. В окне создания должна быть галочка «Огонь по своим».
2. Выберите команду. Вы должны появиться на карте, а вверху — подсказка «Атакуйте врагов».
3. Позовите друга или зайдите со второго устройства и проверьте счёт в таблице.

Свой ещё не публичный режим ищите в каталоге среди своих режимов: в общем списке при создании комнаты его может не быть.

> [!TIP]
> Если ничего не происходит, скорее всего, в скрипте ошибка. Ошибки видны только в журнале устройства. Советы — в [Как выполняется режим](concepts/execution-model.md#ошибки).

## 6. Обновите

1. Поменяйте код, например текст подсказки.
2. Отправьте изменения на GitHub.
3. Снова нажмите «ИЗ GITHUB».

Новая версия сразу заменяет старую у всех игроков. Когда режим готов, включите переключатель «Публичный» — режим увидят все.

## См. также

- [Пакет режима](mode-package.md) — все поля `gamemode.json`, локализация, ограничения.
- [Как выполняется режим](concepts/execution-model.md) — хозяин комнаты, ошибки, смена хозяина.
- [Свойства и контексты](concepts/properties-and-contexts.md) — как хранить счёт и состояние.
- [События](concepts/events.md) — подписка и порядок аргументов.
- [Ограничения и безопасность](concepts/limits-and-safety.md) — чего избегать.
- [Примеры режимов](../Examples/README.md) — готовые пакеты: две команды с фазами, захват точки, зомби, голосование за карту.
