# Damage

Правила урона (кто может бить и получать урон, огонь по своим) и события боя: попадание, смерть, убийство, отчёт об убийстве с помощниками. Импорт: `import { Damage } from 'pixel_combats/room';`

## Коротко
- Правила урона — свойства в трёх контекстах: комната `Damage.GetContext()`, команда `team.Damage`, игрок `player.Damage`. Значение берётся с уровня игрока, если не задано — с команды, потом с комнаты.
- События боя приходят на всех устройствах. Счёт, очки и прочие записи всё равно действуют только у хозяина комнаты.
- **`OnKill(killer, victim)` и `OnKillReport(victim, killer, report)` принимают игроков в разном порядке.** Это самая частая ошибка.
- Для очков за убийство с помощниками используйте `OnKillReport`. Для смерти по любой причине — `OnDeath`.
- `OnDamage` устарел, используйте `OnHit`.

## Члены

### Служба `Damage`
| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `GetContext()` | метод → контекст комнаты | Правила урона в комнате. | ≤1.733 | |
| `GetContext(team)` | метод → контекст команды | То же, что `team.Damage`. | ≤1.733 | |
| `GetContext(player)` | метод → контекст игрока | То же, что `player.Damage`. | ≤1.733 | |
| `OnHit` | событие `(attacker, victim, hit)` | Любое попадание по игроку, в том числе по себе. `hit` — `IHitData`. | ≤1.733 | `attacker` или `victim` могут быть `null` (игрок уже вышел). С 1.800 приходит и на каждое попадание дроби и взрыва; раньше такие попадания событие пропускало. |
| `OnDamage` | событие `(attacker, victim, damage)` | Устарело. То же, что `OnHit`, но только число урона. | ≤1.733 | Используйте `OnHit`. |
| `OnDeath` | событие `(victim)` | Игрок умер по любой причине. | ≤1.733 | Ставит `victim.IsAlive = false`. |
| `OnKill` | событие `(killer, victim)` | Игрок убит. **Сначала убийца, потом жертва.** | ≤1.733 | Самоубийство, падение, убийца вышел — `killer === victim`. Может прийти и для смерти прошлой жизни, когда игрок уже возродился; `OnDeath` в этом случае не приходит. Оба аргумента могут быть `null`. |
| `OnKillReport` | событие `(victim, killer, report)` | Отчёт об убийстве с помощниками. **Сначала жертва, потом убийца.** `report` — `IKillReport`. | ≤1.733 | Приходит вместе с `OnKill`, если жертва ещё в комнате. Как и `OnKill`, может прийти для смерти прошлой жизни; тогда в отчёте только убийца. |

### Контекст урона (комната, команда, игрок)
Все свойства — `IApiProp<bool>`: читайте и пишите `.Value`, сбрасывайте `Reset()`. Запись — только у хозяина.

| Член | Тип | Что делает | С версии | Заметки |
|---|---|---|---|---|
| `DamageIn` | `IApiProp<bool>` | Может ли игрок получать урон. По умолчанию `true`. | ≤1.733 | При `false` урона нет, но `OnHit` всё равно приходит. |
| `DamageOut` | `IApiProp<bool>` | Может ли игрок наносить урон. По умолчанию `true`. | ≤1.733 | |
| `FriendlyFire` | `IApiProp<bool>` | Урон по своей команде. По умолчанию `false`. | ≤1.733 | Работает, только если `true` и у стрелка, и у жертвы. Проще всего задать у комнаты. |
| `GranadeTouchExplosion` | `IApiProp<bool>` | Граната взрывается от касания игрока. По умолчанию `true`. | ≤1.733 | Имя пишется с опечаткой: `Granade`. От касания союзника граната не взрывается никогда. |

### `IHitData` — данные попадания
| Член | Тип | Что значит |
|---|---|---|
| `Damage` | `float` | Урон. |
| `WeaponID` | число | ID оружия. |
| `ShootPoint` | `Vector3` | Откуда пришёл урон: точка выстрела, удара или лежащей гранаты. |
| `ColliderID` | число | Часть тела, в которую попали. |
| `Death` | `bool` | Это смертельное попадание. |
| `IsHeadShot` | `bool` | Попадание в голову. |

### `IKillReport` — отчёт об убийстве
| Член | Тип | Что значит |
|---|---|---|
| `Victim` | `IPlayerApi` | Жертва. |
| `Killer` | `IPlayerApi` | Убийца. При самоубийстве — сама жертва. |
| `KillHit` | `IHitData` | Убившее попадание. |
| `Items` | список `IKillContributionItem` | Первым идёт убийца, дальше помощники по убыванию урона. |

`IKillContributionItem`: `Attacker` (`IPlayerApi`), `Damage` (`float`, засчитанный урон), `Hits` (`int`, число попаданий), `IsKiller` (`bool`).

Кто попадает в помощники: игрок, который за последние 10 секунд до смерти нанёс жертве не меньше 10% её `MaxHp`. Помощников не больше трёх. Попадания дроби и взрывов, пришедшие одной пачкой, в помощь пока не засчитываются.

## Примеры
```js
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

## Связанные страницы
- [Players](players.md), [Properties](properties.md), [contextedProperties](contexted-properties.md), [Inventory](inventory.md), [Spawns](spawns.md)
- [Известные ошибки](../known-issues.md)
