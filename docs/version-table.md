# Таблица версий: член API → версия клиента

<!-- Файл создан скриптом tools/gen_version_table.py из tools/api-members.json. Не правьте руками: правьте данные и запустите скрипт заново. -->

Здесь видно, с какой версии клиента Pixel Combats работает каждый член API режимов
и есть ли он у игроков на старых версиях 1.740/1.741.

Всего строк: 550. Новых (нет в 1.740/1.741): 6.

## Как читать

- Сначала идут новые члены — их нет у игроков на 1.740/1.741. Дальше — раздел на каждую службу или тип, по алфавиту.
- В разделе службы — ссылка на её страницу в справочнике и короткая таблица членов.
- `≤1.733` — член был в клиенте до выпуска 1.733. Его можно использовать без проверок.
- Версия выше 1.741 — член новый. Проверяйте его наличие в коде режима и поднимайте
  `StartClientVersion`. Как это делать, смотрите в [совместимости](concepts/compatibility.md).
- `StartClientVersion` в `gamemode.json` — число после точки: для 1.800 это `800`.
- Версия 1.802 на момент составления таблицы ещё не вышла в магазине.
- Имена членов пишите точно как здесь: регистр букв важен.

## Новые члены (нет в 1.740/1.741)

| Член | Служба | Вид | С версии |
|---|---|---|---|
| `SeeThroughWalls` | [contextedProperties](#contextedproperties) | свойство | 1.800 |
| `SeeThroughWallsArrows` | [contextedProperties](#contextedproperties) | свойство | 1.800 |
| `SeeThroughWallsDistance` | [contextedProperties](#contextedproperties) | свойство | 1.800 |
| `SeeThroughWallsOutline` | [contextedProperties](#contextedproperties) | свойство | 1.800 |
| `RestoreHealth` | [Inventory](#inventory) | метод | 1.800 |
| `SelectSlot` | [Inventory](#inventory) | метод | 1.742 |

## Содержание

- [Analytics](#analytics)
- [AnalyticsParameter](#analyticsparameter)
- [ApiEvent](#apievent)
- [ApiFunc](#apifunc)
- [AreaPlayerTriggerService](#areaplayertriggerservice)
- [AreaService](#areaservice)
- [AreaViewService](#areaviewservice)
- [basic](#basic)
- [BlockArea](#blockarea)
- [Bots](#bots)
- [BreackGraph](#breackgraph)
- [Build](#build)
- [BuildBlocksSet](#buildblocksset)
- [Chat](#chat)
- [Color](#color)
- [contextedProperties](#contextedproperties)
- [ContextTypes](#contexttypes)
- [Damage](#damage)
- [DisplayValueHeader](#displayvalueheader)
- [FromOfficialMapLists](#fromofficialmaplists)
- [FromSameMapList](#fromsamemaplist)
- [Game](#game)
- [GameMode](#gamemode)
- [GetInventoryItemParams](#getinventoryitemparams)
- [HumanBotSpawnData](#humanbotspawndata)
- [IApiProp](#iapiprop)
- [IArea](#iarea)
- [IAreaView](#iareaview)
- [IAreaViewContext](#iareaviewcontext)
- [IBlockEditData](#iblockeditdata)
- [IBlocksSet](#iblocksset)
- [IBot](#ibot)
- [IBotDeathData](#ibotdeathdata)
- [IBuildContext](#ibuildcontext)
- [IContextedProperty](#icontextedproperty)
- [IHitData](#ihitdata)
- [IKillContributionItem](#ikillcontributionitem)
- [IKillReport](#ikillreport)
- [IMapChange](#imapchange)
- [IMapChangeDetails](#imapchangedetails)
- [IMenuItemsService](#imenuitemsservice)
- [Index](#index)
- [IndexRange](#indexrange)
- [Inventory](#inventory)
- [IPlayerContext](#iplayercontext)
- [IPlayerTimerApi](#iplayertimerapi)
- [IPlayerTimersContext](#iplayertimerscontext)
- [IPlayerTrigger](#iplayertrigger)
- [IPropertiesContextedService](#ipropertiescontextedservice)
- [IRangesSet](#irangesset)
- [IReadOnlyApiProp](#ireadonlyapiprop)
- [IRoomHandler](#iroomhandler)
- [IRoomsFilter](#iroomsfilter)
- [ITagsSet](#itagsset)
- [ITeamContext](#iteamcontext)
- [ITeamTimerApi](#iteamtimerapi)
- [ITeamTimersContext](#iteamtimerscontext)
- [IUIContext](#iuicontext)
- [LeaderBoard](#leaderboard)
- [LeaderBoardTeamItem](#leaderboardteamitem)
- [Localization](#localization)
- [log](#log)
- [Map](#map)
- [MapEditor](#mapeditor)
- [menu](#menu)
- [msg](#msg)
- [NewGame](#newgame)
- [NewGameData](#newgamedata)
- [NewGameVote](#newgamevote)
- [NewGameVoteDTO](#newgamevotedto)
- [NewGameVoteStartParameters](#newgamevotestartparameters)
- [OnlyUniqueVariants](#onlyuniquevariants)
- [Permissions](#permissions)
- [Player](#player)
- [Players](#players)
- [Popups](#popups)
- [Properties](#properties)
- [Properties.Context](#propertiescontext)
- [Properties.Player](#propertiesplayer)
- [Properties.Property](#propertiesproperty)
- [Properties.Room](#propertiesroom)
- [Properties.Room/Team/Player](#propertiesroomteamplayer)
- [Room](#room)
- [room](#room-1)
- [RoomConstructor](#roomconstructor)
- [RoomMessageData](#roommessagedata)
- [Rooms](#rooms)
- [ScoreInfo](#scoreinfo)
- [ScoreInformMessage](#scoreinformmessage)
- [SpawnContext](#spawncontext)
- [Spawns](#spawns)
- [Spawns.SpawnPointsData](#spawnsspawnpointsdata)
- [Spawns.SpawnPointsGroup](#spawnsspawnpointsgroup)
- [Spawns.SpawnPointsGroupIndexSet](#spawnsspawnpointsgroupindexset)
- [Team](#team)
- [TeamPropertyBinding](#teampropertybinding)
- [Teams](#teams)
- [TeamsBalancer](#teamsbalancer)
- [Timer](#timer)
- [Timers](#timers)
- [TimersContext](#timerscontext)
- [Ui](#ui)
- [Validate](#validate)
- [Variant](#variant)
- [Vector2](#vector2)
- [Vector3](#vector3)

## Analytics

Страница в справочнике: [Analytics](api/analytics.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AnalyticsParameter` | тип | ≤1.733 | да |
| `LogEvent` | метод | ≤1.733 | да |

## AnalyticsParameter

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AnalyticsParameter` | ctor | ≤1.733 | да |
| `Name` | field | ≤1.733 | да |
| `Type` | field | ≤1.733 | да |
| `Value` | field | ≤1.733 | да |

## ApiEvent

Страница в справочнике: [ApiEvent](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## ApiFunc

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Remove` | метод | ≤1.733 | да |
| `Set` | метод | ≤1.733 | да |

## AreaPlayerTriggerService

Страница в справочнике: [AreaPlayerTriggerService](api/area-triggers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `GetEnumerator` | метод | ≤1.733 | да |
| `OnTrigger` | событие | ≤1.733 | да |

## AreaService

Страница в справочнике: [AreaService](api/areas.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `GetByTag` | метод | ≤1.733 | да |
| `GetEnumerator` | метод | ≤1.733 | да |
| `OnArea` | событие | ≤1.733 | да |

## AreaViewService

Страница в справочнике: [AreaViewService](api/area-view.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |

## basic

Страница в справочнике: [basic](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Log` | свойство | ≤1.733 | да |
| `Msg` | свойство | ≤1.733 | да |

## BlockArea

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlockId` | field | ≤1.733 | да |
| `Range` | field | ≤1.733 | да |

## Bots

Страница в справочнике: [Bots](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Alive` | свойство | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `CreateHuman` | метод | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `OnBotDeath` | событие | ≤1.733 | да |
| `OnBotRemove` | событие | ≤1.733 | да |
| `OnNewBot` | событие | ≤1.733 | да |
| `PoolSize` | свойство | ≤1.733 | да |

## BreackGraph

Страница в справочнике: [BreackGraph](api/breack-graph.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlockRoot` | метод | ≤1.733 | да |
| `BreackAll` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `OnlyPlayerBlocksDmg` | свойство | ≤1.733 | да |
| `OnOptions` | событие | ≤1.733 | да |
| `PlayerBlockBoost` | свойство | ≤1.733 | да |
| `PlayerBlockDmg` | свойство | ≤1.733 | да |
| `WeakBlocks` | свойство | ≤1.733 | да |

## Build

Страница в справочнике: [Build](api/build.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |

## BuildBlocksSet

Страница в справочнике: [BuildBlocksSet](api/build.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `AllClear` | свойство | ≤1.733 | да |
| `Blue` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `NullSet` | свойство | ≤1.733 | да |
| `Red` | свойство | ≤1.733 | да |

## Chat

Страница в справочнике: [Chat](api/chat.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetAllMessages` | метод | ≤1.733 | да |
| `OnMessage` | событие | ≤1.733 | да |
| `RoomMessageData` | тип | ≤1.733 | да |

## Color

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `a` | field | ≤1.733 | да |
| `b` | field | ≤1.733 | да |
| `Color` | ctor | ≤1.733 | да |
| `FromInt32` | метод | ≤1.733 | да |
| `g` | field | ≤1.733 | да |
| `r` | field | ≤1.733 | да |
| `ToInt32` | метод | ≤1.733 | да |

## contextedProperties

Страница в справочнике: [contextedProperties](api/contexted-properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BuildSpeed` | свойство | ≤1.733 | да |
| `GetContext` | метод | ≤1.733 | да |
| `InventoryType` | свойство | ≤1.733 | да |
| `MaxHp` | свойство | ≤1.733 | да |
| `SeeThroughWalls` | свойство | 1.800 | нет |
| `SeeThroughWallsArrows` | свойство | 1.800 | нет |
| `SeeThroughWallsDistance` | свойство | 1.800 | нет |
| `SeeThroughWallsOutline` | свойство | 1.800 | нет |
| `SkinType` | свойство | ≤1.733 | да |
| `StartBlocksCount` | свойство | ≤1.733 | да |

## ContextTypes

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | перечисление | ≤1.733 | да |
| `Room` | перечисление | ≤1.733 | да |
| `Team` | перечисление | ≤1.733 | да |

## Damage

Страница в справочнике: [Damage](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DamageIn` | свойство | ≤1.733 | да |
| `DamageOut` | свойство | ≤1.733 | да |
| `FriendlyFire` | свойство | ≤1.733 | да |
| `GetContext` | метод | ≤1.733 | да |
| `GranadeTouchExplosion` | свойство | ≤1.733 | да |
| `IHitData` | тип | ≤1.733 | да |
| `IKillContributionItem` | тип | ≤1.733 | да |
| `IKillReport` | тип | ≤1.733 | да |
| `OnDamage` | событие | ≤1.733 | да |
| `OnDeath` | событие | ≤1.733 | да |
| `OnHit` | событие | ≤1.733 | да |
| `OnKill` | событие | ≤1.733 | да |
| `OnKillReport` | событие | ≤1.733 | да |

## DisplayValueHeader

Страница в справочнике: [DisplayValueHeader](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DisplayName` | field | ≤1.733 | да |
| `DisplayValueHeader` | ctor | ≤1.733 | да |
| `ShortDisplayName` | field | ≤1.733 | да |
| `Value` | field | ≤1.733 | да |

## FromOfficialMapLists

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Count` | свойство | ≤1.733 | да |
| `ExcludeSameMapList` | свойство | ≤1.733 | да |

## FromSameMapList

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Count` | свойство | ≤1.733 | да |

## Game

Страница в справочнике: [Game](api/game.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GameOver` | метод | ≤1.733 | да |
| `IsGameOver` | свойство | ≤1.733 | да |
| `OnGameOver` | событие | ≤1.733 | да |
| `OnPlayersWin` | событие | ≤1.733 | да |
| `OnTeamsWin` | событие | ≤1.733 | да |
| `RestartGame` | метод | ≤1.733 | да |

## GameMode

Страница в справочнике: [GameMode](api/game-mode.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GameLength` | свойство | ≤1.733 | да |
| `GetBool` | метод | ≤1.733 | да |
| `GetFloat` | метод | ≤1.733 | да |
| `GetInt` | метод | ≤1.733 | да |
| `GetString` | метод | ≤1.733 | да |
| `Parameters` | свойство | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |

## GetInventoryItemParams

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AmmoCount` | field | ≤1.733 | да |
| `GetItemType` | field | ≤1.733 | да |
| `Id` | field | ≤1.733 | да |

## HumanBotSpawnData

Страница в справочнике: [HumanBotSpawnData](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `LookAt` | field | ≤1.733 | да |
| `Position` | field | ≤1.733 | да |
| `Rotation` | field | ≤1.733 | да |
| `SkinId` | field | ≤1.733 | да |
| `WeaponId` | field | ≤1.733 | да |

## IApiProp

Страница в справочнике: [IApiProp](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AddListener` | метод | ≤1.733 | да |
| `IsChanged` | свойство | ≤1.733 | да |
| `RemoveListener` | метод | ≤1.733 | да |
| `Reset` | метод | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |
| `ValueType` | свойство | ≤1.733 | да |

## IArea

Страница в справочнике: [IArea](api/areas.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Contains` | метод | ≤1.733 | да |
| `IsEmpty` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnData` | событие | ≤1.733 | да |
| `OnEmpty` | событие | ≤1.733 | да |
| `Ranges` | свойство | ≤1.733 | да |
| `Tags` | свойство | ≤1.733 | да |

## IAreaView

Страница в справочнике: [IAreaView](api/area-view.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Area` | свойство | ≤1.733 | да |
| `Color` | свойство | ≤1.733 | да |
| `Enable` | свойство | ≤1.733 | да |
| `GetAreas` | метод | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnArea` | событие | ≤1.733 | да |
| `OnData` | событие | ≤1.733 | да |
| `Reset` | метод | ≤1.733 | да |
| `Tags` | свойство | ≤1.733 | да |

## IAreaViewContext

Страница в справочнике: [IAreaViewContext](api/area-view.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `OnView` | событие | ≤1.733 | да |

## IBlockEditData

Страница в справочнике: [IBlockEditData](api/map-editor.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlockChanges` | свойство | ≤1.733 | да |
| `MapChange` | свойство | ≤1.733 | да |
| `Player` | свойство | ≤1.733 | да |

## IBlocksSet

Страница в справочнике: [IBlocksSet](api/build.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Contains` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `GetByIndex` | метод | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |

## IBot

Страница в справочнике: [IBot](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Alive` | свойство | ≤1.733 | да |
| `Attack` | свойство | ≤1.733 | да |
| `Destroy` | метод | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `LookAt` | метод | ≤1.733 | да |
| `LookDirection` | свойство | ≤1.733 | да |
| `Position` | свойство | ≤1.733 | да |
| `Rotation` | свойство | ≤1.733 | да |
| `SetPositionAndDirection` | метод | ≤1.733 | да |
| `SkinId` | свойство | ≤1.733 | да |
| `WeaponId` | свойство | ≤1.733 | да |

## IBotDeathData

Страница в справочнике: [IBotDeathData](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Bot` | свойство | ≤1.733 | да |
| `Player` | свойство | ≤1.733 | да |

## IBuildContext

Страница в справочнике: [IBuildContext](api/build.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BalkLen` | свойство | ≤1.733 | да |
| `BalkLenChange` | свойство | ≤1.733 | да |
| `BlocksSet` | свойство | ≤1.733 | да |
| `BuildBlockId` | свойство | ≤1.733 | да |
| `BuildModeEnable` | свойство | ≤1.733 | да |
| `BuildRangeEnable` | свойство | ≤1.733 | да |
| `ChangeCameraPointsEnable` | свойство | ≤1.733 | да |
| `ChangeMapAuthorsEnable` | свойство | ≤1.733 | да |
| `ChangeSpawnsEnable` | свойство | ≤1.733 | да |
| `CollapseChangeEnable` | свойство | ≤1.733 | да |
| `FillQuad` | свойство | ≤1.733 | да |
| `FloodFill` | свойство | ≤1.733 | да |
| `FlyEnable` | свойство | ≤1.733 | да |
| `GenMapEnable` | свойство | ≤1.733 | да |
| `LoadMapEnable` | свойство | ≤1.733 | да |
| `Pipette` | свойство | ≤1.733 | да |
| `QuadChangeEnable` | свойство | ≤1.733 | да |
| `RemoveQuad` | свойство | ≤1.733 | да |
| `RenameMapEnable` | свойство | ≤1.733 | да |
| `SetSkyEnable` | свойство | ≤1.733 | да |

## IContextedProperty

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `HasValue` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnValue` | событие | ≤1.733 | да |
| `Reset` | метод | ≤1.733 | да |
| `ResetUp` | метод | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |

## IHitData

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ColliderID` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `Death` | свойство | ≤1.733 | да |
| `IsHeadShot` | свойство | ≤1.733 | да |
| `ShootPoint` | свойство | ≤1.733 | да |
| `WeaponID` | свойство | ≤1.733 | да |

## IKillContributionItem

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Attacker` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `Hits` | свойство | ≤1.733 | да |
| `IsKiller` | свойство | ≤1.733 | да |

## IKillReport

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Items` | свойство | ≤1.733 | да |
| `Killer` | свойство | ≤1.733 | да |
| `KillHit` | свойство | ≤1.733 | да |
| `Victim` | свойство | ≤1.733 | да |

## IMapChange

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlockId` | свойство | ≤1.733 | да |
| `Range` | свойство | ≤1.733 | да |

## IMapChangeDetails

Страница в справочнике: [IMapChangeDetails](api/map-editor.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapChange` | свойство | ≤1.733 | да |
| `OldMapData` | свойство | ≤1.733 | да |
| `Player` | свойство | ≤1.733 | да |

## IMenuItemsService

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CristmasTree` | свойство | ≤1.733 | да |
| `Fireworks` | свойство | ≤1.733 | да |
| `OnCristmassTree` | событие | ≤1.733 | да |
| `OnFireworks` | событие | ≤1.733 | да |
| `OnSkyColor` | событие | ≤1.733 | да |
| `SkyColor` | свойство | ≤1.733 | да |

## Index

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CompareTo` | метод | ≤1.733 | да |
| `Index` | ctor | ≤1.733 | да |
| `ToVector` | метод | ≤1.733 | да |
| `x` | field | ≤1.733 | да |
| `y` | field | ≤1.733 | да |
| `z` | field | ≤1.733 | да |

## IndexRange

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlocksCount` | field | ≤1.733 | да |
| `Center` | field | ≤1.733 | да |
| `End` | field | ≤1.733 | да |
| `IndexRange` | ctor | ≤1.733 | да |
| `IsCorrect` | field | ≤1.733 | да |
| `Size` | field | ≤1.733 | да |
| `Start` | field | ≤1.733 | да |

## Inventory

Страница в справочнике: [Inventory](api/inventory.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Build` | свойство | ≤1.733 | да |
| `BuildInfinity` | свойство | ≤1.733 | да |
| `Explosive` | свойство | ≤1.733 | да |
| `ExplosiveInfinity` | свойство | ≤1.733 | да |
| `GetContext` | метод | ≤1.733 | да |
| `GetInventoryItemParams` | тип | ≤1.733 | да |
| `Main` | свойство | ≤1.733 | да |
| `MainInfinity` | свойство | ≤1.733 | да |
| `Melee` | свойство | ≤1.733 | да |
| `Restore` | метод | ≤1.733 | да |
| `RestoreHealth` | метод | 1.800 | нет |
| `RestoreMagazine` | метод | ≤1.733 | да |
| `Secondary` | свойство | ≤1.733 | да |
| `SecondaryInfinity` | свойство | ≤1.733 | да |
| `SelectSlot` | метод | 1.742 | нет |
| `TrySetFirstItem` | метод | ≤1.733 | да |

## IPlayerContext

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |

## IPlayerTimerApi

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |

## IPlayerTimersContext

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |

## IPlayerTrigger

Страница в справочнике: [IPlayerTrigger](api/area-triggers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Area` | свойство | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `Enable` | свойство | ≤1.733 | да |
| `GetAreas` | метод | ≤1.733 | да |
| `GetPlayers` | метод | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnArea` | событие | ≤1.733 | да |
| `OnData` | событие | ≤1.733 | да |
| `OnEnter` | событие | ≤1.733 | да |
| `OnExit` | событие | ≤1.733 | да |
| `Tags` | свойство | ≤1.733 | да |

## IPropertiesContextedService

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetProperty` | метод | ≤1.733 | да |

## IRangesSet

Страница в справочнике: [IRangesSet](api/areas.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Area` | свойство | ≤1.733 | да |
| `Clear` | метод | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `GetAveragePosition` | метод | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## IReadOnlyApiProp

Страница в справочнике: [IReadOnlyApiProp](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnValue` | событие | ≤1.733 | да |

## IRoomHandler

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GameMode` | свойство | ≤1.733 | да |
| `GameModeParameters` | свойство | ≤1.733 | да |
| `HasPassword` | свойство | ≤1.733 | да |
| `IsClientVersionCorrectForGameMode` | свойство | ≤1.733 | да |
| `IsExperimental` | свойство | ≤1.733 | да |
| `IsFull` | свойство | ≤1.733 | да |
| `IsOpen` | свойство | ≤1.733 | да |
| `Join` | метод | ≤1.733 | да |
| `Map` | свойство | ≤1.733 | да |
| `MapListId` | свойство | ≤1.733 | да |
| `MinLvl` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `NetworkVersion` | свойство | ≤1.733 | да |
| `PlayersCount` | свойство | ≤1.733 | да |
| `PlayersMax` | свойство | ≤1.733 | да |

## IRoomsFilter

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `FilterRoom` | метод | ≤1.733 | да |

## ITagsSet

Страница в справочнике: [ITagsSet](api/areas.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Clear` | метод | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## ITeamContext

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## ITeamTimerApi

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## ITeamTimersContext

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## IUIContext

Страница в справочнике: [IUIContext](api/ui.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Hint` | свойство | ≤1.733 | да |
| `MainTimerId` | свойство | ≤1.733 | да |
| `QuadsCount` | свойство | ≤1.733 | да |
| `TeamProp1` | свойство | ≤1.733 | да |
| `TeamProp2` | свойство | ≤1.733 | да |

## LeaderBoard

Страница в справочнике: [LeaderBoard](api/leaderboard.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Compare` | метод | ≤1.733 | да |
| `GetPlayers` | метод | ≤1.733 | да |
| `GetTeams` | метод | ≤1.733 | да |
| `PlayerLeaderBoardValues` | свойство | ≤1.733 | да |
| `PlayersWeightGetter` | свойство | ≤1.733 | да |
| `TeamLeaderBoardValue` | свойство | ≤1.733 | да |
| `TeamWeightGetter` | свойство | ≤1.733 | да |

## LeaderBoardTeamItem

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |
| `Weight` | свойство | ≤1.733 | да |

## Localization

Страница в справочнике: [Localization](api/localization.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CurrentLanguage` | свойство | ≤1.733 | да |
| `T` | метод | ≤1.733 | да |

## log

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Debug` | метод | ≤1.733 | да |
| `Err` | метод | ≤1.733 | да |
| `Warn` | метод | ≤1.733 | да |

## Map

Страница в справочнике: [Map](api/map.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `LoadRandomMap` | метод | ≤1.733 | да |
| `MapId` | свойство | ≤1.733 | да |
| `MapListId` | свойство | ≤1.733 | да |
| `MapMeta` | свойство | ≤1.733 | да |
| `OnLoad` | событие | ≤1.733 | да |
| `Rotation` | свойство | ≤1.733 | да |

## MapEditor

Страница в справочнике: [MapEditor](api/map-editor.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetBlockAreas` | метод | ≤1.733 | да |
| `GetBlockId` | метод | ≤1.733 | да |
| `OnMapEdited` | событие | ≤1.733 | да |
| `SetBlock` | метод | ≤1.733 | да |
| `SetBlockArea` | метод | ≤1.733 | да |
| `SetBlockRange` | метод | ≤1.733 | да |

## menu

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ItemsService` | свойство | ≤1.733 | да |

## msg

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Show` | метод | ≤1.733 | да |
| `ShowError` | метод | ≤1.733 | да |

## NewGame

Страница в справочнике: [NewGame](api/new-game.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `NewGameData` | тип | ≤1.733 | да |
| `RestartGame` | метод | ≤1.733 | да |

## NewGameData

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapId` | field | ≤1.733 | да |
| `MapListId` | field | ≤1.733 | да |

## NewGameVote

Страница в справочнике: [NewGameVote](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Data` | свойство | ≤1.733 | да |
| `FromOfficialMapLists` | тип | ≤1.733 | да |
| `FromSameMapList` | тип | ≤1.733 | да |
| `IsActive` | свойство | ≤1.733 | да |
| `LapsedTime` | свойство | ≤1.733 | да |
| `NewGameVoteStartParameters` | тип | ≤1.733 | да |
| `OnData` | событие | ≤1.733 | да |
| `OnlyUniqueVariants` | тип | ≤1.733 | да |
| `OnResult` | событие | ≤1.733 | да |
| `OnVote` | событие | ≤1.733 | да |
| `Result` | свойство | ≤1.733 | да |
| `SameVariant` | тип | ≤1.733 | да |
| `Start` | метод | ≤1.733 | да |
| `Variant` | тип | ≤1.733 | да |
| `Votes` | свойство | ≤1.733 | да |

## NewGameVoteDTO

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `EndTime` | field | ≤1.733 | да |
| `Variants` | field | ≤1.733 | да |

## NewGameVoteStartParameters

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Timer` | field | ≤1.733 | да |
| `Variants` | field | ≤1.733 | да |

## OnlyUniqueVariants

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapListUnique` | свойство | ≤1.733 | да |
| `MapUnique` | свойство | ≤1.733 | да |

## Permissions

Страница в справочнике: [Permissions](api/permissions.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Value` | свойство | ≤1.733 | да |

## Player

Страница в справочнике: [Player](api/players.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Build` | свойство | ≤1.733 | да |
| `ContextedProperties` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `IdInRoom` | свойство | ≤1.733 | да |
| `Inventory` | свойство | ≤1.733 | да |
| `IsAlive` | свойство | ≤1.733 | да |
| `IsOnline` | свойство | ≤1.733 | да |
| `NickName` | свойство | ≤1.733 | да |
| `OnIsAlive` | событие | ≤1.733 | да |
| `OnIsOnline` | событие | ≤1.733 | да |
| `OnNickName` | событие | ≤1.733 | да |
| `OnTeam` | событие | ≤1.733 | да |
| `PopUp` | метод | ≤1.733 | да |
| `Position` | свойство | ≤1.733 | да |
| `PositionIndex` | свойство | ≤1.733 | да |
| `Properties` | свойство | ≤1.733 | да |
| `Rotation` | свойство | ≤1.733 | да |
| `SetPositionAndRotation` | метод | ≤1.733 | да |
| `Spawns` | свойство | ≤1.733 | да |
| `Team` | свойство | ≤1.733 | да |
| `Timers` | свойство | ≤1.733 | да |
| `Ui` | свойство | ≤1.733 | да |

## Players

Страница в справочнике: [Players](api/players.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `GetByRoomId` | метод | ≤1.733 | да |
| `GetEnumerator` | метод | ≤1.733 | да |
| `MaxCount` | свойство | ≤1.733 | да |
| `OnPlayerConnected` | событие | ≤1.733 | да |
| `OnPlayerDisconnected` | событие | ≤1.733 | да |

## Popups

Страница в справочнике: [Popups](api/popups.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `PopUp` | метод | ≤1.733 | да |

## Properties

Страница в справочнике: [Properties](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `OnPlayerProperty` | событие | ≤1.733 | да |
| `OnRoomProperty` | событие | ≤1.733 | да |
| `OnTeamProperty` | событие | ≤1.733 | да |

## Properties.Context

Страница в справочнике: [Properties.Context](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Get` | метод | ≤1.733 | да |
| `GetAllProperties` | метод | ≤1.733 | да |
| `GetProperties` | метод | ≤1.733 | да |
| `GetReadOnly` | метод | ≤1.733 | да |
| `TryGetProperty` | метод | ≤1.733 | да |

## Properties.Player

Страница в справочнике: [Properties.Player](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Deaths` | свойство | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `Immortality` | свойство | ≤1.733 | да |
| `Kills` | свойство | ≤1.733 | да |
| `Lvl` | свойство | ≤1.733 | да |
| `Scores` | свойство | ≤1.733 | да |
| `Spawns` | свойство | ≤1.733 | да |
| `TesterLvl` | свойство | ≤1.733 | да |

## Properties.Property

Страница в справочнике: [Properties.Property](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Context` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnValue` | событие | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |
| `ValueType` | свойство | ≤1.733 | да |

## Properties.Room

Страница в справочнике: [Properties.Room](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GameModeName` | свойство | ≤1.733 | да |
| `IsOpen` | свойство | ≤1.733 | да |

## Properties.Room/Team/Player

Страница в справочнике: [Properties.Room/Team/Player](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnProperty` | событие | ≤1.733 | да |

## Room

Страница в справочнике: [Room](api/room.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Close` | метод | ≤1.733 | да |

## room

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Game` | свойство | ≤1.733 | да |
| `Inventory` | свойство | ≤1.733 | да |
| `LeaderBoard` | свойство | ≤1.733 | да |
| `Players` | свойство | ≤1.733 | да |
| `PopUp` | метод | ≤1.733 | да |
| `PopupsEnable` | свойство | ≤1.733 | да |
| `Properties` | свойство | ≤1.733 | да |
| `Spawns` | свойство | ≤1.733 | да |
| `Teams` | свойство | ≤1.733 | да |
| `TeamsBalancer` | свойство | ≤1.733 | да |
| `Timers` | свойство | ≤1.733 | да |
| `Ui` | свойство | ≤1.733 | да |

## RoomConstructor

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnRoomCreated` | событие | ≤1.733 | да |
| `TryCreateRoom` | метод | ≤1.733 | да |

## RoomMessageData

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `NickName` | field | ≤1.733 | да |
| `Sender` | field | ≤1.733 | да |
| `TeamId` | field | ≤1.733 | да |
| `Text` | field | ≤1.733 | да |

## Rooms

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetRoomByNameAsync` | метод | ≤1.733 | да |
| `MakeRequestAsync` | метод | ≤1.733 | да |
| `OnRoomDetailsRequest` | событие | ≤1.733 | да |
| `ShowDetails` | метод | ≤1.733 | да |

## ScoreInfo

Страница в справочнике: [ScoreInfo](api/ui.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Show` | метод | ≤1.733 | да |

## ScoreInformMessage

Страница в справочнике: [ScoreInformMessage](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `IsHeadshot` | field | ≤1.733 | да |
| `Scores` | field | ≤1.733 | да |
| `Type` | field | ≤1.733 | да |
| `WeaponId` | field | ≤1.733 | да |

## SpawnContext

Страница в справочнике: [SpawnContext](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CustomSpawnPoints` | свойство | ≤1.733 | да |
| `DefaultSpawnArgs` | свойство | ≤1.733 | да |
| `Despawn` | метод | ≤1.733 | да |
| `Enable` | свойство | ≤1.733 | да |
| `IsSpawned` | свойство | ≤1.733 | да |
| `OnDespawn` | событие | ≤1.733 | да |
| `OnSpawn` | событие | ≤1.733 | да |
| `RespawnEnable` | свойство | ≤1.733 | да |
| `RespawnTime` | свойство | ≤1.733 | да |
| `Spawn` | метод | ≤1.733 | да |
| `SpawnArgs` | тип | ≤1.733 | да |
| `SpawnPointsGroups` | свойство | ≤1.733 | да |
| `TimeToSpawn` | свойство | ≤1.733 | да |

## Spawns

Страница в справочнике: [Spawns](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DefaultBlueTeamSpawnPointsGroupId` | свойство | ≤1.733 | да |
| `DefaultNoTeamSpawnPointsGroupId` | свойство | ≤1.733 | да |
| `DefaultRedTeamSpawnPointsGroupId` | свойство | ≤1.733 | да |
| `GetContext` | метод | ≤1.733 | да |
| `GetSpawnRotation` | метод | ≤1.733 | да |
| `OnDespawn` | событие | ≤1.733 | да |
| `OnSpawn` | событие | ≤1.733 | да |
| `SpawnPoints` | свойство | ≤1.733 | да |

## Spawns.SpawnPointsData

Страница в справочнике: [Spawns.SpawnPointsData](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `GetAllSpawnPointsGroups` | метод | ≤1.733 | да |
| `GetGroup` | метод | ≤1.733 | да |

## Spawns.SpawnPointsGroup

Страница в справочнике: [Spawns.SpawnPointsGroup](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Clear` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `GetRandomSpawnpoint` | метод | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `OnAdd` | событие | ≤1.733 | да |
| `OnRemove` | событие | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## Spawns.SpawnPointsGroupIndexSet

Страница в справочнике: [Spawns.SpawnPointsGroupIndexSet](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Clear` | метод | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `OnAdd` | событие | ≤1.733 | да |
| `OnRemove` | событие | ≤1.733 | да |
| `Random` | метод | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## Team

Страница в справочнике: [Team](api/teams.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `Build` | свойство | ≤1.733 | да |
| `Clear` | метод | ≤1.733 | да |
| `Color` | свойство | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `ContextedProperties` | свойство | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `GetAlivePlayersCount` | метод | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `Inventory` | свойство | ≤1.733 | да |
| `IsActive` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnAddPlayer` | событие | ≤1.733 | да |
| `OnRemove` | событие | ≤1.733 | да |
| `Players` | свойство | ≤1.733 | да |
| `PopUp` | метод | ≤1.733 | да |
| `Properties` | свойство | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |
| `Spawns` | свойство | ≤1.733 | да |
| `Timers` | свойство | ≤1.733 | да |
| `Ui` | свойство | ≤1.733 | да |

## TeamPropertyBinding

Страница в справочнике: [TeamPropertyBinding](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Prop` | field | ≤1.733 | да |
| `Team` | field | ≤1.733 | да |

## Teams

Страница в справочнике: [Teams](api/teams.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Contains` | метод | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `OnAddTeam` | событие | ≤1.733 | да |
| `OnPlayerChangeTeam` | событие | ≤1.733 | да |
| `OnRemoveTeam` | событие | ≤1.733 | да |
| `OnRequestJoinTeam` | событие | ≤1.733 | да |
| `TeamsCount` | свойство | ≤1.733 | да |
| `TryGetTeam` | метод | ≤1.733 | да |

## TeamsBalancer

Страница в справочнике: [TeamsBalancer](api/teams-balancer.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BalanceTeams` | метод | ≤1.733 | да |
| `IsAutoBalance` | свойство | ≤1.733 | да |
| `MaxPlayerDifference` | свойство | ≤1.733 | да |
| `OnBalanceTeams` | событие | ≤1.733 | да |
| `OnIsAutoBalance` | событие | ≤1.733 | да |
| `OnMaxPlayerDifference` | событие | ≤1.733 | да |

## Timer

Страница в справочнике: [Timer](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Id` | свойство | ≤1.733 | да |
| `Interval` | свойство | ≤1.733 | да |
| `IsLoop` | свойство | ≤1.733 | да |
| `IsStarted` | свойство | ≤1.733 | да |
| `LapsedTime` | свойство | ≤1.733 | да |
| `OnIsStarted` | событие | ≤1.733 | да |
| `OnRestart` | событие | ≤1.733 | да |
| `OnTimer` | событие | ≤1.733 | да |
| `Restart` | метод | ≤1.733 | да |
| `RestartLoop` | метод | ≤1.733 | да |
| `Stop` | метод | ≤1.733 | да |

## Timers

Страница в справочнике: [Timers](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `OnPlayerTimer` | событие | ≤1.733 | да |
| `OnTeamTimer` | событие | ≤1.733 | да |

## TimersContext

Страница в справочнике: [TimersContext](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `OnIsStarted` | событие | ≤1.733 | да |
| `OnRestart` | событие | ≤1.733 | да |
| `OnTimer` | событие | ≤1.733 | да |

## Ui

Страница в справочнике: [Ui](api/ui.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `ScoresTopViewEnable` | свойство | ≤1.733 | да |

## Validate

Страница в справочнике: [Validate](api/validate.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `IsValid` | свойство | ≤1.733 | да |
| `Message` | свойство | ≤1.733 | да |
| `OnValid` | событие | ≤1.733 | да |
| `ReportInvalid` | метод | ≤1.733 | да |
| `ReportValid` | метод | ≤1.733 | да |

## Variant

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapId` | свойство | ≤1.733 | да |
| `MapListId` | свойство | ≤1.733 | да |

## Vector2

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Vector2` | ctor | ≤1.733 | да |
| `x` | field | ≤1.733 | да |
| `y` | field | ≤1.733 | да |

## Vector3

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ToIndex` | метод | ≤1.733 | да |
| `Vector3` | ctor | ≤1.733 | да |
| `x` | field | ≤1.733 | да |
| `y` | field | ≤1.733 | да |
| `z` | field | ≤1.733 | да |
