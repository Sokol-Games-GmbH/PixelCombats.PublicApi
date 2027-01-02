import { Color } from 'pixel_combats/basic';
import * as roomApi from 'pixel_combats/room';

const { AreaService, Inventory, Players, Room, Spawns, Teams, Timers } = roomApi;
const START_BALANCE = 200;
const PRODUCTS = [
    { slot: 'main', flag: 'Main', tag: 'shop-main', price: 150, titleKey: 'Shop/Main' },
    { slot: 'secondary', flag: 'Secondary', tag: 'shop-secondary', price: 100, titleKey: 'Shop/Secondary' }
];

Teams.Add('Buyers', 'Teams/Blue', new Color(0, 0.5, 1, 1));
Teams.Get('Buyers').Spawns.SpawnPointsGroups.Add(1);
Teams.OnRequestJoinTeam.Add((player, team) => { if (Room.IsHost && team.IsActive) team.Add(player); });
Teams.OnPlayerChangeTeam.Add(player => { if (Room.IsHost && player.Team) player.Spawns.Spawn(); });
Spawns.GetContext().RespawnTime.Value = 3;
// Комнатные значения по умолчанию. При покупке ставим личный флаг только этого игрока.
for (const product of PRODUCTS) Inventory.GetContext()[product.flag].Value = false;

const ui = roomApi.ModeUi;
const hasWindow = ui && typeof ui.WatchView === 'function' &&
    typeof ui.TrySetView === 'function' && typeof ui.TryResolve === 'function' &&
    ui.OnAction && typeof ui.OnAction.Add === 'function';
const windowViews = new Map(); // номер игрока → последний принятый снимок у этого хозяина

function canBuy(player) {
    // В песочнице нет раундов. В своём режиме добавьте сюда проверку фазы и команды.
    return player.IsAlive && player.Spawns.IsSpawned && player.Team && player.Team.Id === 'Buyers';
}

function currentPads() {
    return PRODUCTS.map(product => {
        const zones = AreaService.GetByTag(product.tag);
        return zones.length === 1 ? zones[0].Ranges.All : [];
    });
}

function inPad(ranges, idx) {
    for (let i = 0; i < ranges.length; i++) {
        const { Start: s, End: e } = ranges[i];
        if (idx.x >= s.x && idx.x < e.x && idx.y >= s.y && idx.y < e.y && idx.z >= s.z && idx.z < e.z) return true;
    }
    return false;
}

function owned(player, product) {
    return player.Inventory[product.flag].Value === true;
}

// Для двух одноразовых покупок баланс можно вычислить из прав. Один флаг — и право, и факт расхода.
function balance(player) {
    return START_BALANCE - PRODUCTS.reduce((spent, product) => spent + (owned(player, product) ? product.price : 0), 0);
}

function choice(player, product, ranges) {
    if (owned(player, product)) return { state: 'owned' };
    if (!canBuy(player)) return { state: 'disabled', reasonKey: 'Shop/Unavailable' };
    if (!inPad(ranges, player.PositionIndex)) return { state: 'locked', reasonKey: 'Shop/GoToPad' };
    if (balance(player) < product.price) return { state: 'insufficient', reasonKey: 'Shop/NotEnough' };
    return { state: 'enabled' };
}

function snapshot(player, pads) {
    return JSON.stringify({
        v: 1, titleKey: 'Shop/Title', introKey: 'Shop/Intro',
        wallet: { labelKey: 'Shop/Coins', amount: balance(player) },
        items: PRODUCTS.map((product, i) => ({
            id: product.slot, titleKey: product.titleKey, slot: product.slot,
            variants: [{
                id: 'access', titleKey: 'Shop/Access', iconKey: product.slot,
                action: { id: product.slot, labelKey: 'Shop/Buy', price: product.price, ...choice(player, product, pads[i]) }
            }]
        }))
    });
}

function purchase(player, index, pads) {
    if (!Room.IsHost || index < 0) return 'Shop/Unavailable';
    const product = PRODUCTS[index];
    const current = choice(player, product, pads[index]);
    if (current.state !== 'enabled') return current.reasonKey || 'Shop/AlreadyOwned';
    // Не выдаём модель — разрешаем обычное снаряжение игрока в этом слоте.
    player.Inventory[product.flag].Value = true;
    return owned(player, product) ? '' : 'Shop/Unavailable';
}

if (hasWindow) {
    ui.OnAction.Add((player, requestId, actionId) => {
        if (!Room.IsHost) return;
        const pads = currentPads();
        const index = PRODUCTS.findIndex(product => product.slot === actionId);
        const error = purchase(player, index, pads);
        const view = snapshot(player, pads);
        if (ui.TryResolve(player, requestId, error, view)) windowViews.set(player.IdInRoom, view);
    });
    ui.WatchView(player => {
        if (!Room.IsHost) return;
        const view = snapshot(player, currentPads());
        if (ui.TrySetView(player, view)) windowViews.set(player.IdInRoom, view);
    });
}

const refresh = Timers.GetContext().Get('ShopRefresh');
refresh.OnTimer.Add(() => {
    if (!Room.IsHost) return;
    const pads = currentPads();
    const players = Players.All;
    for (let n = 0; n < players.length; n++) {
        const player = players[n];
        const oldView = windowViews.get(player.IdInRoom);
        if (oldView !== undefined) {
            const view = snapshot(player, pads);
            if (view !== oldView && ui.TrySetView(player, view)) windowViews.set(player.IdInRoom, view);
            continue;
        }
        // Запасной способ — новый вход на площадку. Не выполняем его параллельно с окном.
        const index = canBuy(player) ? pads.findIndex(ranges => inPad(ranges, player.PositionIndex)) : -1;
        const pad = index < 0 ? '' : PRODUCTS[index].slot;
        const previous = player.Properties.Get('ShopLegacyPad');
        if (previous.Value !== pad) {
            previous.Value = pad;
            if (index >= 0) purchase(player, index, pads);
        }
    }
});
Players.OnPlayerDisconnected.Add(player => { windowViews.delete(player.IdInRoom); });
if (!refresh.IsStarted) refresh.RestartLoop(1);
