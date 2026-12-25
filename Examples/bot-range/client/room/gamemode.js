import { Color, DisplayValueHeader, Vector3 } from 'pixel_combats/basic';
import * as room from 'pixel_combats/room';

const { AreaService, Bots, BotBehavior, BotMove, Inventory, LeaderBoard, Map, Properties, Room, Teams, Timers, Ui } = room;
const RESPAWN = 4; // Секунды: даём погибшей кукле исчезнуть.
const RECOVERY = 15; // Редкая сверка нужна при смене хозяина, не для движения.
const KILLS = 'RangeKills';
const hint = Ui.GetContext().Hint;

function show(text) {
    // На старом клиенте запись всё равно действует только у хозяина.
    if (Room.IsHost !== false && hint.Value !== text) hint.Value = text;
}

const supported = typeof Room.IsHost === 'boolean' &&
    typeof Bots.CreateBehaviorData === 'function' && typeof Bots.SetBehavior === 'function' &&
    typeof Bots.MaxBehaviorBots === 'number' && BotBehavior !== undefined && BotMove !== undefined &&
    BotBehavior.Target !== undefined && BotBehavior.Shooter !== undefined &&
    BotMove.Stand !== undefined && BotMove.Jump !== undefined && BotMove.Strafe !== undefined;

// Все игроки в одной команде; группа 1 — места на огневом рубеже.
if (Room.IsHost !== false) {
    Inventory.GetContext().MainInfinity.Value = true;
    Teams.Add('Players', 'Стрелки', new Color(0, 0.5, 1, 1));
    Teams.Get('Players').Spawns.SpawnPointsGroups.Add(1);
    LeaderBoard.PlayerLeaderBoardValues = [new DisplayValueHeader(KILLS, 'Сбитые мишени', 'Мишени')];
}
Teams.OnRequestJoinTeam.Add((player, team) => { if (team.IsActive) team.Add(player); });
Teams.OnPlayerChangeTeam.Add(player => { if (player.Team) player.Spawns.Spawn(); });

if (!supported) show('Для тира нужна версия 1.806 или новее');
else startRange();

function startRange() {
    const properties = Properties.GetContext();
    const timers = Timers.GetContext();
    const slots = [
        ['range-stand', BotMove.Stand], ['range-jump', BotMove.Jump],
        ['range-strafe', BotMove.Strafe], ['range-shooter', null]
    ].map(([tag, move]) => ({ tag, move, id: properties.Get(tag), timer: timers.Get(tag) }));
    for (const slot of slots) {
        slot.data = Bots.CreateBehaviorData(slot.move === null ? BotBehavior.Shooter : BotBehavior.Target);
        if (slot.move === null) {
            if (slot.data.DealDamage === undefined) return show('Для тира нужна версия 1.806 или новее');
            slot.data.DealDamage = false; // Выстрелы видны, но не ранят.
        } else {
            if (slot.data.Move === undefined) return show('Для тира нужна версия 1.806 или новее');
            slot.data.Move = slot.move;
        }
    }

    let lookAt = null;
    function point(tag) {
        const zones = AreaService.GetByTag(tag);
        if (zones.length !== 1) return null;
        const range = zones[0].Ranges.All[0];
        if (!range) return null;
        return new Vector3(range.Start.x + 0.5, range.Start.y, range.Start.z + 0.5);
    }
    function readMap() {
        lookAt = point('range-line');
        for (const slot of slots) slot.position = point(slot.tag);
        return lookAt !== null && slots.every(slot => slot.position !== null);
    }
    function spawn(slot) {
        if (Room.IsHost !== true || Bots.Count >= Bots.MaxBehaviorBots) return false;
        const bot = Bots.CreateHuman({ Position: slot.position, LookAt: lookAt });
        if (!bot) return false;
        slot.id.Value = bot.Id; // Новый хозяин найдёт куклу по этому номеру.
        return Bots.SetBehavior(bot, slot.data);
    }
    function update(slot) {
        if (slot.timer.IsStarted) return;
        const id = slot.id.Value;
        const bot = typeof id === 'number' ? Bots.Get(id) : null;
        if (!bot) spawn(slot);
        else if (!bot.Alive) slot.timer.Restart(RESPAWN);
        else if (bot.Behavior !== undefined &&
            bot.Behavior !== (slot.move === null ? BotBehavior.Shooter : BotBehavior.Target)) {
            Bots.SetBehavior(bot, slot.data);
        }
    }
    function maintain(reportMissing) {
        if (Room.IsHost !== true) return;
        if (Bots.MaxBehaviorBots < slots.length) return show('Для тира нужны четыре места для ботов');
        if (!readMap()) {
            if (reportMissing) show('На карте нет всех зон тира');
            return;
        }
        for (const slot of slots) update(slot);
    }

    for (const slot of slots) slot.timer.OnTimer.Add(() => {
        if (Room.IsHost === true && readMap()) update(slot);
    });
    Bots.OnBotDeath.Add(data => {
        if (Room.IsHost !== true) return;
        const slot = slots.find(entry => entry.id.Value === data.Bot.Id);
        if (!slot || slot.timer.IsStarted) return;
        slot.timer.Restart(RESPAWN);
        // Засчитываем только сбитую мишень, не стрелка.
        if (slot.move !== null && data.Player) {
            const kills = data.Player.Properties.Get(KILLS);
            kills.Value = (kills.Value || 0) + 1;
        }
    });
    const recovery = timers.Get('RangeRecovery');
    recovery.OnTimer.Add(() => maintain(true));
    Map.OnLoad.Add(() => maintain(true));
    maintain(false);
    // У гостей запуск таймера игнорируется, подписка остаётся для будущего хозяина.
    if (!recovery.IsStarted) recovery.RestartLoop(RECOVERY);
}
