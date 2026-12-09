// Пример режима Pixel Combats: захват точки.
// Точка — зона карты с тэгом `capture`. Кто стоит в ней один, тот её захватывает.
// Захваченная точка каждую секунду даёт своей команде очко.
//
// Кто стоит в зоне, хозяин комнаты проверяет сам: раз в тик таймера сравнивает
// позиции игроков с ящиками зоны. Только на OnEnter такую логику строить нельзя:
// триггер не замечает тех, кто уже стоит внутри или появился внутри.
import { Color, DisplayValueHeader } from 'pixel_combats/basic';
import { Teams, Players, Spawns, Damage, Ui, LeaderBoard, Properties, Timers, Game, Map, AreaService, AreaViewService, TeamsBalancer } from 'pixel_combats/room';

// --- настройки ---
const WAITING_TIME = 10;
const GAME_TIME = 360;
const END_TIME = 10;
const CAPTURE_TICKS = 5;    // сколько тиков (секунд) стоять в зоне, чтобы захватить её
const SCORE_TO_WIN = 120;   // очки удержания для досрочной победы
const AREA_TAG = 'capture'; // тэг зоны, которую нарисовал автор карты

// --- имена ---
const WAITING = 'Waiting';
const GAME = 'Game';
const END = 'End';
const SCORE = 'Scores';            // свойство команды: очки удержания
const IN_ZONE = 'InZone';          // свойство игрока: стоит ли он в зоне
const NEUTRAL_COLOR = new Color(1, 1, 1, 0);

// --- команды ---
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
Spawns.GetContext().RespawnTime.Value = 5;

// --- состояние в свойствах комнаты: его увидит и новый хозяин ---
const roomProps = Properties.GetContext();
const state = roomProps.Get('State');
const owner = roomProps.Get('PointOwner');        // id команды-владельца или ''
const capturer = roomProps.Get('PointCapturer');  // id команды, которая сейчас захватывает, или ''
const progress = roomProps.Get('PointProgress');  // сколько тиков она уже простояла

// --- таймеры ---
const mainTimer = Timers.GetContext().Get('Main');
const tickTimer = Timers.GetContext().Get('CaptureTick');
Ui.GetContext().MainTimerId.Value = mainTimer.Id;
TeamsBalancer.IsAutoBalance = true;

// --- таблица и счёт вверху ---
LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort')
];
LeaderBoard.TeamLeaderBoardValue = new DisplayValueHeader(SCORE, 'Statistics/Scores', 'Statistics/ScoresShort');
LeaderBoard.TeamWeightGetter.Set(function (team) {
	return team.Properties.Get(SCORE).Value || 0;
});
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Kills.Value;
});
Ui.GetContext().TeamProp1.Value = { Team: 'Blue', Prop: SCORE };
Ui.GetContext().TeamProp2.Value = { Team: 'Red', Prop: SCORE };

Damage.OnDeath.Add(function (player) {
	if (state.Value === GAME) player.Properties.Deaths.Value += 1;
});
Damage.OnKill.Add(function (killer, victim) {
	if (state.Value !== GAME || !killer || !victim || killer === victim) return;
	if (killer.Team && killer.Team !== victim.Team) killer.Properties.Kills.Value += 1;
});

// --- зона ---
// Зоны карты приходят не сразу: ищем при старте и ещё раз в Map.OnLoad.
let point = null;
function findPoint() {
	const areas = AreaService.GetByTag(AREA_TAG);
	point = areas.length > 0 ? areas[0] : null;
}
findPoint();
Map.OnLoad.Add(findPoint);

// подсветка всех зон с тэгом (одна запись при старте)
const view = AreaViewService.GetContext().Get('CaptureView');
view.Tags = [AREA_TAG];
view.Color = NEUTRAL_COLOR;
view.Enable = true;

// Входит ли клетка в зону. Конец ящика не включается: [Start, End).
function areaHas(area, idx) {
	const ranges = area.Ranges.All; // новый массив на каждый вызов — берём один раз
	for (let i = 0; i < ranges.length; ++i) {
		const s = ranges[i].Start, e = ranges[i].End;
		if (idx.x >= s.x && idx.x < e.x &&
			idx.y >= s.y && idx.y < e.y &&
			idx.z >= s.z && idx.z < e.z) return true;
	}
	return false;
}

function setIfChanged(prop, value) {
	if (prop.Value !== value) prop.Value = value; // не пишем в сеть то же самое
}

// Один проход опроса: кто в зоне, кто захватывает, кому очко.
function captureTick() {
	if (state.Value !== GAME) return;
	if (!point) findPoint();
	if (!point) return;

	let blueIn = 0, redIn = 0;
	for (const player of Players.All) {
		const inside = !!player.Team && player.IsAlive && areaHas(point, player.PositionIndex);
		const flag = player.Properties.Get(IN_ZONE);
		if (inside && !flag.Value) {
			flag.Value = true;
			player.Ui.Hint.Value = 'Держите точку';
		} else if (!inside && flag.Value) {
			flag.Value = false;
			player.Ui.Hint.Reset(); // снова общая подсказка комнаты
		}
		if (!inside) continue;
		if (player.Team === blue) ++blueIn;
		else if (player.Team === red) ++redIn;
	}

	// кто один стоит в зоне, тот и захватывает; если там обе команды — точка «спорная», ничего не меняется
	let who = '';
	if (blueIn > 0 && redIn === 0) who = blue.Id;
	else if (redIn > 0 && blueIn === 0) who = red.Id;

	if (who !== '' && who !== owner.Value) {
		if (capturer.Value !== who) {
			setIfChanged(capturer, who);
			setIfChanged(progress, 0);
		}
		const next = (progress.Value || 0) + 1;
		if (next >= CAPTURE_TICKS) {
			setIfChanged(owner, who);
			setIfChanged(capturer, '');
			setIfChanged(progress, 0);
			view.Color = Teams.Get(who).Color; // перекрашиваем только при смене владельца
		} else {
			progress.Value = next;
		}
	} else if (blueIn === 0 && redIn === 0) {
		// в зоне пусто — начатый захват сбрасывается
		setIfChanged(capturer, '');
		setIfChanged(progress, 0);
	}

	// владелец получает очко за тик
	if (owner.Value) {
		const team = Teams.Get(owner.Value);
		const score = team.Properties.Get(SCORE);
		const next = (score.Value || 0) + 1;
		score.Value = next;
		if (next >= SCORE_TO_WIN) endGame();
	}
}
tickTimer.OnTimer.Add(function () {
	try { captureTick(); } catch (e) { /* ошибка не должна останавливать другие обработчики */ }
});

// --- фазы на главном таймере ---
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
	Ui.GetContext().Hint.Value = 'Захватите точку и удержите её';
	owner.Value = '';
	capturer.Value = '';
	progress.Value = 0;
	blue.Properties.Get(SCORE).Value = 0;
	red.Properties.Get(SCORE).Value = 0;
	Spawns.GetContext().Enable = true;
	for (const team of [blue, red]) team.Spawns.Spawn();
	mainTimer.Restart(GAME_TIME);
	tickTimer.RestartLoop(1); // опрос раз в секунду: чаще таймеры режима не умеют
	captureTick();            // и сразу один проход в начале фазы
}

function endGame() {
	if (state.Value !== GAME) return;
	state.Value = END;
	tickTimer.Stop();
	// снимаем личные подсказки «Держите точку», чтобы все видели общую
	for (const player of Players.All) {
		const flag = player.Properties.Get(IN_ZONE);
		if (flag.Value) {
			flag.Value = false;
			player.Ui.Hint.Reset();
		}
	}
	Ui.GetContext().Hint.Value = 'Конец матча';
	const spawns = Spawns.GetContext();
	spawns.Enable = false;
	spawns.Despawn();
	Game.GameOver(LeaderBoard.GetTeams());
	mainTimer.Restart(END_TIME);
}

startWaiting();
