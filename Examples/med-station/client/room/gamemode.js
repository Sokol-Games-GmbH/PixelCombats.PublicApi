import { Color } from 'pixel_combats/basic';
import { MapEditor, Players, Room, Spawns, Teams, Timers } from 'pixel_combats/room';

// 1. Форма и место: крест лежит в слое y, над ним стоит игрок.
const STATION = { x: 12, y: 4, z: 12, blockId: 1, teamId: 'Blue' };
const CROSS = [[0, 0], [-1, 0], [1, 0], [0, -1], [0, 1]];
const EMPTY_CORNERS = [[-1, -1], [1, -1], [-1, 1], [1, 1]];

// 2. Условия: раз в две секунды всем живым союзникам в центре, без общего расходуемого запаса.
const TICK_SECONDS = 2;
const HP_PER_TICK = 15;

Teams.Add('Blue', 'Teams/Blue', new Color(0, 0.5, 1, 1));
Teams.Add('Red', 'Teams/Red', new Color(1, 0, 0, 1));
Teams.Get('Blue').Spawns.SpawnPointsGroups.Add(1);
Teams.Get('Red').Spawns.SpawnPointsGroups.Add(2);
Teams.OnRequestJoinTeam.Add((player, team) => { if (Room.IsHost && team.IsActive) team.Add(player); });
Teams.OnPlayerChangeTeam.Add(player => { if (Room.IsHost && player.Team) player.Spawns.Spawn(); });
Spawns.GetContext().RespawnTime.Value = 3;

function shapePresent() {
    const blockAt = ([dx, dz]) => MapEditor.GetBlockId(STATION.x + dx, STATION.y, STATION.z + dz);
    return CROSS.every(offset => blockAt(offset) === STATION.blockId) &&
        EMPTY_CORNERS.every(offset => blockAt(offset) === 0);
}

function canReceive(player) {
    if (!player.IsAlive || !player.Spawns.IsSpawned || !player.Team || player.Team.Id !== STATION.teamId) return false;
    const feet = player.PositionIndex;
    return feet.x === STATION.x && feet.y === STATION.y + 1 && feet.z === STATION.z;
}

// 3. Эффект: замените только эту функцию, чтобы сделать другую постройку.
function applyEffect(player) {
    if (typeof player.Inventory.RestoreHealth === 'function') player.Inventory.RestoreHealth(HP_PER_TICK);
}

const pulse = Timers.GetContext().Get('MedStationPulse');
pulse.OnTimer.Add(() => {
    if (!Room.IsHost || !shapePresent()) return;
    const players = Players.All;
    for (let i = 0; i < players.length; i++) {
        const player = players[i];
        if (canReceive(player)) applyEffect(player);
    }
});
// Один именованный таймер комнаты. Подписка есть и у будущего хозяина; не запускаем второй цикл.
if (!pulse.IsStarted) pulse.RestartLoop(TICK_SECONDS);
