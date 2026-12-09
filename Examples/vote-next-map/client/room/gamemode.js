// Пример режима Pixel Combats: голосование за следующую карту.
// Бой → конец матча → голосование → перезапуск на выбранной карте.
// У каждой фазы есть выход по таймеру, поэтому комната не застрянет, даже если итог голосования не придёт.
import { Color, DisplayValueHeader } from 'pixel_combats/basic';
import { Teams, Spawns, Damage, Ui, LeaderBoard, Properties, Timers, Game, GameMode, NewGame, NewGameVote } from 'pixel_combats/room';
import * as vote_types from 'pixel_combats/types/new_game_vote';

// --- настройки ---
const GAME_TIME = 240;
const END_TIME = 8;          // показ итогов матча
const VOTE_TIME = 15;        // длительность голосования
const VOTE_BACKUP = 5;       // запас сверх голосования, если итог не придёт
const RESTART_BACKUP = 30;   // если карта не загрузилась после RestartGame(data)

// --- фазы ---
const GAME = 'Game';
const END = 'End';
const VOTE = 'Vote';
const RESTARTING = 'Restarting';

// --- команды и бой (коротко; подробнее — пример minimal-teams) ---
Teams.Add('Blue', 'Teams/Blue', new Color(0, 0, 1, 0));
Teams.Add('Red', 'Teams/Red', new Color(1, 0, 0, 0));
const blue = Teams.Get('Blue');
const red = Teams.Get('Red');
blue.Spawns.SpawnPointsGroups.Add(1);
red.Spawns.SpawnPointsGroups.Add(2);
Teams.OnRequestJoinTeam.Add(function (player, team) {
	if (team.IsActive) team.Add(player);
});
Teams.OnPlayerChangeTeam.Add(function (player) {
	if (player.Team) player.Spawns.Spawn();
});

const state = Properties.GetContext().Get('State');
const mainTimer = Timers.GetContext().Get('Main');
Ui.GetContext().MainTimerId.Value = mainTimer.Id;

LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort')
];
LeaderBoard.TeamLeaderBoardValue = new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort');
LeaderBoard.TeamWeightGetter.Set(function (team) {
	return team.Properties.Get('Kills').Value || 0;
});
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Kills.Value;
});
Damage.OnDeath.Add(function (player) {
	if (state.Value === GAME) player.Properties.Deaths.Value += 1;
});
Damage.OnKill.Add(function (killer, victim) {
	if (state.Value !== GAME || !killer || !victim || killer === victim) return;
	if (!killer.Team || killer.Team === victim.Team) return;
	killer.Properties.Kills.Value += 1;
	const teamKills = killer.Team.Properties.Get('Kills');
	teamKills.Value = (teamKills.Value || 0) + 1;
});

// --- голосование ---
function startVote() {
	state.Value = VOTE;
	Ui.GetContext().Hint.Value = 'Выберите следующую карту';
	const variants = [
		new vote_types.SameVariant(),                  // сыграть ещё раз на этой карте
		new vote_types.OnlyUniqueVariants(true, false) // без повторов карт
	];
	if (GameMode.Parameters.GetBool('MapRotation')) {
		variants.push(new vote_types.FromOfficialMapLists(3)); // три карты из официальных списков
	}
	NewGameVote.Start(variants, VOTE_TIME);
	mainTimer.Restart(VOTE_TIME + VOTE_BACKUP); // страховка, если OnResult не придёт
}

// Перезапуск — ровно один раз: итог может прийти дважды, если хозяин сменился в конце голосования.
function restart(data) {
	if (state.Value !== VOTE) return;
	state.Value = RESTARTING;
	if (data) NewGame.RestartGame(data);
	else NewGame.RestartGame(); // победил «пропустить» или итога нет — та же карта
	mainTimer.Restart(RESTART_BACKUP); // если карта не загрузится, таймер перезапустит игру ещё раз
}

// OnResult приходит у всех игроков; перезапуск сработает только у хозяина комнаты.
NewGameVote.OnResult.Add(function (vote) {
	try {
		restart(vote.Result);
	} catch (e) { /* ошибка не должна отменять другие обработчики */ }
});

// --- фазы на главном таймере ---
mainTimer.OnTimer.Add(function () {
	switch (state.Value) {
		case GAME: endGame(); break;
		case END: startVote(); break;
		case VOTE: restart(null); break;                // итог голосования не пришёл
		case RESTARTING: NewGame.RestartGame(); break;  // карта не загрузилась
	}
});

function startGame() {
	state.Value = GAME;
	Ui.GetContext().Hint.Value = 'Набейте больше убийств, чем соперник';
	Spawns.GetContext().Enable = true;
	mainTimer.Restart(GAME_TIME);
}

function endGame() {
	if (state.Value !== GAME) return;
	state.Value = END;
	Ui.GetContext().Hint.Value = 'Конец матча';
	const spawns = Spawns.GetContext();
	spawns.Enable = false;
	spawns.Despawn();
	Game.GameOver(LeaderBoard.GetTeams());
	mainTimer.Restart(END_TIME);
}

startGame();
