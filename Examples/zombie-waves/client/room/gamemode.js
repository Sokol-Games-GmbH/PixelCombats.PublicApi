import { Color, Vector3 } from 'pixel_combats/basic';
import * as room from 'pixel_combats/room';

const { AreaService, Bots, BotBehavior, Inventory, Map, Players, Properties, Room, Spawns, Teams, Timers, Ui } = room;
const SPAWN_TAG = 'zombie-spawn';
const MAX_BOTS = 20;
const PAUSE = 4; // Погибшие занимают места до удаления.
const RECOVERY = 15; // Сверка после смены хозяина, не запуск волн по расписанию.
const hint = Ui.GetContext().Hint;

function show(text) {
    // До появления IsHost запись подсказки тоже доступна только хозяину.
    if (Room.IsHost !== false && hint.Value !== text) hint.Value = text;
}

const supported = typeof Room.IsHost === 'boolean' &&
    typeof Bots.CreateBehaviorData === 'function' && typeof Bots.SetBehavior === 'function' &&
    typeof Bots.MaxBehaviorBots === 'number' && BotBehavior !== undefined &&
    BotBehavior.Zombie !== undefined && BotBehavior.ZombieKnife !== undefined;

if (Room.IsHost !== false) {
    Inventory.GetContext().MainInfinity.Value = true;
    Teams.Add('Survivors', 'Выжившие', new Color(0, 0.5, 1, 1));
    Teams.Get('Survivors').Spawns.SpawnPointsGroups.Add(1);
}
Teams.OnRequestJoinTeam.Add((player, team) => { if (team.IsActive) team.Add(player); });
Teams.OnPlayerChangeTeam.Add(player => { if (player.Team) player.Spawns.Spawn(); });

if (!supported) show('Для волн зомби нужна версия 1.806 или новее');
else startWaves();

function startWaves() {
    const timers = Timers.GetContext();
    const next = timers.Get('NextWave');
    const recovery = timers.Get('WaveRecovery');
    const state = Properties.GetContext().Get('ZombieWave');
    const zombie = Bots.CreateBehaviorData(BotBehavior.Zombie);
    const knife = Bots.CreateBehaviorData(BotBehavior.ZombieKnife);
    let points = [];

    function readMap() {
        const zones = Array.from(AreaService.GetByTag(SPAWN_TAG));
        zones.sort((a, b) => a.Name < b.Name ? -1 : a.Name > b.Name ? 1 : 0);
        points = [];
        for (const zone of zones) {
            const range = zone.Ranges.All[0];
            if (!range) continue;
            points.push(new Vector3(range.Start.x + 0.5, range.Start.y, range.Start.z + 0.5));
            if (points.length === MAX_BOTS) break;
        }
    }
    function waveState() {
        return state.Value ? JSON.parse(state.Value) : { number: 0, ids: [] };
    }
    function spawnWave() {
        if (Room.IsHost !== true || points.length === 0) return;
        if (Bots.Count !== 0) {
            // Не создаём новую группу, пока предыдущая не исчезла у всех.
            if (Bots.Alive.length === 0 && !next.IsStarted) next.Restart(PAUSE);
            return;
        }
        const number = waveState().number + 1;
        const count = Math.min(2 + number * 2, MAX_BOTS, Bots.MaxBehaviorBots, points.length);
        const ids = [];
        for (let i = 0; i < count; i++) {
            const bot = Bots.CreateHuman({ Position: points[i] });
            if (!bot) break;
            ids.push(bot.Id);
            Bots.SetBehavior(bot, i % 3 === 1 ? knife : zombie);
        }
        if (ids.length === 0) return;
        // Одна запись на волну: номер и порядок позволяют восстановить наборы по ID.
        state.Value = JSON.stringify({ number, ids });
        show('Волна ' + number + ': ' + ids.length + ' зомби');
    }
    function startFirst() {
        if (Room.IsHost === true && points.length && !state.Value) spawnWave();
    }
    function maintain(reportMissing) {
        if (Room.IsHost !== true) return;
        if (!points.length) readMap();
        if (!points.length) {
            if (reportMissing) show('На карте нет зон zombie-spawn');
            return;
        }
        if (!state.Value) {
            if (Players.All.some(player => player.IsAlive)) startFirst();
            return;
        }
        const { ids } = waveState();
        let alive = false;
        for (let i = 0; i < ids.length; i++) {
            const bot = Bots.Get(ids[i]);
            if (!bot || !bot.Alive) continue;
            alive = true;
            const withKnife = i % 3 === 1;
            const expected = withKnife ? BotBehavior.ZombieKnife : BotBehavior.Zombie;
            if (bot.Behavior !== undefined && bot.Behavior !== expected) {
                Bots.SetBehavior(bot, withKnife ? knife : zombie);
            }
        }
        // Если хозяин сменился в момент гибели последнего зомби, пауза не потеряется.
        if (!alive && !next.IsStarted) next.Restart(PAUSE);
    }

    Bots.OnBotDeath.Add(data => {
        if (Room.IsHost !== true || !state.Value || next.IsStarted) return;
        const { ids } = waveState();
        if (!ids.includes(data.Bot.Id)) return;
        // Не ждём, пока погибший исчезнет из списка или освободит место.
        if (!Bots.Alive.some(bot => bot.Id !== data.Bot.Id)) next.Restart(PAUSE);
    });
    next.OnTimer.Add(spawnWave);
    recovery.OnTimer.Add(() => maintain(true));
    Spawns.OnSpawn.Add(startFirst);
    Map.OnLoad.Add(() => { readMap(); maintain(true); });
    readMap();
    maintain(false);
    // Запись действует только у хозяина, обработчики готовы у каждого игрока.
    if (!recovery.IsStarted) recovery.RestartLoop(RECOVERY);
}
