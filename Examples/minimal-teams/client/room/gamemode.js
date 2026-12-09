// Пример режима Pixel Combats: две команды, фазы на главном таймере, победа по убийствам.
// Фазы: ожидание → бой → конец → перезапуск.
import { Color, DisplayValueHeader } from 'pixel_combats/basic';
import { Teams, Spawns, Damage, Ui, LeaderBoard, Properties, Timers, Game, GameMode, TeamsBalancer } from 'pixel_combats/room';

// --- настройки ---
const WAITING_TIME = 10;   // секунд ожидания игроков
const GAME_TIME = 300;     // длина боя
const END_TIME = 10;       // показ итогов перед перезапуском
const KILLS_TO_WIN = 30;   // столько убийств нужно команде для досрочной победы

// --- имена ---
const WAITING = 'Waiting';
const GAME = 'Game';
const END = 'End';
const TEAM_KILLS = 'Kills'; // свойство команды со счётом

// --- команды ---
// Номера групп точек появления расставляет автор карты; в официальных режимах синие — 1, красные — 2.
Teams.Add('Blue', 'Teams/Blue', new Color(0, 0, 1, 0));
Teams.Add('Red', 'Teams/Red', new Color(1, 0, 0, 0));
const blue = Teams.Get('Blue');
const red = Teams.Get('Red');
blue.Spawns.SpawnPointsGroups.Add(1);
red.Spawns.SpawnPointsGroups.Add(2);

// --- объекты режима ---
// Фаза хранится в свойстве комнаты: новый хозяин комнаты продолжит с того же места.
const state = Properties.GetContext().Get('State');
const mainTimer = Timers.GetContext().Get('Main');
Ui.GetContext().MainTimerId.Value = mainTimer.Id; // главный таймер в интерфейсе; без него не работает автобаланс
TeamsBalancer.IsAutoBalance = true;
Damage.GetContext().FriendlyFire.Value = GameMode.Parameters.GetBool('FriendlyFire');
Spawns.GetContext().RespawnTime.Value = 5;

// --- таблица лидеров и счёт вверху экрана (задаём один раз) ---
LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort')
];
LeaderBoard.TeamLeaderBoardValue = new DisplayValueHeader(TEAM_KILLS, 'Statistics/Kills', 'Statistics/KillsShort');
LeaderBoard.TeamWeightGetter.Set(function (team) {
	return team.Properties.Get(TEAM_KILLS).Value || 0;
});
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Kills.Value;
});
Ui.GetContext().TeamProp1.Value = { Team: 'Blue', Prop: TEAM_KILLS };
Ui.GetContext().TeamProp2.Value = { Team: 'Red', Prop: TEAM_KILLS };

// --- вход в команду и появление ---
Teams.OnRequestJoinTeam.Add(function (player, team) {
	if (team.IsActive) team.Add(player);
});
Teams.OnPlayerChangeTeam.Add(function (player) {
	// Spawn() сам учитывает Spawns.Enable: в ожидании и в конце игрок не появится
	if (player.Team) player.Spawns.Spawn();
});

// --- счёт ---
Damage.OnDeath.Add(function (player) {
	if (state.Value !== GAME) return;
	player.Properties.Deaths.Value += 1;
});
// Порядок аргументов OnKill: сначала убийца, потом жертва.
Damage.OnKill.Add(function (killer, victim) {
	try {
		if (state.Value !== GAME) return;
		if (!killer || !victim || killer === victim) return;
		if (!killer.Team || killer.Team === victim.Team) return;
		killer.Properties.Kills.Value += 1;
		const teamKills = killer.Team.Properties.Get(TEAM_KILLS);
		const next = (teamKills.Value || 0) + 1;
		teamKills.Value = next;
		if (next >= KILLS_TO_WIN) endGame();
	} catch (e) { /* ошибка не должна отменять другие обработчики */ }
});

// --- смена фаз: один главный таймер, обработчик смотрит на фазу ---
mainTimer.OnTimer.Add(function () {
	switch (state.Value) {
		case WAITING: startGame(); break;
		case GAME: endGame(); break;
		case END: Game.RestartGame(); break;
	}
});

function startWaiting() {
	state.Value = WAITING;
	Ui.GetContext().Hint.Value = 'Ждём игроков';
	Spawns.GetContext().Enable = false;
	mainTimer.Restart(WAITING_TIME);
}

function startGame() {
	state.Value = GAME;
	Ui.GetContext().Hint.Value = 'Убейте ' + KILLS_TO_WIN + ' врагов';
	blue.Properties.Get(TEAM_KILLS).Value = 0;
	red.Properties.Get(TEAM_KILLS).Value = 0;
	Spawns.GetContext().Enable = true;
	for (const team of [blue, red]) team.Spawns.Spawn();
	mainTimer.Restart(GAME_TIME);
}

function endGame() {
	if (state.Value !== GAME) return; // GameOver вызываем ровно один раз
	state.Value = END;
	Ui.GetContext().Hint.Value = 'Конец матча';
	const spawns = Spawns.GetContext();
	spawns.Enable = false;
	spawns.Despawn(); // Enable = false сам живых не убирает
	Game.GameOver(LeaderBoard.GetTeams()); // список уже отсортирован по убыванию веса
	mainTimer.Restart(END_TIME);
}

// Скрипт выполняется у всех игроков, но записи действуют только у хозяина комнаты.
startWaiting();
