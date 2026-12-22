# Damage

Правила урона (кто может бить и получать урон, огонь по своим) и события боя: попадание, смерть, убийство, отчёт об убийстве с помощниками.

| | |
|---|---|
| **Импорт** | `import { Damage } from 'pixel_combats/room';` |
| **Что это** | служба комнаты; контексты комнаты, команды и игрока |
| **Запись** | только у хозяина комнаты, у остальных молча ничего не делает |
| **C#-интерфейс** | [`IDamageService`](../../Api/RoomServer/Services/Damage/IDamageService.cs), [`IHitData`](../../Api/RoomServer/Services/Damage/IHitData.cs) |

## Коротко

- Правила урона — свойства в трёх контекстах: комната `Damage.GetContext()`, команда `team.Damage`, игрок `player.Damage`. Значение берётся с уровня игрока, если не задано — с команды, потом с комнаты.
- События боя приходят на всех устройствах. Счёт, очки и прочие записи всё равно действуют только у хозяина комнаты.
- **`OnKill(killer, victim)` и `OnKillReport(victim, killer, report)` принимают игроков в разном порядке.** Это самая частая ошибка.
- Для очков за убийство с помощниками используйте `OnKillReport`. Для смерти по любой причине — `OnDeath`.
- `OnDamage` устарел, используйте `OnHit`.

## Содержание

- [Служба `Damage`](#служба-damage): [`GetContext()`](#getcontext) · [`GetContext(team)`](#getcontextteam) · [`GetContext(player)`](#getcontextplayer) · [`OnHit`](#onhit) · [`OnDamage`](#ondamage) · [`OnDeath`](#ondeath) · [`OnKill`](#onkill) · [`OnKillReport`](#onkillreport)
- [Контекст урона `IDamageContext`](#контекст-урона-idamagecontext): [`DamageIn`](#damagein) · [`DamageOut`](#damageout) · [`FriendlyFire`](#friendlyfire) · [`GranadeTouchExplosion`](#granadetouchexplosion)
- [Типы данных](#типы-данных): [`IHitData`](#ihitdata) · [`IKillReport`](#ikillreport) · [`IKillContributionItem`](#ikillcontributionitem)
- [Тип `IHitData`](#тип-ihitdata): [`Damage`](#damage-1) · [`WeaponID`](#weaponid) · [`ShootPoint`](#shootpoint) · [`ColliderID`](#colliderid) · [`Death`](#death) · [`IsHeadShot`](#isheadshot)
- [Тип `IKillReport`](#тип-ikillreport): [`Victim`](#victim) · [`Killer`](#killer) · [`KillHit`](#killhit) · [`Items`](#items)
- [Тип `IKillContributionItem`](#тип-ikillcontributionitem): [`Attacker`](#attacker) · [`Damage`](#damage-2) · [`Hits`](#hits) · [`IsKiller`](#iskiller)
- [Примеры](#примеры) · [Подводные камни](#подводные-камни) · [См. также](#см-также)

## Служба `Damage`

### Методы

#### `GetContext()`

```ts
GetContext(): IRoomDamageContext
```

Правила урона в комнате.

**Возвращает:** контекст урона комнаты.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(team)`

```ts
GetContext(team: ITeamApi): ITeamDamageContext
```

Правила урона команды. То же, что `team.Damage`.

| Параметр | Тип | Что это |
|---|---|---|
| `team` | `ITeamApi` | команда |

**Возвращает:** контекст урона команды.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `GetContext(player)`

```ts
GetContext(player: IPlayerApi): IPlayerDamageContext
```

Правила урона игрока. То же, что `player.Damage`.

| Параметр | Тип | Что это |
|---|---|---|
| `player` | `IPlayerApi` | игрок |

**Возвращает:** контекст урона игрока.

**С версии:** ≤1.733 · **Где работает:** у всех

### События

#### `OnHit`

```ts
OnHit.Add((attacker: IPlayerApi | null, victim: IPlayerApi | null, hit: IHitData) => void)
```

Любое попадание по игроку, в том числе по себе. `hit` — [`IHitData`](#ihitdata).

**С версии:** ≤1.733 · **Где работает:** у всех

- `attacker` или `victim` могут быть `null`: игрок уже вышел.
- Приходит в момент попадания, до того как жертва применит урон. Приходит, даже если у жертвы `DamageIn` выключен.

> [!NOTE]
> С 1.800 приходит и на каждое попадание дроби и взрыва; раньше такие попадания событие пропускало.

#### `OnDamage`

```ts
OnDamage.Add((attacker: IPlayerApi | null, victim: IPlayerApi | null, damage: number) => void)
```

Устарело. То же, что `OnHit`, но только число урона.

**С версии:** ≤1.733 · **Где работает:** у всех

> [!NOTE]
> Устарело, используйте [`OnHit`](#onhit).

#### `OnDeath`

```ts
OnDeath.Add((victim: IPlayerApi) => void)
```

Игрок умер по любой причине. Ставит `victim.IsAlive = false`.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `OnKill`

```ts
OnKill.Add((killer: IPlayerApi | null, victim: IPlayerApi | null) => void)
```

Игрок убит. **Сначала убийца, потом жертва.**

**С версии:** ≤1.733 · **Где работает:** у всех

- Самоубийство, падение, убийца вышел — `killer === victim`.
- Оба аргумента могут быть `null`.

> [!WARNING]
> Может прийти и для смерти прошлой жизни, когда игрок уже возродился; `OnDeath` в этом случае не приходит.

#### `OnKillReport`

```ts
OnKillReport.Add((victim: IPlayerApi, killer: IPlayerApi, report: IKillReport) => void)
```

Отчёт об убийстве с помощниками. **Сначала жертва, потом убийца.** `report` — [`IKillReport`](#ikillreport).

**С версии:** ≤1.733 · **Где работает:** у всех

- Приходит вместе с `OnKill`, если жертва ещё в комнате.
- Как и `OnKill`, может прийти для смерти прошлой жизни; тогда в отчёте только убийца.
- До исправления, описанного в [журнале изменений](../../CHANGELOG.md#готовится), попадания из списка могли вызывать `OnHit`, но не учитывались во вкладе в убийство. После исправления они учитываются по тем же правилам, что одиночные попадания.

> [!WARNING]
> Порядок аргументов обратный `OnKill`. Перепутанный порядок даёт очки жертве.

## Контекст урона `IDamageContext`

Один и тот же набор свойств у комнаты, команды и игрока. Все свойства — `IApiProp<bool>`: читайте и пишите `.Value`, сбрасывайте `Reset()`.

### Свойства

#### `DamageIn`

```ts
readonly DamageIn: IApiProp<boolean>
```

Может ли игрок получать урон. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- При `false` урона нет, но `OnHit` всё равно приходит.

#### `DamageOut`

```ts
readonly DamageOut: IApiProp<boolean>
```

Может ли игрок наносить урон. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

#### `FriendlyFire`

```ts
readonly FriendlyFire: IApiProp<boolean>
```

Урон по своей команде. По умолчанию `false`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Работает, только если `true` и у стрелка, и у жертвы. Проще всего задать у комнаты.

#### `GranadeTouchExplosion`

```ts
readonly GranadeTouchExplosion: IApiProp<boolean>
```

Граната взрывается от касания игрока. По умолчанию `true`.

**С версии:** ≤1.733 · **Где работает:** только у хозяина

- Имя пишется с опечаткой: `Granade`.
- От касания союзника граната не взрывается никогда.

## Типы данных

### Данные событий

#### `IHitData`

```ts
{ readonly Damage: number; readonly WeaponID: number; readonly ShootPoint: Vector3; readonly ColliderID: number; readonly Death: boolean; readonly IsHeadShot: boolean }
```

Данные попадания в [`OnHit`](#onhit) и `IKillReport.KillHit`.

| Поле | Тип | Что это |
|---|---|---|
| [`Damage`](#damage-1) | `number` | Урон. |
| [`WeaponID`](#weaponid) | `number` | ID оружия. |
| [`ShootPoint`](#shootpoint) | `Vector3` | Откуда пришёл урон: точка выстрела, удара или лежащей гранаты. |
| [`ColliderID`](#colliderid) | `number` | Часть тела, в которую попали. |
| [`Death`](#death) | `boolean` | Это смертельное попадание. |
| [`IsHeadShot`](#isheadshot) | `boolean` | Попадание в голову. |

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IKillReport`

```ts
{ readonly Victim: IPlayerApi; readonly Killer: IPlayerApi; readonly KillHit: IHitData; readonly Items: IKillContributionItem[] }
```

Отчёт об убийстве в [`OnKillReport`](#onkillreport).

| Поле | Тип | Что это |
|---|---|---|
| [`Victim`](#victim) | `IPlayerApi` | Жертва. |
| [`Killer`](#killer) | `IPlayerApi` | Убийца. При самоубийстве — сама жертва. |
| [`KillHit`](#killhit) | `IHitData` | Убившее попадание. |
| [`Items`](#items) | `IKillContributionItem[]` | Первым идёт убийца, дальше помощники по убыванию урона. |

**С версии:** ≤1.733 · **Где работает:** у всех

Кто попадает в помощники:

- игрок, который за последние 10 секунд до смерти нанёс жертве не меньше 10% её `MaxHp`;
- помощников не больше трёх;
- попадания дроби и взрывов, пришедшие одной пачкой, в помощь пока не засчитываются.

#### `IKillContributionItem`

```ts
{ readonly Attacker: IPlayerApi; readonly Damage: number; readonly Hits: number; readonly IsKiller: boolean }
```

Вклад одного игрока в убийство: элемент `IKillReport.Items`.

| Поле | Тип | Что это |
|---|---|---|
| [`Attacker`](#attacker) | `IPlayerApi` | Кто наносил урон. |
| [`Damage`](#damage-2) | `number` | Засчитанный урон. |
| [`Hits`](#hits) | `number` | Число засчитанных попаданий. |
| [`IsKiller`](#iskiller) | `boolean` | Это убийца. |

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `IHitData`

Поля [`IHitData`](#ihitdata): данные попадания в `OnHit` и [`KillHit`](#killhit).

### Свойства

#### `Damage`

```ts
readonly Damage: number
```

Нанесённый урон.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `WeaponID`

```ts
readonly WeaponID: number
```

ID оружия, которым нанесли урон.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ShootPoint`

```ts
readonly ShootPoint: Vector3
```

Точка, откуда пришёл урон: откуда стреляли, где ударили ножом или где лежала граната.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `ColliderID`

```ts
readonly ColliderID: number
```

ID коллайдера аватара, в который попали: часть тела.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Death`

```ts
readonly Death: boolean
```

`true`, если это смертельное попадание.

**С версии:** ≤1.733 · **Где работает:** у всех

- Саму смерть берите из [`OnDeath`](#ondeath): `OnHit` приходит до того, как жертва применит урон.

#### `IsHeadShot`

```ts
readonly IsHeadShot: boolean
```

`true`, если попали в голову.

**С версии:** ≤1.733 · **Где работает:** у всех

## Тип `IKillReport`

Поля [`IKillReport`](#ikillreport): отчёт об убийстве в [`OnKillReport`](#onkillreport).

### Свойства

#### `Victim`

```ts
readonly Victim: IPlayerApi
```

Жертва.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Killer`

```ts
readonly Killer: IPlayerApi
```

Кто убил. При самоубийстве — сама жертва (`Victim`).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `KillHit`

```ts
readonly KillHit: IHitData
```

Убившее попадание, см. [`IHitData`](#тип-ihitdata).

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Items`

```ts
readonly Items: IKillContributionItem[]
```

Вклад каждого причастного: первым идёт убийца, дальше помощники по убыванию урона. Элемент — [`IKillContributionItem`](#тип-ikillcontributionitem).

**С версии:** ≤1.733 · **Где работает:** у всех

- Кто попадает в помощники — см. [`IKillReport`](#ikillreport).

## Тип `IKillContributionItem`

Поля [`IKillContributionItem`](#ikillcontributionitem): вклад одного игрока, элемент [`Items`](#items).

### Свойства

#### `Attacker`

```ts
readonly Attacker: IPlayerApi
```

Кто наносил урон.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Damage`

```ts
readonly Damage: number
```

Урон этого игрока, засчитанный в помощь.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `Hits`

```ts
readonly Hits: number
```

Число попаданий этого игрока, засчитанных в помощь.

**С версии:** ≤1.733 · **Где работает:** у всех

#### `IsKiller`

```ts
readonly IsKiller: boolean
```

`true`, если это убийца, нанёсший последний удар.

**С версии:** ≤1.733 · **Где работает:** у всех

## Примеры

```js
// огонь по своим, наблюдатели без урона, очки с помощниками, смерти и хедшоты
import { Damage, Teams } from 'pixel_combats/room';

// огонь по своим во всей комнате
Damage.GetContext().FriendlyFire.Value = true;

// команда наблюдателей не получает и не наносит урон
const spectators = Teams.Get('Spectators');
spectators.Damage.DamageIn.Value = false;
spectators.Damage.DamageOut.Value = false;

// очки: убийца +100, помощник +30. Внимание на порядок аргументов!
Damage.OnKillReport.Add(function (victim, killer, report) {
    if (!victim || !killer || killer === victim) return;
    for (const item of report.Items) {
        if (!item.Attacker) continue;
        item.Attacker.Properties.Scores.Value += item.IsKiller ? 100 : 30;
    }
});

// смерть по любой причине
Damage.OnDeath.Add(function (victim) {
    victim.Properties.Deaths.Value += 1;
});

// хедшоты
Damage.OnHit.Add(function (attacker, victim, hit) {
    if (attacker && hit.IsHeadShot && hit.Death) {
        attacker.Properties.Get('Headshots').Value += 1;
    }
});
```

## Подводные камни

- Перепутанный порядок аргументов `OnKill` / `OnKillReport` даёт очки жертве. Называйте параметры явно: `(killer, victim)` и `(victim, killer, report)`.
- `OnKill` может прийти, когда игрок уже возродился (запоздалое убийство прошлой жизни). Смерти считайте в `OnDeath`, убийства — в `OnKill` или `OnKillReport`.
- В `OnKill` и `OnKillReport` убийца равен жертве при самоубийстве и падении. Не давайте за это очки.
- `OnHit` приходит в момент попадания, до того как жертва применит урон. Смертельность берите из `hit.Death`, а саму смерть — из `OnDeath`.
- Помощники считаются по часам каждого устройства. Отчёт у разных игроков может немного отличаться; очки начисляет хозяин, поэтому это не страшно.
- Неуязвимость отдельного игрока — `player.Properties.Immortality`, см. [Properties](properties.md). Максимум здоровья — `MaxHp`, см. [contextedProperties](contexted-properties.md). Лечение — `Inventory.RestoreHealth`, см. [Inventory](inventory.md).
- Множителей урона, отбрасывания и замедления от попаданий в API нет.

## См. также

- [Players](players.md), [Properties](properties.md), [contextedProperties](contexted-properties.md), [Inventory](inventory.md), [Spawns](spawns.md)
- [Таблица версий](../version-table.md), [Известные ошибки](../known-issues.md)
