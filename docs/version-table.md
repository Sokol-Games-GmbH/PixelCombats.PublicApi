# Таблица версий: член API → версия клиента

<!-- Файл создан скриптом tools/gen_version_table.py из tools/api-members.json. Не правьте руками: правьте данные и запустите скрипт заново. -->

Здесь видно, с какой версии клиента Pixel Combats работает каждый член API режимов
и есть ли он у игроков на старых версиях 1.740/1.741.

Всего строк: 651. Новых (нет в 1.740/1.741): 88.

## Как читать

- Сначала идут новые члены — их нет у игроков на 1.740/1.741. Дальше — раздел на каждую службу или тип, по алфавиту.
- В разделе службы — ссылка на её страницу в справочнике и короткая таблица членов.
- `≤1.733` — член был в клиенте до выпуска 1.733. Его можно использовать без проверок.
- Версия выше 1.741 — член новый. Проверяйте его наличие в коде режима и поднимайте
  `StartClientVersion`. Как это делать, смотрите в [совместимости](concepts/compatibility.md).
- `StartClientVersion` в `gamemode.json` — число после точки: для 1.800 это `800`.
- Версии 1.806, 1.807 на момент составления таблицы ещё не вышли в магазине.
- Имена членов пишите точно как здесь: регистр букв важен.

## Новые члены (нет в 1.740/1.741)

| Член | Служба | Вид | С версии |
|---|---|---|---|
| `All` | [AreaEffectService](#areaeffectservice) | свойство | 1.805 |
| `Get` | [AreaEffectService](#areaeffectservice) | метод | 1.805 |
| `OnEffect` | [AreaEffectService](#areaeffectservice) | событие | 1.805 |
| `BotBehavior` | [BotBehavior](#botbehavior) | перечисление | 1.806 (ещё не вышла) |
| `None` | [BotBehavior](#botbehavior) | поле | 1.806 (ещё не вышла) |
| `Shooter` | [BotBehavior](#botbehavior) | поле | 1.806 (ещё не вышла) |
| `Target` | [BotBehavior](#botbehavior) | поле | 1.806 (ещё не вышла) |
| `Zombie` | [BotBehavior](#botbehavior) | поле | 1.806 (ещё не вышла) |
| `ZombieKnife` | [BotBehavior](#botbehavior) | поле | 1.806 (ещё не вышла) |
| `ZombieShooter` | [BotBehavior](#botbehavior) | поле | 1.807 (ещё не вышла) |
| `Attack` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `AttackPause` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Behavior` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Damage` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `DealDamage` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Difficulty` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Health` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `HearRange` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Move` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `SightRange` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Speed` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `StrafeWidth` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `Team` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `WakeOnHit` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `WakeOnNoise` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `WakeOnSight` | [BotBehaviorData](#botbehaviordata) | поле | 1.806 (ещё не вышла) |
| `BotDuty` | [BotDuty](#botduty) | перечисление | 1.807 (ещё не вышла) |
| `Guard` | [BotDuty](#botduty) | поле | 1.807 (ещё не вышла) |
| `None` | [BotDuty](#botduty) | поле | 1.807 (ещё не вышла) |
| `Patrol` | [BotDuty](#botduty) | поле | 1.807 (ещё не вышла) |
| `Wander` | [BotDuty](#botduty) | поле | 1.807 (ещё не вышла) |
| `Kind` | [BotDutyData](#botdutydata) | поле | 1.807 (ещё не вышла) |
| `LoseContactSeconds` | [BotDutyData](#botdutydata) | поле | 1.807 (ещё не вышла) |
| `PauseSeconds` | [BotDutyData](#botdutydata) | поле | 1.807 (ещё не вышла) |
| `Points` | [BotDutyData](#botdutydata) | поле | 1.807 (ещё не вышла) |
| `WalkSpeed` | [BotDutyData](#botdutydata) | поле | 1.807 (ещё не вышла) |
| `Auto` | [BotMove](#botmove) | поле | 1.806 (ещё не вышла) |
| `BotMove` | [BotMove](#botmove) | перечисление | 1.806 (ещё не вышла) |
| `Jump` | [BotMove](#botmove) | поле | 1.806 (ещё не вышла) |
| `Stand` | [BotMove](#botmove) | поле | 1.806 (ещё не вышла) |
| `Strafe` | [BotMove](#botmove) | поле | 1.806 (ещё не вышла) |
| `CreateBehaviorData` | [Bots](#bots) | метод | 1.806 (ещё не вышла) |
| `MaxBehaviorBots` | [Bots](#bots) | свойство | 1.806 (ещё не вышла) |
| `SetBehavior` | [Bots](#bots) | метод | 1.806 (ещё не вышла) |
| `TrySetDuty` | [Bots](#bots) | метод | 1.807 (ещё не вышла) |
| `Green` | [BuildBlocksSet](#buildblocksset) | свойство | 1.805 |
| `SeeThroughWallsTypes` | [contextedProperties](#contextedproperties) | перечисление | 1.800 |
| `ClientApiLevel` | [GameMode](#gamemode) | свойство | 1.805 |
| `Area` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `DamagePerTick` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Enable` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Kill` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Name` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `OnData` | [IAreaEffect](#iareaeffect) | событие | 1.805 |
| `Owner` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `SlowMul` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Solid` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Teams` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `TickSec` | [IAreaEffect](#iareaeffect) | свойство | 1.805 |
| `Behavior` | [IBot](#ibot) | свойство | 1.806 (ещё не вышла) |
| `Health` | [IBot](#ibot) | свойство | 1.806 (ещё не вышла) |
| `ChatMaxLength` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.806 (ещё не вышла) |
| `JumpHeightMul` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `MoveSpeedMul` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `PumpLevel` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `SeeThroughWalls` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.800 |
| `SeeThroughWallsArrows` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.800 |
| `SeeThroughWallsDistance` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.800 |
| `SeeThroughWallsEnemyArea` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `SeeThroughWallsOutline` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.800 |
| `ZombieLook` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `ZombieSounds` | [IContextedPropertiesContext](#icontextedpropertiescontext) | свойство | 1.805 |
| `Area` | [IInteractable](#iinteractable) | свойство | 1.805 |
| `Enable` | [IInteractable](#iinteractable) | свойство | 1.805 |
| `Hint` | [IInteractable](#iinteractable) | свойство | 1.805 |
| `Name` | [IInteractable](#iinteractable) | свойство | 1.805 |
| `OnUse` | [IInteractable](#iinteractable) | событие | 1.805 |
| `Hurt` | [IInventoryContext](#iinventorycontext) | метод | 1.805 |
| `RestoreHealth` | [IInventoryContext](#iinventorycontext) | метод | 1.800 |
| `SelectSlot` | [IInventoryContext](#iinventorycontext) | метод | 1.742 |
| `Get` | [Interact](#interact) | метод | 1.805 |
| `OnUse` | [Interact](#interact) | событие | 1.805 |
| `ClientVersion` | [IPlayerPropertiesContext](#iplayerpropertiescontext) | свойство | 1.805 |
| `AutoRespawn` | [ISpawnContext](#ispawncontext) | свойство | 1.805 |
| `Weight` | [LeaderBoardPlayerItem](#leaderboardplayeritem) | поле | 1.805 |
| `MinClientVersion` | [Players](#players) | свойство | 1.805 |
| `IsHost` | [Room](#room) | свойство | 1.805 |
| `IsMasterClient` | [Room](#room) | свойство | 1.805 |

## Содержание

- [Analytics](#analytics)
- [AnalyticsParameter](#analyticsparameter)
- [ApiEvent](#apievent)
- [ApiFunc](#apifunc)
- [AreaEffectService](#areaeffectservice)
- [AreaPlayerTriggerService](#areaplayertriggerservice)
- [AreaService](#areaservice)
- [AreaViewService](#areaviewservice)
- [basic](#basic)
- [BlockArea](#blockarea)
- [BotBehavior](#botbehavior)
- [BotBehaviorData](#botbehaviordata)
- [BotDuty](#botduty)
- [BotDutyData](#botdutydata)
- [BotMove](#botmove)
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
- [IAreaEffect](#iareaeffect)
- [IAreaView](#iareaview)
- [IAreaViewContext](#iareaviewcontext)
- [IBlockEditData](#iblockeditdata)
- [IBlocksSet](#iblocksset)
- [IBot](#ibot)
- [IBotDeathData](#ibotdeathdata)
- [IBuildContext](#ibuildcontext)
- [IContextedPropertiesContext](#icontextedpropertiescontext)
- [IContextedProperty](#icontextedproperty)
- [IDamageContext](#idamagecontext)
- [IHitData](#ihitdata)
- [IInteractable](#iinteractable)
- [IInventoryContext](#iinventorycontext)
- [IKillContributionItem](#ikillcontributionitem)
- [IKillReport](#ikillreport)
- [IMapChange](#imapchange)
- [IMapChangeDetails](#imapchangedetails)
- [IMenuItemsService](#imenuitemsservice)
- [Index](#index)
- [IndexRange](#indexrange)
- [Interact](#interact)
- [Inventory](#inventory)
- [IPlayerApi](#iplayerapi)
- [IPlayerBuildContext](#iplayerbuildcontext)
- [IPlayerContext](#iplayercontext)
- [IPlayerPropertiesContext](#iplayerpropertiescontext)
- [IPlayerSpawnContext](#iplayerspawncontext)
- [IPlayerTimerApi](#iplayertimerapi)
- [IPlayerTimersContext](#iplayertimerscontext)
- [IPlayerTrigger](#iplayertrigger)
- [IPopups](#ipopups)
- [IPropertiesContext](#ipropertiescontext)
- [IPropertiesContextedService](#ipropertiescontextedservice)
- [IProperty](#iproperty)
- [IRangesSet](#irangesset)
- [IReadOnlyApiProp](#ireadonlyapiprop)
- [IReadOnlyProperty](#ireadonlyproperty)
- [IRoomHandler](#iroomhandler)
- [IRoomPropertiesContext](#iroompropertiescontext)
- [IRoomsFilter](#iroomsfilter)
- [IRoomSpawnContext](#iroomspawncontext)
- [IRoomTimersContext](#iroomtimerscontext)
- [ISpawnContext](#ispawncontext)
- [ISpawnPointsData](#ispawnpointsdata)
- [ISpawnPointsGroup](#ispawnpointsgroup)
- [ISpawnPointsGroupIndexSet](#ispawnpointsgroupindexset)
- [ITagsSet](#itagsset)
- [ITeamApi](#iteamapi)
- [ITeamContext](#iteamcontext)
- [ITeamPropertiesContext](#iteampropertiescontext)
- [ITeamSpawnContext](#iteamspawncontext)
- [ITeamTimerApi](#iteamtimerapi)
- [ITeamTimersContext](#iteamtimerscontext)
- [ITimerApi](#itimerapi)
- [ITimersContext](#itimerscontext)
- [IUIContext](#iuicontext)
- [LeaderBoard](#leaderboard)
- [LeaderBoardPlayerItem](#leaderboardplayeritem)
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
- [Players](#players)
- [Properties](#properties)
- [Room](#room)
- [room](#room-1)
- [RoomConstructor](#roomconstructor)
- [RoomMessageData](#roommessagedata)
- [Rooms](#rooms)
- [SameVariant](#samevariant)
- [ScoreInfo](#scoreinfo)
- [ScoreInformMessage](#scoreinformmessage)
- [Spawns](#spawns)
- [TeamPropertyBinding](#teampropertybinding)
- [Teams](#teams)
- [TeamsBalancer](#teamsbalancer)
- [Timers](#timers)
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

Страница в справочнике: [AnalyticsParameter](api/analytics.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AnalyticsParameter` | конструктор | ≤1.733 | да |
| `Name` | поле | ≤1.733 | да |
| `Type` | поле | ≤1.733 | да |
| `Types` | перечисление | ≤1.733 | да |
| `Value` | поле | ≤1.733 | да |

## ApiEvent

Страница в справочнике: [ApiEvent](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Add` | метод | ≤1.733 | да |
| `Remove` | метод | ≤1.733 | да |

## ApiFunc

Страница в справочнике: [ApiFunc](api/leaderboard.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Remove` | метод | ≤1.733 | да |
| `Set` | метод | ≤1.733 | да |

## AreaEffectService

Страница в справочнике: [AreaEffectService](api/area-effects.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | 1.805 | нет |
| `Get` | метод | 1.805 | нет |
| `OnEffect` | событие | 1.805 | нет |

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

Страница в справочнике: [BlockArea](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlockId` | поле | ≤1.733 | да |
| `Range` | поле | ≤1.733 | да |

## BotBehavior

Страница в справочнике: [BotBehavior](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BotBehavior` | перечисление | 1.806 (ещё не вышла) | нет |
| `None` | поле | 1.806 (ещё не вышла) | нет |
| `Shooter` | поле | 1.806 (ещё не вышла) | нет |
| `Target` | поле | 1.806 (ещё не вышла) | нет |
| `Zombie` | поле | 1.806 (ещё не вышла) | нет |
| `ZombieKnife` | поле | 1.806 (ещё не вышла) | нет |
| `ZombieShooter` | поле | 1.807 (ещё не вышла) | нет |

## BotBehaviorData

Страница в справочнике: [BotBehaviorData](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Attack` | поле | 1.806 (ещё не вышла) | нет |
| `AttackPause` | поле | 1.806 (ещё не вышла) | нет |
| `Behavior` | поле | 1.806 (ещё не вышла) | нет |
| `Damage` | поле | 1.806 (ещё не вышла) | нет |
| `DealDamage` | поле | 1.806 (ещё не вышла) | нет |
| `Difficulty` | поле | 1.806 (ещё не вышла) | нет |
| `Health` | поле | 1.806 (ещё не вышла) | нет |
| `HearRange` | поле | 1.806 (ещё не вышла) | нет |
| `Move` | поле | 1.806 (ещё не вышла) | нет |
| `SightRange` | поле | 1.806 (ещё не вышла) | нет |
| `Speed` | поле | 1.806 (ещё не вышла) | нет |
| `StrafeWidth` | поле | 1.806 (ещё не вышла) | нет |
| `Team` | поле | 1.806 (ещё не вышла) | нет |
| `WakeOnHit` | поле | 1.806 (ещё не вышла) | нет |
| `WakeOnNoise` | поле | 1.806 (ещё не вышла) | нет |
| `WakeOnSight` | поле | 1.806 (ещё не вышла) | нет |

## BotDuty

Страница в справочнике: [BotDuty](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BotDuty` | перечисление | 1.807 (ещё не вышла) | нет |
| `Guard` | поле | 1.807 (ещё не вышла) | нет |
| `None` | поле | 1.807 (ещё не вышла) | нет |
| `Patrol` | поле | 1.807 (ещё не вышла) | нет |
| `Wander` | поле | 1.807 (ещё не вышла) | нет |

## BotDutyData

Страница в справочнике: [BotDutyData](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Kind` | поле | 1.807 (ещё не вышла) | нет |
| `LoseContactSeconds` | поле | 1.807 (ещё не вышла) | нет |
| `PauseSeconds` | поле | 1.807 (ещё не вышла) | нет |
| `Points` | поле | 1.807 (ещё не вышла) | нет |
| `WalkSpeed` | поле | 1.807 (ещё не вышла) | нет |

## BotMove

Страница в справочнике: [BotMove](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Auto` | поле | 1.806 (ещё не вышла) | нет |
| `BotMove` | перечисление | 1.806 (ещё не вышла) | нет |
| `Jump` | поле | 1.806 (ещё не вышла) | нет |
| `Stand` | поле | 1.806 (ещё не вышла) | нет |
| `Strafe` | поле | 1.806 (ещё не вышла) | нет |

## Bots

Страница в справочнике: [Bots](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Alive` | свойство | ≤1.733 | да |
| `All` | свойство | ≤1.733 | да |
| `Count` | свойство | ≤1.733 | да |
| `CreateBehaviorData` | метод | 1.806 (ещё не вышла) | нет |
| `CreateHuman` | метод | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |
| `MaxBehaviorBots` | свойство | 1.806 (ещё не вышла) | нет |
| `OnBotDeath` | событие | ≤1.733 | да |
| `OnBotRemove` | событие | ≤1.733 | да |
| `OnNewBot` | событие | ≤1.733 | да |
| `PoolSize` | свойство | ≤1.733 | да |
| `SetBehavior` | метод | 1.806 (ещё не вышла) | нет |
| `TrySetDuty` | метод | 1.807 (ещё не вышла) | нет |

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
| `Green` | свойство | 1.805 | нет |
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

Страница в справочнике: [Color](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `a` | поле | ≤1.733 | да |
| `b` | поле | ≤1.733 | да |
| `Color` | конструктор | ≤1.733 | да |
| `FromInt32` | метод | ≤1.733 | да |
| `g` | поле | ≤1.733 | да |
| `r` | поле | ≤1.733 | да |
| `ToInt32` | метод | ≤1.733 | да |

## contextedProperties

Страница в справочнике: [contextedProperties](api/contexted-properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BuildSpeedTypes` | перечисление | ≤1.733 | да |
| `GetContext` | метод | ≤1.733 | да |
| `InventoryTypes` | перечисление | ≤1.733 | да |
| `SeeThroughWallsTypes` | перечисление | 1.800 | нет |
| `SkinTypes` | перечисление | ≤1.733 | да |

## ContextTypes

Страница в справочнике: [ContextTypes](concepts/properties-and-contexts.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | перечисление | ≤1.733 | да |
| `Room` | перечисление | ≤1.733 | да |
| `Team` | перечисление | ≤1.733 | да |

## Damage

Страница в справочнике: [Damage](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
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
| `DisplayName` | поле | ≤1.733 | да |
| `DisplayValueHeader` | конструктор | ≤1.733 | да |
| `ShortDisplayName` | поле | ≤1.733 | да |
| `Value` | поле | ≤1.733 | да |

## FromOfficialMapLists

Страница в справочнике: [FromOfficialMapLists](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Count` | свойство | ≤1.733 | да |
| `ExcludeSameMapList` | свойство | ≤1.733 | да |
| `FromOfficialMapLists` | конструктор | ≤1.733 | да |

## FromSameMapList

Страница в справочнике: [FromSameMapList](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Count` | свойство | ≤1.733 | да |
| `FromSameMapList` | конструктор | ≤1.733 | да |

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
| `ClientApiLevel` | свойство | 1.805 | нет |
| `GameLength` | свойство | ≤1.733 | да |
| `GetBool` | метод | ≤1.733 | да |
| `GetFloat` | метод | ≤1.733 | да |
| `GetInt` | метод | ≤1.733 | да |
| `GetString` | метод | ≤1.733 | да |
| `Parameters` | свойство | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |

## GetInventoryItemParams

Страница в справочнике: [GetInventoryItemParams](api/inventory.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AmmoCount` | поле | ≤1.733 | да |
| `GetItemType` | поле | ≤1.733 | да |
| `Id` | поле | ≤1.733 | да |

## HumanBotSpawnData

Страница в справочнике: [HumanBotSpawnData](api/bots.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `LookAt` | поле | ≤1.733 | да |
| `Position` | поле | ≤1.733 | да |
| `Rotation` | поле | ≤1.733 | да |
| `SkinId` | поле | ≤1.733 | да |
| `WeaponId` | поле | ≤1.733 | да |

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

## IAreaEffect

Страница в справочнике: [IAreaEffect](api/area-effects.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Area` | свойство | 1.805 | нет |
| `DamagePerTick` | свойство | 1.805 | нет |
| `Enable` | свойство | 1.805 | нет |
| `Kill` | свойство | 1.805 | нет |
| `Name` | свойство | 1.805 | нет |
| `OnData` | событие | 1.805 | нет |
| `Owner` | свойство | 1.805 | нет |
| `SlowMul` | свойство | 1.805 | нет |
| `Solid` | свойство | 1.805 | нет |
| `Teams` | свойство | 1.805 | нет |
| `TickSec` | свойство | 1.805 | нет |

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
| `Behavior` | свойство | 1.806 (ещё не вышла) | нет |
| `Destroy` | метод | ≤1.733 | да |
| `Health` | свойство | 1.806 (ещё не вышла) | нет |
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

## IContextedPropertiesContext

Страница в справочнике: [IContextedPropertiesContext](api/contexted-properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BuildSpeed` | свойство | ≤1.733 | да |
| `ChatMaxLength` | свойство | 1.806 (ещё не вышла) | нет |
| `InventoryType` | свойство | ≤1.733 | да |
| `JumpHeightMul` | свойство | 1.805 | нет |
| `MaxHp` | свойство | ≤1.733 | да |
| `MoveSpeedMul` | свойство | 1.805 | нет |
| `PumpLevel` | свойство | 1.805 | нет |
| `SeeThroughWalls` | свойство | 1.800 | нет |
| `SeeThroughWallsArrows` | свойство | 1.800 | нет |
| `SeeThroughWallsDistance` | свойство | 1.800 | нет |
| `SeeThroughWallsEnemyArea` | свойство | 1.805 | нет |
| `SeeThroughWallsOutline` | свойство | 1.800 | нет |
| `SkinType` | свойство | ≤1.733 | да |
| `StartBlocksCount` | свойство | ≤1.733 | да |
| `ZombieLook` | свойство | 1.805 | нет |
| `ZombieSounds` | свойство | 1.805 | нет |

## IContextedProperty

Страница в справочнике: [IContextedProperty](api/contexted-properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `HasValue` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `OnValue` | событие | ≤1.733 | да |
| `Reset` | метод | ≤1.733 | да |
| `ResetUp` | метод | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |

## IDamageContext

Страница в справочнике: [IDamageContext](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DamageIn` | свойство | ≤1.733 | да |
| `DamageOut` | свойство | ≤1.733 | да |
| `FriendlyFire` | свойство | ≤1.733 | да |
| `GranadeTouchExplosion` | свойство | ≤1.733 | да |

## IHitData

Страница в справочнике: [IHitData](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ColliderID` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `Death` | свойство | ≤1.733 | да |
| `IsHeadShot` | свойство | ≤1.733 | да |
| `ShootPoint` | свойство | ≤1.733 | да |
| `WeaponID` | свойство | ≤1.733 | да |

## IInteractable

Страница в справочнике: [IInteractable](api/interact.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Area` | свойство | 1.805 | нет |
| `Enable` | свойство | 1.805 | нет |
| `Hint` | свойство | 1.805 | нет |
| `Name` | свойство | 1.805 | нет |
| `OnUse` | событие | 1.805 | нет |

## IInventoryContext

Страница в справочнике: [IInventoryContext](api/inventory.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Build` | свойство | ≤1.733 | да |
| `BuildInfinity` | свойство | ≤1.733 | да |
| `Explosive` | свойство | ≤1.733 | да |
| `ExplosiveInfinity` | свойство | ≤1.733 | да |
| `Hurt` | метод | 1.805 | нет |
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

## IKillContributionItem

Страница в справочнике: [IKillContributionItem](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Attacker` | свойство | ≤1.733 | да |
| `Damage` | свойство | ≤1.733 | да |
| `Hits` | свойство | ≤1.733 | да |
| `IsKiller` | свойство | ≤1.733 | да |

## IKillReport

Страница в справочнике: [IKillReport](api/damage.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Items` | свойство | ≤1.733 | да |
| `Killer` | свойство | ≤1.733 | да |
| `KillHit` | свойство | ≤1.733 | да |
| `Victim` | свойство | ≤1.733 | да |

## IMapChange

Страница в справочнике: [IMapChange](api/map-editor.md).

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

Страница в справочнике: [IMenuItemsService](main-menu.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CristmasTree` | свойство | ≤1.733 | да |
| `Fireworks` | свойство | ≤1.733 | да |
| `OnCristmassTree` | событие | ≤1.733 | да |
| `OnFireworks` | событие | ≤1.733 | да |
| `OnSkyColor` | событие | ≤1.733 | да |
| `SkyColor` | свойство | ≤1.733 | да |

## Index

Страница в справочнике: [Index](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `CompareTo` | метод | ≤1.733 | да |
| `Index` | конструктор | ≤1.733 | да |
| `ToVector` | метод | ≤1.733 | да |
| `x` | поле | ≤1.733 | да |
| `y` | поле | ≤1.733 | да |
| `z` | поле | ≤1.733 | да |

## IndexRange

Страница в справочнике: [IndexRange](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BlocksCount` | поле | ≤1.733 | да |
| `Center` | поле | ≤1.733 | да |
| `End` | поле | ≤1.733 | да |
| `IndexRange` | конструктор | ≤1.733 | да |
| `IsCorrect` | поле | ≤1.733 | да |
| `Size` | поле | ≤1.733 | да |
| `Start` | поле | ≤1.733 | да |

## Interact

Страница в справочнике: [Interact](api/interact.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Get` | метод | 1.805 | нет |
| `OnUse` | событие | 1.805 | нет |

## Inventory

Страница в справочнике: [Inventory](api/inventory.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `GetInventoryItemParams` | тип | ≤1.733 | да |
| `GetInventoryItemTypes` | перечисление | ≤1.733 | да |

## IPlayerApi

Страница в справочнике: [IPlayerApi](api/players.md).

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

## IPlayerBuildContext

Страница в справочнике: [IPlayerBuildContext](api/build.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `BuildBlockId` | свойство | ≤1.733 | да |

## IPlayerContext

Страница в справочнике: [IPlayerContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |

## IPlayerPropertiesContext

Страница в справочнике: [IPlayerPropertiesContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ClientVersion` | свойство | 1.805 | нет |
| `Deaths` | свойство | ≤1.733 | да |
| `Id` | свойство | ≤1.733 | да |
| `Immortality` | свойство | ≤1.733 | да |
| `Kills` | свойство | ≤1.733 | да |
| `Lvl` | свойство | ≤1.733 | да |
| `OnProperty` | событие | ≤1.733 | да |
| `Scores` | свойство | ≤1.733 | да |
| `Spawns` | свойство | ≤1.733 | да |
| `TesterLvl` | свойство | ≤1.733 | да |

## IPlayerSpawnContext

Страница в справочнике: [IPlayerSpawnContext](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `IsSpawned` | свойство | ≤1.733 | да |
| `OnDespawn` | событие | ≤1.733 | да |
| `OnSpawn` | событие | ≤1.733 | да |
| `Spawn` | метод | ≤1.733 | да |
| `TimeToSpawn` | свойство | ≤1.733 | да |

## IPlayerTimerApi

Страница в справочнике: [IPlayerTimerApi](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |

## IPlayerTimersContext

Страница в справочнике: [IPlayerTimersContext](api/timers.md).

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

## IPopups

Страница в справочнике: [IPopups](api/popups.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `PopUp` | метод | ≤1.733 | да |

## IPropertiesContext

Страница в справочнике: [IPropertiesContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Get` | метод | ≤1.733 | да |
| `GetAllProperties` | метод | ≤1.733 | да |
| `GetProperties` | метод | ≤1.733 | да |
| `GetReadOnly` | метод | ≤1.733 | да |
| `TryGetProperty` | метод | ≤1.733 | да |

## IPropertiesContextedService

Страница в справочнике: [IPropertiesContextedService](api/contexted-properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetProperty` | метод | ≤1.733 | да |

## IProperty

Страница в справочнике: [IProperty](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnValue` | событие | ≤1.733 | да |
| `Value` | свойство | ≤1.733 | да |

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

## IReadOnlyProperty

Страница в справочнике: [IReadOnlyProperty](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Context` | свойство | ≤1.733 | да |
| `Name` | свойство | ≤1.733 | да |
| `ValueType` | свойство | ≤1.733 | да |

## IRoomHandler

Страница в справочнике: [IRoomHandler](main-menu.md).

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

## IRoomPropertiesContext

Страница в справочнике: [IRoomPropertiesContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GameModeName` | свойство | ≤1.733 | да |
| `IsOpen` | свойство | ≤1.733 | да |
| `OnProperty` | событие | ≤1.733 | да |

## IRoomsFilter

Страница в справочнике: [IRoomsFilter](main-menu.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `FilterRoom` | метод | ≤1.733 | да |

## IRoomSpawnContext

Страница в справочнике: [IRoomSpawnContext](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DefaultSpawnArgs` | свойство | ≤1.733 | да |
| `OnDespawn` | событие | ≤1.733 | да |
| `OnSpawn` | событие | ≤1.733 | да |

## IRoomTimersContext

Страница в справочнике: [IRoomTimersContext](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnIsStarted` | событие | ≤1.733 | да |
| `OnRestart` | событие | ≤1.733 | да |
| `OnTimer` | событие | ≤1.733 | да |

## ISpawnContext

Страница в справочнике: [ISpawnContext](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `AutoRespawn` | свойство | 1.805 | нет |
| `CustomSpawnPoints` | свойство | ≤1.733 | да |
| `Despawn` | метод | ≤1.733 | да |
| `Enable` | свойство | ≤1.733 | да |
| `RespawnEnable` | свойство | ≤1.733 | да |
| `RespawnTime` | свойство | ≤1.733 | да |
| `SpawnArgs` | тип | ≤1.733 | да |
| `SpawnPointsGroups` | свойство | ≤1.733 | да |

## ISpawnPointsData

Страница в справочнике: [ISpawnPointsData](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `GetAllSpawnPointsGroups` | метод | ≤1.733 | да |
| `GetGroup` | метод | ≤1.733 | да |

## ISpawnPointsGroup

Страница в справочнике: [ISpawnPointsGroup](api/spawns.md).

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

## ISpawnPointsGroupIndexSet

Страница в справочнике: [ISpawnPointsGroupIndexSet](api/spawns.md).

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

## ITeamApi

Страница в справочнике: [ITeamApi](api/teams.md).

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

## ITeamContext

Страница в справочнике: [ITeamContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## ITeamPropertiesContext

Страница в справочнике: [ITeamPropertiesContext](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnProperty` | событие | ≤1.733 | да |

## ITeamSpawnContext

Страница в справочнике: [ITeamSpawnContext](api/spawns.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `DefaultSpawnArgs` | свойство | ≤1.733 | да |
| `OnDespawn` | событие | ≤1.733 | да |
| `OnSpawn` | событие | ≤1.733 | да |

## ITeamTimerApi

Страница в справочнике: [ITeamTimerApi](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## ITeamTimersContext

Страница в справочнике: [ITeamTimersContext](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Team` | свойство | ≤1.733 | да |

## ITimerApi

Страница в справочнике: [ITimerApi](api/timers.md).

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

## ITimersContext

Страница в справочнике: [ITimersContext](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `All` | свойство | ≤1.733 | да |
| `Get` | метод | ≤1.733 | да |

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

## LeaderBoardPlayerItem

Страница в справочнике: [LeaderBoardPlayerItem](api/leaderboard.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Player` | свойство | ≤1.733 | да |
| `Weight` | поле | 1.805 | нет |

## LeaderBoardTeamItem

Страница в справочнике: [LeaderBoardTeamItem](api/leaderboard.md).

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

Страница в справочнике: [log](api/basic-types.md).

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

Страница в справочнике: [menu](main-menu.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ItemsService` | свойство | ≤1.733 | да |

## msg

Страница в справочнике: [msg](api/basic-types.md).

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

Страница в справочнике: [NewGameData](api/new-game.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapId` | поле | ≤1.733 | да |
| `MapListId` | поле | ≤1.733 | да |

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

Страница в справочнике: [NewGameVoteDTO](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `EndTime` | поле | ≤1.733 | да |
| `Variants` | поле | ≤1.733 | да |

## NewGameVoteStartParameters

Страница в справочнике: [NewGameVoteStartParameters](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Timer` | поле | ≤1.733 | да |
| `Variants` | поле | ≤1.733 | да |

## OnlyUniqueVariants

Страница в справочнике: [OnlyUniqueVariants](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapListUnique` | свойство | ≤1.733 | да |
| `MapUnique` | свойство | ≤1.733 | да |
| `OnlyUniqueVariants` | конструктор | ≤1.733 | да |

## Permissions

Страница в справочнике: [Permissions](api/permissions.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Value` | свойство | ≤1.733 | да |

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
| `MinClientVersion` | свойство | 1.805 | нет |
| `OnPlayerConnected` | событие | ≤1.733 | да |
| `OnPlayerDisconnected` | событие | ≤1.733 | да |

## Properties

Страница в справочнике: [Properties](api/properties.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `OnPlayerProperty` | событие | ≤1.733 | да |
| `OnRoomProperty` | событие | ≤1.733 | да |
| `OnTeamProperty` | событие | ≤1.733 | да |

## Room

Страница в справочнике: [Room](api/room.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Close` | метод | ≤1.733 | да |
| `IsHost` | свойство | 1.805 | нет |
| `IsMasterClient` | свойство | 1.805 | нет |

## room

Страница в справочнике: [room](api/room.md).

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

Страница в справочнике: [RoomConstructor](main-menu.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `OnRoomCreated` | событие | ≤1.733 | да |
| `TryCreateRoom` | метод | ≤1.733 | да |

## RoomMessageData

Страница в справочнике: [RoomMessageData](api/chat.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `NickName` | поле | ≤1.733 | да |
| `Sender` | поле | ≤1.733 | да |
| `TeamId` | поле | ≤1.733 | да |
| `Text` | поле | ≤1.733 | да |

## Rooms

Страница в справочнике: [Rooms](main-menu.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetRoomByNameAsync` | метод | ≤1.733 | да |
| `MakeRequestAsync` | метод | ≤1.733 | да |
| `OnRoomDetailsRequest` | событие | ≤1.733 | да |
| `ShowDetails` | метод | ≤1.733 | да |

## SameVariant

Страница в справочнике: [SameVariant](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `SameVariant` | конструктор | ≤1.733 | да |

## ScoreInfo

Страница в справочнике: [ScoreInfo](api/ui.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Show` | метод | ≤1.733 | да |

## ScoreInformMessage

Страница в справочнике: [ScoreInformMessage](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `IsHeadshot` | поле | ≤1.733 | да |
| `ScoreInformType` | перечисление | ≤1.733 | да |
| `Scores` | поле | ≤1.733 | да |
| `Type` | поле | ≤1.733 | да |
| `WeaponId` | поле | ≤1.733 | да |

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

## TeamPropertyBinding

Страница в справочнике: [TeamPropertyBinding](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Prop` | поле | ≤1.733 | да |
| `Team` | поле | ≤1.733 | да |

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

## Timers

Страница в справочнике: [Timers](api/timers.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `GetContext` | метод | ≤1.733 | да |
| `OnPlayerTimer` | событие | ≤1.733 | да |
| `OnTeamTimer` | событие | ≤1.733 | да |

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

Страница в справочнике: [Variant](api/new-game-vote.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `MapId` | свойство | ≤1.733 | да |
| `MapListId` | свойство | ≤1.733 | да |
| `Variant` | конструктор | ≤1.733 | да |

## Vector2

Страница в справочнике: [Vector2](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `Vector2` | конструктор | ≤1.733 | да |
| `x` | поле | ≤1.733 | да |
| `y` | поле | ≤1.733 | да |

## Vector3

Страница в справочнике: [Vector3](api/basic-types.md).

| Член | Вид | С версии | Есть в 1.740/1.741 |
|---|---|---|---|
| `ToIndex` | метод | ≤1.733 | да |
| `Vector3` | конструктор | ≤1.733 | да |
| `x` | поле | ≤1.733 | да |
| `y` | поле | ≤1.733 | да |
| `z` | поле | ≤1.733 | да |
