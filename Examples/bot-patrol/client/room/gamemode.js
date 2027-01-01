import { Color, Vector3 } from 'pixel_combats/basic';
import * as room from 'pixel_combats/room';

const { AreaService, Bots, BotBehavior, BotDuty, BotDutyData, BotMove, Map, MapEditor,
    Players, Properties, Room, Spawns, Teams, Timers, Ui } = room;

const SPAWN_TAG = 'bot-spawn';
const SPAWN_INTERVAL = 1; // Не менее секунды между попытками появления.
const hint = Ui.GetContext().Hint;

if (Room.IsHost !== false) {
    Teams.Add('Blue', 'Синие', new Color(0.15, 0.50, 1, 1));
    Teams.Add('Red', 'Красные', new Color(1, 0.25, 0.20, 1));
    Teams.Add('Zombies', 'Зомби', new Color(0.20, 0.75, 0.25, 1));
    Teams.Get('Blue').Spawns.SpawnPointsGroups.Add(1);
    Teams.Get('Red').Spawns.SpawnPointsGroups.Add(2);
    Teams.Get('Zombies').Spawns.SpawnPointsGroups.Add(3);
}
Teams.OnRequestJoinTeam.Add((player, team) => {
    if (team.IsActive) team.Add(player);
});
Teams.OnPlayerChangeTeam.Add(player => {
    if (player.Team && !player.IsAlive) player.Spawns.Spawn();
});

function show(text) {
    if (Room.IsHost !== false && hint.Value !== text) hint.Value = text;
}

const supported = typeof Room.IsHost === 'boolean' && Bots !== undefined &&
    typeof Bots.CreateBehaviorData === 'function' && typeof Bots.SetBehavior === 'function' &&
    typeof Bots.TrySetDuty === 'function' && typeof Bots.MaxBehaviorBots === 'number' &&
    BotBehavior !== undefined && BotBehavior.ZombieShooter !== undefined &&
    BotMove !== undefined && BotDuty !== undefined && typeof BotDutyData === 'function';

if (!supported) show('Для заданий ботов нужна версия 1.807 или новее');
else start();

// Зона — ровно одна клетка. Берём её нижнюю грань, а не вертикальный центр.
function feet(zone) {
    const ranges = zone.Ranges.All;
    if (ranges.length !== 1) return null;
    const { Start: a, End: b } = ranges[0];
    if (b.x - a.x !== 1 || b.y - a.y !== 1 || b.z - a.z !== 1) return null;
    const x = a.x + 0.5, y = a.y, z = a.z + 0.5;
    if (![x, y, z].every(v => Number.isFinite(v) && Math.abs(v) <= 32767)) return null;
    return new Vector3(x, y, z);
}

function hasFloorAndRoom(point) {
    const x = Math.floor(point.x), y = Math.floor(point.y), z = Math.floor(point.z);
    return MapEditor.GetBlockId(x, y - 1, z) !== 0 &&
        MapEditor.GetBlockId(x, y, z) === 0 && MapEditor.GetBlockId(x, y + 1, z) === 0;
}

function zonePoints(tag, min, max) {
    const zones = Array.from(AreaService.GetByTag(tag));
    if (zones.length < min || zones.length > max) return null;
    zones.sort((a, b) => a.Name < b.Name ? -1 : a.Name > b.Name ? 1 : 0);
    const points = zones.map(feet);
    return points.every(point => point && hasFloorAndRoom(point)) ? points : null;
}

function start() {
    const specs = [
        { name: 'blue-guard', team: 'Blue', behavior: BotBehavior.Shooter, kind: BotDuty.Guard },
        { name: 'red-patrol', team: 'Red', behavior: BotBehavior.Shooter, kind: BotDuty.Patrol,
            tag: 'bot-red-route' },
        { name: 'zombie-listener', team: 'Zombies', behavior: BotBehavior.Zombie, kind: BotDuty.Wander,
            tag: 'bot-wander', listener: true },
        { name: 'zombie-shooter', team: 'Zombies', behavior: BotBehavior.ZombieShooter, kind: BotDuty.Patrol,
            tag: 'bot-zombie-route' }
    ];
    Bots.PoolSize = specs.length;
    const timer = Timers.GetContext().Get('DutyDemoSpawn');
    const next = Properties.GetContext().Get('DutyDemoNext');
    let plan = null;

    function readMap() {
        const spawns = Array.from(AreaService.GetByTag(SPAWN_TAG));
        if (spawns.length !== specs.length) return null;
        const slots = [];
        const occupied = Object.create(null);
        for (const spec of specs) {
            const zone = spawns.find(z => z.Name === spec.name);
            const position = zone && feet(zone);
            if (!position || !hasFloorAndRoom(position)) return null;
            const cell = [position.x, position.y, position.z].join(',');
            if (occupied[cell]) return null;
            occupied[cell] = true;
            const points = spec.kind === BotDuty.Guard ? [position] :
                zonePoints(spec.tag, 2, spec.kind === BotDuty.Wander ? 2 : 8);
            if (!points) return null;
            if (spec.kind === BotDuty.Wander && (points[0].y !== points[1].y ||
                points[0].x === points[1].x || points[0].z === points[1].z)) return null;
            slots.push({ spec, position, points });
        }
        return slots;
    }

    function arm() {
        if (Room.IsHost && !timer.IsStarted && Number(next.Value || 0) < specs.length) {
            timer.Restart(SPAWN_INTERVAL);
        }
    }

    function spawnOne(i) {
        if (!Players.All.some(player => player.IsAlive)) return;
        if (Bots.Count >= Bots.MaxBehaviorBots) return; // Включая ещё не удалённых погибших.
        if (!plan) plan = readMap();
        if (!plan) { show('Проверьте разметку зон и свободное место для ботов'); return; }
        const { spec, position, points } = plan[i];
        if (!hasFloorAndRoom(position) || !points.every(hasFloorAndRoom)) {
            plan = null;
            show('Освободите место в точках задания ботов');
            return;
        }

        const data = Bots.CreateBehaviorData(spec.behavior);
        data.Team = Teams.Get(spec.team).Id;
        data.Move = BotMove.Auto;
        if (spec.listener) {
            data.WakeOnSight = false;
            data.WakeOnNoise = true;
            data.WakeOnHit = false;
        }
        const duty = new BotDutyData();
        duty.Kind = spec.kind;
        duty.Points = points;
        // Следующий хозяин читает общий номер. При отказе не повторяем создание в этой точке.
        next.Value = i + 1;
        const bot = Bots.CreateHuman({ Position: position });
        if (!bot) { show('Не удалось создать бота: ' + spec.name); return; }
        try {
            if (Bots.SetBehavior(bot, data) && Bots.TrySetDuty(bot, duty)) {
                show('Бот на позиции: ' + spec.name);
                return;
            }
        } catch (error) {
            // Не оставляем бота без задания, если вызов не принят.
        }
        bot.Destroy();
        show('Не удалось назначить задание: ' + spec.name);
    }

    timer.OnTimer.Add(() => {
        if (!Room.IsHost) return;
        const i = Number(next.Value || 0);
        if (i >= specs.length) return;
        spawnOne(i);
        // Одноразовый таймер: после последней попытки больше не запускаем.
        if (Number(next.Value || 0) < specs.length) timer.Restart(SPAWN_INTERVAL);
    });
    Map.OnLoad.Add(() => { plan = null; arm(); });
    Spawns.OnSpawn.Add(arm);
    arm(); // Карта могла загрузиться до подписки на OnLoad.
}
