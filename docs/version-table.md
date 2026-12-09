# Таблица версий: член API → версия клиента

<!-- Файл создан скриптом tools/gen_version_table.py из tools/api-members.json. Не правьте руками: правьте данные и запустите скрипт заново. -->

Здесь видно, с какой версии клиента Pixel Combats работает каждый член API режимов
и есть ли он у игроков на старых версиях 1.740/1.741.

- `≤1.733` — член был в клиенте до выпуска 1.733. Его можно использовать без проверок.
- Версия выше 1.741 — член новый. Проверяйте его наличие в коде режима и поднимайте
  `StartClientVersion`. Как это делать, смотрите в [совместимости](concepts/compatibility.md).
- `StartClientVersion` в `gamemode.json` — число после точки: для 1.800 это `800`.
- Версия 1.802 на момент составления таблицы ещё не вышла в магазине.

Всего строк: 391. Новых (нет в 1.740/1.741): 6.

| Член | Служба | С версии клиента | Есть в 1.740/1.741 |
|---|---|---|---|
| `AnalyticsParameter` | Analytics | ≤1.733 | да |
| `LogEvent` | Analytics | ≤1.733 | да |
| `Add/Remove` | ApiEvent | ≤1.733 | да |
| `Set/Remove` | ApiFunc | ≤1.733 | да |
| `All` | AreaPlayerTriggerService | ≤1.733 | да |
| `Get` | AreaPlayerTriggerService | ≤1.733 | да |
| `GetEnumerator` | AreaPlayerTriggerService | ≤1.733 | да |
| `OnTrigger` | AreaPlayerTriggerService | ≤1.733 | да |
| `All` | AreaService | ≤1.733 | да |
| `Get` | AreaService | ≤1.733 | да |
| `GetByTag` | AreaService | ≤1.733 | да |
| `GetEnumerator` | AreaService | ≤1.733 | да |
| `OnArea` | AreaService | ≤1.733 | да |
| `GetContext` | AreaViewService | ≤1.733 | да |
| `Log/Msg` | basic | ≤1.733 | да |
| `Alive` | Bots | ≤1.733 | да |
| `All` | Bots | ≤1.733 | да |
| `Count` | Bots | ≤1.733 | да |
| `CreateHuman` | Bots | ≤1.733 | да |
| `Get` | Bots | ≤1.733 | да |
| `OnBotDeath` | Bots | ≤1.733 | да |
| `OnBotRemove` | Bots | ≤1.733 | да |
| `OnNewBot` | Bots | ≤1.733 | да |
| `PoolSize` | Bots | ≤1.733 | да |
| `BlockRoot` | BreackGraph | ≤1.733 | да |
| `BreackAll` | BreackGraph | ≤1.733 | да |
| `Damage` | BreackGraph | ≤1.733 | да |
| `OnlyPlayerBlocksDmg` | BreackGraph | ≤1.733 | да |
| `OnOptions` | BreackGraph | ≤1.733 | да |
| `PlayerBlockBoost` | BreackGraph | ≤1.733 | да |
| `PlayerBlockDmg` | BreackGraph | ≤1.733 | да |
| `WeakBlocks` | BreackGraph | ≤1.733 | да |
| `GetContext` | Build | ≤1.733 | да |
| `All` | BuildBlocksSet | ≤1.733 | да |
| `AllClear` | BuildBlocksSet | ≤1.733 | да |
| `Blue` | BuildBlocksSet | ≤1.733 | да |
| `Get` | BuildBlocksSet | ≤1.733 | да |
| `NullSet` | BuildBlocksSet | ≤1.733 | да |
| `Red` | BuildBlocksSet | ≤1.733 | да |
| `GetAllMessages` | Chat | ≤1.733 | да |
| `OnMessage` | Chat | ≤1.733 | да |
| `RoomMessageData` | Chat | ≤1.733 | да |
| `BuildSpeed` | contextedProperties | ≤1.733 | да |
| `GetContext()/(team)/(player)` | contextedProperties | ≤1.733 | да |
| `InventoryType` | contextedProperties | ≤1.733 | да |
| `MaxHp` | contextedProperties | ≤1.733 | да |
| `SeeThroughWalls` | contextedProperties | 1.800 | нет |
| `SeeThroughWallsArrows` | contextedProperties | 1.800 | нет |
| `SeeThroughWallsDistance` | contextedProperties | 1.800 | нет |
| `SeeThroughWallsOutline` | contextedProperties | 1.800 | нет |
| `SkinType` | contextedProperties | ≤1.733 | да |
| `StartBlocksCount` | contextedProperties | ≤1.733 | да |
| `Room/Team/Player` | ContextTypes | ≤1.733 | да |
| `DamageIn` | Damage | ≤1.733 | да |
| `DamageOut` | Damage | ≤1.733 | да |
| `FriendlyFire` | Damage | ≤1.733 | да |
| `GetContext()/(team)/(player)` | Damage | ≤1.733 | да |
| `GranadeTouchExplosion` | Damage | ≤1.733 | да |
| `IHitData` | Damage | ≤1.733 | да |
| `IKillReport / IKillContributionItem` | Damage | ≤1.733 | да |
| `OnDamage` | Damage | ≤1.733 | да |
| `OnDeath` | Damage | ≤1.733 | да |
| `OnHit` | Damage | ≤1.733 | да |
| `OnKill` | Damage | ≤1.733 | да |
| `OnKillReport` | Damage | ≤1.733 | да |
| `ctor/Value/DisplayName/ShortDisplayName` | DisplayValueHeader | ≤1.733 | да |
| `GameOver(player)` | Game | ≤1.733 | да |
| `GameOver(playersLeaderBoard)` | Game | ≤1.733 | да |
| `GameOver(team)` | Game | ≤1.733 | да |
| `GameOver(teamsLeaderBoard)` | Game | ≤1.733 | да |
| `IsGameOver` | Game | ≤1.733 | да |
| `OnGameOver` | Game | ≤1.733 | да |
| `OnPlayersWin` | Game | ≤1.733 | да |
| `OnTeamsWin` | Game | ≤1.733 | да |
| `RestartGame` | Game | ≤1.733 | да |
| `Parameters` | GameMode | ≤1.733 | да |
| `Parameters.GetInt/GetFloat/GetBool/GetString/GameLength` | GameMode | ≤1.733 | да |
| `Value` | GameMode | ≤1.733 | да |
| `Position/Rotation/WeaponId/SkinId=11/LookAt?` | HumanBotSpawnData | ≤1.733 | да |
| `AddListener/RemoveListener` | IApiProp | ≤1.733 | да |
| `AddListener/RemoveListener/OnValue` | IApiProp | ≤1.733 | да |
| `IsChanged` | IApiProp | ≤1.733 | да |
| `IsChanged/Reset/ValueType` | IApiProp | ≤1.733 | да |
| `Reset` | IApiProp | ≤1.733 | да |
| `Value` | IApiProp | ≤1.733 | да |
| `ValueType` | IApiProp | ≤1.733 | да |
| `Contains` | IArea | ≤1.733 | да |
| `IsEmpty` | IArea | ≤1.733 | да |
| `Name` | IArea | ≤1.733 | да |
| `OnData` | IArea | ≤1.733 | да |
| `OnEmpty` | IArea | ≤1.733 | да |
| `Ranges` | IArea | ≤1.733 | да |
| `Tags` | IArea | ≤1.733 | да |
| `Area` | IAreaView | ≤1.733 | да |
| `Color` | IAreaView | ≤1.733 | да |
| `Enable` | IAreaView | ≤1.733 | да |
| `GetAreas` | IAreaView | ≤1.733 | да |
| `Name` | IAreaView | ≤1.733 | да |
| `OnArea` | IAreaView | ≤1.733 | да |
| `OnData` | IAreaView | ≤1.733 | да |
| `Reset` | IAreaView | ≤1.733 | да |
| `Tags` | IAreaView | ≤1.733 | да |
| `All` | IAreaViewContext | ≤1.733 | да |
| `Get` | IAreaViewContext | ≤1.733 | да |
| `OnView` | IAreaViewContext | ≤1.733 | да |
| `(весь интерфейс)` | IBlockEditData | ≤1.733 | да |
| `Contains` | IBlocksSet | ≤1.733 | да |
| `Count` | IBlocksSet | ≤1.733 | да |
| `GetByIndex` | IBlocksSet | ≤1.733 | да |
| `Id` | IBlocksSet | ≤1.733 | да |
| `Alive` | IBot | ≤1.733 | да |
| `Attack` | IBot | ≤1.733 | да |
| `Destroy` | IBot | ≤1.733 | да |
| `Id` | IBot | ≤1.733 | да |
| `LookAt` | IBot | ≤1.733 | да |
| `LookDirection` | IBot | ≤1.733 | да |
| `Position` | IBot | ≤1.733 | да |
| `Rotation` | IBot | ≤1.733 | да |
| `SetPositionAndDirection` | IBot | ≤1.733 | да |
| `SkinId` | IBot | ≤1.733 | да |
| `WeaponId` | IBot | ≤1.733 | да |
| `Bot, Player` | IBotDeathData | ≤1.733 | да |
| `BalkLen` | IBuildContext | ≤1.733 | да |
| `BalkLenChange` | IBuildContext | ≤1.733 | да |
| `BlocksSet` | IBuildContext | ≤1.733 | да |
| `BuildBlockId` | IBuildContext | ≤1.733 | да |
| `BuildModeEnable` | IBuildContext | ≤1.733 | да |
| `BuildRangeEnable` | IBuildContext | ≤1.733 | да |
| `ChangeCameraPointsEnable` | IBuildContext | ≤1.733 | да |
| `ChangeMapAuthorsEnable` | IBuildContext | ≤1.733 | да |
| `ChangeSpawnsEnable` | IBuildContext | ≤1.733 | да |
| `CollapseChangeEnable` | IBuildContext | ≤1.733 | да |
| `FillQuad` | IBuildContext | ≤1.733 | да |
| `FloodFill` | IBuildContext | ≤1.733 | да |
| `FlyEnable` | IBuildContext | ≤1.733 | да |
| `GenMapEnable` | IBuildContext | ≤1.733 | да |
| `LoadMapEnable` | IBuildContext | ≤1.733 | да |
| `Pipette` | IBuildContext | ≤1.733 | да |
| `QuadChangeEnable` | IBuildContext | ≤1.733 | да |
| `RemoveQuad` | IBuildContext | ≤1.733 | да |
| `RenameMapEnable` | IBuildContext | ≤1.733 | да |
| `SetSkyEnable` | IBuildContext | ≤1.733 | да |
| `MapChange` | IMapChangeDetails | ≤1.733 | да |
| `OldMapData` | IMapChangeDetails | ≤1.733 | да |
| `Player` | IMapChangeDetails | ≤1.733 | да |
| `IPlayerContext.Player / ITeamContext.Team` | Interfaces | ≤1.733 | да |
| `Build` | Inventory | ≤1.733 | да |
| `BuildInfinity` | Inventory | ≤1.733 | да |
| `Explosive` | Inventory | ≤1.733 | да |
| `ExplosiveInfinity` | Inventory | ≤1.733 | да |
| `GetContext()/(team)/(player)` | Inventory | ≤1.733 | да |
| `GetInventoryItemParams (type)` | Inventory | ≤1.733 | да |
| `Main` | Inventory | ≤1.733 | да |
| `MainInfinity` | Inventory | ≤1.733 | да |
| `Melee` | Inventory | ≤1.733 | да |
| `Restore` | Inventory | ≤1.733 | да |
| `RestoreHealth` | Inventory | 1.800 | нет |
| `RestoreMagazine` | Inventory | ≤1.733 | да |
| `Secondary` | Inventory | ≤1.733 | да |
| `SecondaryInfinity` | Inventory | ≤1.733 | да |
| `SelectSlot` | Inventory | 1.742 | нет |
| `TrySetFirstItem` | Inventory | ≤1.733 | да |
| `Area` | IPlayerTrigger | ≤1.733 | да |
| `Contains` | IPlayerTrigger | ≤1.733 | да |
| `Count` | IPlayerTrigger | ≤1.733 | да |
| `Enable` | IPlayerTrigger | ≤1.733 | да |
| `GetAreas` | IPlayerTrigger | ≤1.733 | да |
| `GetPlayers` | IPlayerTrigger | ≤1.733 | да |
| `Name` | IPlayerTrigger | ≤1.733 | да |
| `OnArea` | IPlayerTrigger | ≤1.733 | да |
| `OnData` | IPlayerTrigger | ≤1.733 | да |
| `OnEnter` | IPlayerTrigger | ≤1.733 | да |
| `OnExit` | IPlayerTrigger | ≤1.733 | да |
| `Tags` | IPlayerTrigger | ≤1.733 | да |
| `Add` | IRangesSet | ≤1.733 | да |
| `All` | IRangesSet | ≤1.733 | да |
| `Area` | IRangesSet | ≤1.733 | да |
| `Clear` | IRangesSet | ≤1.733 | да |
| `Contains` | IRangesSet | ≤1.733 | да |
| `Count` | IRangesSet | ≤1.733 | да |
| `GetAveragePosition` | IRangesSet | ≤1.733 | да |
| `Remove` | IRangesSet | ≤1.733 | да |
| `OnValue` | IReadOnlyApiProp | ≤1.733 | да |
| `Add` | ITagsSet | ≤1.733 | да |
| `All` | ITagsSet | ≤1.733 | да |
| `Clear` | ITagsSet | ≤1.733 | да |
| `Contains` | ITagsSet | ≤1.733 | да |
| `Count` | ITagsSet | ≤1.733 | да |
| `Remove` | ITagsSet | ≤1.733 | да |
| `*.Reset()` | IUIContext | ≤1.733 | да |
| `Hint` | IUIContext | ≤1.733 | да |
| `MainTimerId` | IUIContext | ≤1.733 | да |
| `QuadsCount` | IUIContext | ≤1.733 | да |
| `TeamProp1` | IUIContext | ≤1.733 | да |
| `TeamProp2` | IUIContext | ≤1.733 | да |
| `Compare(x,y)` | LeaderBoard | ≤1.733 | да |
| `GetPlayers()` | LeaderBoard | ≤1.733 | да |
| `GetPlayers(team)` | LeaderBoard | ≤1.733 | да |
| `GetTeams()` | LeaderBoard | ≤1.733 | да |
| `PlayerLeaderBoardValues` | LeaderBoard | ≤1.733 | да |
| `PlayersWeightGetter` | LeaderBoard | ≤1.733 | да |
| `TeamLeaderBoardValue` | LeaderBoard | ≤1.733 | да |
| `TeamWeightGetter` | LeaderBoard | ≤1.733 | да |
| `CurrentLanguage` | Localization | ≤1.733 | да |
| `T` | Localization | ≤1.733 | да |
| `LoadRandomMap` | Map | ≤1.733 | да |
| `MapId` | Map | ≤1.733 | да |
| `MapListId` | Map | ≤1.733 | да |
| `MapMeta` | Map | ≤1.733 | да |
| `OnLoad` | Map | ≤1.733 | да |
| `Rotation` | Map | ≤1.733 | да |
| `GetBlockAreas` | MapEditor | ≤1.733 | да |
| `GetBlockId(Index index)` | MapEditor | ≤1.733 | да |
| `GetBlockId(int x,int y,int z)` | MapEditor | ≤1.733 | да |
| `OnMapEdited` | MapEditor | ≤1.733 | да |
| `SetBlock(IArea area,ushort blockId)` | MapEditor | ≤1.733 | да |
| `SetBlock(Index index,ushort blockId)` | MapEditor | ≤1.733 | да |
| `SetBlock(IndexRange range,ushort blockId)` | MapEditor | ≤1.733 | да |
| `SetBlock(int x,int y,int z,ushort blockId)` | MapEditor | ≤1.733 | да |
| `SetBlockArea` | MapEditor | ≤1.733 | да |
| `SetBlockRange` | MapEditor | ≤1.733 | да |
| `NewGameData` | NewGame | ≤1.733 | да |
| `RestartGame()` | NewGame | ≤1.733 | да |
| `RestartGame(data)` | NewGame | ≤1.733 | да |
| `Data` | NewGameVote | ≤1.733 | да |
| `FromOfficialMapLists` | NewGameVote | ≤1.733 | да |
| `FromSameMapList` | NewGameVote | ≤1.733 | да |
| `IsActive` | NewGameVote | ≤1.733 | да |
| `LapsedTime` | NewGameVote | ≤1.733 | да |
| `NewGameVoteStartParameters` | NewGameVote | ≤1.733 | да |
| `OnData` | NewGameVote | ≤1.733 | да |
| `OnlyUniqueVariants` | NewGameVote | ≤1.733 | да |
| `OnResult` | NewGameVote | ≤1.733 | да |
| `OnVote` | NewGameVote | ≤1.733 | да |
| `Result` | NewGameVote | ≤1.733 | да |
| `SameVariant` | NewGameVote | ≤1.733 | да |
| `Start(arg)` | NewGameVote | ≤1.733 | да |
| `Start(arg, extraVariantsCount)` | NewGameVote | ≤1.733 | да |
| `Start(requests, timer)` | NewGameVote | ≤1.733 | да |
| `Variant` | NewGameVote | ≤1.733 | да |
| `Votes` | NewGameVote | ≤1.733 | да |
| `Value` | Permissions | ≤1.733 | да |
| `Build` | Player | ≤1.733 | да |
| `ContextedProperties` | Player | ≤1.733 | да |
| `Damage` | Player | ≤1.733 | да |
| `Id` | Player | ≤1.733 | да |
| `IdInRoom` | Player | ≤1.733 | да |
| `Inventory` | Player | ≤1.733 | да |
| `IsAlive` | Player | ≤1.733 | да |
| `IsOnline` | Player | ≤1.733 | да |
| `NickName` | Player | ≤1.733 | да |
| `OnIsAlive` | Player | ≤1.733 | да |
| `OnIsOnline` | Player | ≤1.733 | да |
| `OnNickName` | Player | ≤1.733 | да |
| `OnTeam` | Player | ≤1.733 | да |
| `PopUp` | Player | ≤1.733 | да |
| `Position` | Player | ≤1.733 | да |
| `PositionIndex` | Player | ≤1.733 | да |
| `Properties` | Player | ≤1.733 | да |
| `Rotation` | Player | ≤1.733 | да |
| `SetPositionAndRotation` | Player | ≤1.733 | да |
| `Spawns` | Player | ≤1.733 | да |
| `Team` | Player | ≤1.733 | да |
| `Timers` | Player | ≤1.733 | да |
| `Ui` | Player | ≤1.733 | да |
| `All` | Players | ≤1.733 | да |
| `Count` | Players | ≤1.733 | да |
| `Get` | Players | ≤1.733 | да |
| `GetByRoomId` | Players | ≤1.733 | да |
| `GetEnumerator (for-of)` | Players | ≤1.733 | да |
| `MaxCount` | Players | ≤1.733 | да |
| `OnPlayerConnected` | Players | ≤1.733 | да |
| `OnPlayerDisconnected` | Players | ≤1.733 | да |
| `player.PopUp` | Popups | ≤1.733 | да |
| `room.PopUp` | Popups | ≤1.733 | да |
| `room.PopupsEnable` | Popups | ≤1.733 | да |
| `team.PopUp` | Popups | ≤1.733 | да |
| `GetContext()/(team)/(player)` | Properties | ≤1.733 | да |
| `OnPlayerProperty` | Properties | ≤1.733 | да |
| `OnRoomProperty` | Properties | ≤1.733 | да |
| `OnTeamProperty` | Properties | ≤1.733 | да |
| `Get` | Properties.Context | ≤1.733 | да |
| `GetAllProperties/GetProperties` | Properties.Context | ≤1.733 | да |
| `GetReadOnly` | Properties.Context | ≤1.733 | да |
| `TryGetProperty` | Properties.Context | ≤1.733 | да |
| `Id/Lvl/TesterLvl` | Properties.Player | ≤1.733 | да |
| `Immortality` | Properties.Player | ≤1.733 | да |
| `Kills/Deaths/Spawns/Scores` | Properties.Player | ≤1.733 | да |
| `Name/Context/ValueType` | Properties.Property | ≤1.733 | да |
| `OnValue` | Properties.Property | ≤1.733 | да |
| `Value` | Properties.Property | ≤1.733 | да |
| `GameModeName` | Properties.Room | ≤1.733 | да |
| `IsOpen` | Properties.Room | ≤1.733 | да |
| `OnProperty` | Properties.Room/Team/Player | ≤1.733 | да |
| `GetProperty x3 / Value / HasValue / Reset / ResetUp / OnValue` | PropertiesContexted (internal, нет ScriptObject) | ≤1.733 | да |
| `Close` | Room | ≤1.733 | да |
| `PopUp` | room | ≤1.733 | да |
| `PopupsEnable` | room | ≤1.733 | да |
| `Properties/Players/Teams/Timers/Spawns/Inventory/TeamsBalancer/Game/LeaderBoard/Ui` | room | ≤1.733 | да |
| `Show` | ScoreInfo | ≤1.733 | да |
| `Type/WeaponId/Scores/IsHeadshot` | ScoreInformMessage | ≤1.733 | да |
| `CustomSpawnPoints` | SpawnContext | ≤1.733 | да |
| `DefaultSpawnArgs` | SpawnContext | ≤1.733 | да |
| `Despawn` | SpawnContext | ≤1.733 | да |
| `Enable` | SpawnContext | ≤1.733 | да |
| `IsSpawned (player)` | SpawnContext | ≤1.733 | да |
| `OnSpawn/OnDespawn (room/team/player ctx)` | SpawnContext | ≤1.733 | да |
| `RespawnEnable` | SpawnContext | ≤1.733 | да |
| `RespawnTime` | SpawnContext | ≤1.733 | да |
| `Spawn` | SpawnContext | ≤1.733 | да |
| `SpawnArgs (struct)` | SpawnContext | ≤1.733 | да |
| `SpawnPointsGroups` | SpawnContext | ≤1.733 | да |
| `TimeToSpawn (player)` | SpawnContext | ≤1.733 | да |
| `DefaultNoTeam/Red/BlueTeamSpawnPointsGroupId` | Spawns | ≤1.733 | да |
| `GetContext()/(team)/(player)` | Spawns | ≤1.733 | да |
| `GetSpawnRotation` | Spawns | ≤1.733 | да |
| `OnDespawn (service)` | Spawns | ≤1.733 | да |
| `OnSpawn (service)` | Spawns | ≤1.733 | да |
| `SpawnPoints` | Spawns | ≤1.733 | да |
| `All / GetAllSpawnPointsGroups` | Spawns.SpawnPointsData | ≤1.733 | да |
| `GetGroup` | Spawns.SpawnPointsData | ≤1.733 | да |
| `Add/Remove/Clear` | Spawns.SpawnPointsGroup | ≤1.733 | да |
| `GetRandomSpawnpoint` | Spawns.SpawnPointsGroup | ≤1.733 | да |
| `Id/Count/All` | Spawns.SpawnPointsGroup | ≤1.733 | да |
| `OnAdd/OnRemove` | Spawns.SpawnPointsGroup | ≤1.733 | да |
| `Add/Remove/Clear/Contains/Random/Count/All` | Spawns.SpawnPointsGroupIndexSet | ≤1.733 | да |
| `OnAdd/OnRemove` | Spawns.SpawnPointsGroupIndexSet | ≤1.733 | да |
| `Add` | Team | ≤1.733 | да |
| `Clear` | Team | ≤1.733 | да |
| `Color` | Team | ≤1.733 | да |
| `Contains` | Team | ≤1.733 | да |
| `Count` | Team | ≤1.733 | да |
| `GetAlivePlayersCount` | Team | ≤1.733 | да |
| `Id` | Team | ≤1.733 | да |
| `IsActive` | Team | ≤1.733 | да |
| `Name` | Team | ≤1.733 | да |
| `OnAddPlayer` | Team | ≤1.733 | да |
| `OnRemove` | Team | ≤1.733 | да |
| `Players` | Team | ≤1.733 | да |
| `PopUp` | Team | ≤1.733 | да |
| `Properties/Spawns/Inventory/Timers/Build/Damage/Ui/ContextedProperties` | Team | ≤1.733 | да |
| `Remove` | Team | ≤1.733 | да |
| `Team/Prop` | TeamPropertyBinding | ≤1.733 | да |
| `Add` | Teams | ≤1.733 | да |
| `All` | Teams | ≤1.733 | да |
| `Contains` | Teams | ≤1.733 | да |
| `Get` | Teams | ≤1.733 | да |
| `OnAddTeam` | Teams | ≤1.733 | да |
| `OnPlayerChangeTeam` | Teams | ≤1.733 | да |
| `OnRemoveTeam` | Teams | ≤1.733 | да |
| `OnRequestJoinTeam` | Teams | ≤1.733 | да |
| `TeamsCount` | Teams | ≤1.733 | да |
| `TryGetTeam` | Teams | ≤1.733 | да |
| `BalanceTeams` | TeamsBalancer | ≤1.733 | да |
| `IsAutoBalance` | TeamsBalancer | ≤1.733 | да |
| `MaxPlayerDifference` | TeamsBalancer | ≤1.733 | да |
| `OnBalanceTeams` | TeamsBalancer | ≤1.733 | да |
| `OnIsAutoBalance` | TeamsBalancer | ≤1.733 | да |
| `OnMaxPlayerDifference` | TeamsBalancer | ≤1.733 | да |
| `Id` | Timer | ≤1.733 | да |
| `Interval` | Timer | ≤1.733 | да |
| `IsLoop` | Timer | ≤1.733 | да |
| `IsStarted` | Timer | ≤1.733 | да |
| `LapsedTime` | Timer | ≤1.733 | да |
| `OnIsStarted` | Timer | ≤1.733 | да |
| `OnRestart` | Timer | ≤1.733 | да |
| `OnTimer` | Timer | ≤1.733 | да |
| `Player / Team` | Timer | ≤1.733 | да |
| `Restart` | Timer | ≤1.733 | да |
| `RestartLoop` | Timer | ≤1.733 | да |
| `Stop` | Timer | ≤1.733 | да |
| `GetContext` | Timers | ≤1.733 | да |
| `GetContext(player)` | Timers | ≤1.733 | да |
| `GetContext(team)` | Timers | ≤1.733 | да |
| `OnPlayerTimer` | Timers | ≤1.733 | да |
| `OnTeamTimer` | Timers | ≤1.733 | да |
| `All` | TimersContext | ≤1.733 | да |
| `Get` | TimersContext | ≤1.733 | да |
| `OnIsStarted` | TimersContext | ≤1.733 | да |
| `OnRestart` | TimersContext | ≤1.733 | да |
| `OnTimer` | TimersContext | ≤1.733 | да |
| `Player / Team` | TimersContext | ≤1.733 | да |
| `GetContext()` | Ui | ≤1.733 | да |
| `GetContext(player)` | Ui | ≤1.733 | да |
| `GetContext(team)` | Ui | ≤1.733 | да |
| `ScoresTopViewEnable` | Ui | ≤1.733 | да |
| `IsValid` | Validate | ≤1.733 | да |
| `Message` | Validate | ≤1.733 | да |
| `OnValid` | Validate | ≤1.733 | да |
| `ReportInvalid` | Validate | ≤1.733 | да |
| `ReportValid` | Validate | ≤1.733 | да |
