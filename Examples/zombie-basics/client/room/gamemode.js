// Пример режима Pixel Combats: люди против зомби.
// Люди с оружием и бесконечным запасом патронов, зомби — с большим запасом здоровья, скином и набором зомби.
// Погибший человек становится зомби. Люди побеждают, если дожили до конца времени.
import { Color, DisplayValueHeader } from 'pixel_combats/basic';
import { Teams, Players, Spawns, Damage, Inventory, contextedProperties, Ui, LeaderBoard, Properties, Timers, Game } from 'pixel_combats/room';

// --- настройки ---
const WAITING_TIME = 15;
const GAME_TIME = 240;
const END_TIME = 10;
const HUMAN_HP = 100;
const ZOMBIE_HP = 300;
const HUMAN_RESPAWN = 5;
const ZOMBIE_RESPAWN = 3;

// Значения перечислений из C#-интерфейса contextedProperties.
// Пишите только значения, которые есть в перечислении: незнакомое значение ломает клиент.
const SKIN_ZOMBIE = 1;       // SkinTypes.Zombie
const INVENTORY_ZOMBIE = 1;  // InventoryTypes.Zombie

// --- имена ---
const WAITING = 'Waiting';
const GAME = 'Game';
const END = 'End';
const CONVERTED = 'Converted'; // свойство игрока: его только что перевели в зомби

// --- команды ---
Teams.Add('Humans', 'Люди', new Color(0, 0, 1, 0));
Teams.Add('Zombies', 'Зомби', new Color(0, 1, 0, 0));
const humans = Teams.Get('Humans');
const zombies = Teams.Get('Zombies');
humans.Spawns.SpawnPointsGroups.Add(1);
zombies.Spawns.SpawnPointsGroups.Add(2);

// --- свойства бойца: комната → команда (порядок важен) ---
contextedProperties.GetContext().MaxHp.Value = HUMAN_HP;
const zp = zombies.ContextedProperties;
zp.MaxHp.Value = ZOMBIE_HP;
zp.SkinType.Value = SKIN_ZOMBIE;
zp.InventoryType.Value = INVENTORY_ZOMBIE;

// --- инвентарь: задаём один раз, до появления игроков ---
// Любая смена флага инвентаря выдаёт его заново и сбрасывает патроны, поэтому в бою флаги не трогаем.
function setInventory(ctx, main, secondary, melee, explosive, build) {
	ctx.Main.Value = main;
	ctx.Secondary.Value = secondary;
	ctx.Melee.Value = melee;
	ctx.Explosive.Value = explosive;
	ctx.Build.Value = build;
}
setInventory(humans.Inventory, true, true, true, true, true);
// бесконечный ЗАПАС патронов: перезаряжаться всё равно нужно
humans.Inventory.MainInfinity.Value = true;
humans.Inventory.SecondaryInfinity.Value = true;
setInventory(zombies.Inventory, false, false, true, false, false);

// --- время возрождения по командам ---
humans.Spawns.RespawnTime.Value = HUMAN_RESPAWN;
zombies.Spawns.RespawnTime.Value = ZOMBIE_RESPAWN;

// --- состояние и таймеры ---
const state = Properties.GetContext().Get('State');
const mainTimer = Timers.GetContext().Get('Main');
const checkTimer = Timers.GetContext().Get('Check');
Ui.GetContext().MainTimerId.Value = mainTimer.Id;

// --- таблица ---
LeaderBoard.PlayerLeaderBoardValues = [
	new DisplayValueHeader('Kills', 'Statistics/Kills', 'Statistics/KillsShort'),
	new DisplayValueHeader('Deaths', 'Statistics/Deaths', 'Statistics/DeathsShort')
];
LeaderBoard.PlayersWeightGetter.Set(function (player) {
	return player.Properties.Kills.Value;
});

// --- вход в команду ---
// Во время боя новички идут к зомби, иначе — куда попросились.
Teams.OnRequestJoinTeam.Add(function (player, team) {
	if (state.Value === GAME || state.Value === END) zombies.Add(player);
	else if (team.IsActive) team.Add(player);
});
Teams.OnPlayerChangeTeam.Add(function (player) {
	if (!player.Team) return;
	const converted = player.Properties.Get(CONVERTED);
	if (converted.Value) {
		// погибшего человека не спавним сразу: он возродится зомби сам, когда пройдёт RespawnTime
		converted.Value = false;
		return;
	}
	player.Spawns.Spawn();
});

// --- смерть и убийства ---
Damage.OnKill.Add(function (killer, victim) {
	if (state.Value !== GAME || !killer || !victim || killer === victim) return;
	if (killer.Team && killer.Team !== victim.Team) killer.Properties.Kills.Value += 1;
});
Damage.OnDeath.Add(function (player) {
	try {
		if (state.Value !== GAME) return;
		player.Properties.Deaths.Value += 1;
		if (player.Team === humans) {
			player.Properties.Get(CONVERTED).Value = true;
			zombies.Add(player);
		}
	} catch (e) { /* ошибка не должна отменять другие обработчики */ }
});

// --- проверка победы раз в секунду ---
// Состав команд меняется по сети не мгновенно, поэтому проверяем по таймеру, а не сразу после Add.
checkTimer.OnTimer.Add(function () {
	if (state.Value !== GAME) return;
	if (humans.Count === 0 && zombies.Count > 0) endGame(zombies);
});

// --- фазы ---
mainTimer.OnTimer.Add(function () {
	switch (state.Value) {
		case WAITING: startGame(); break;
		case GAME: endGame(humans); break; // время вышло — люди выжили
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
	// если к зомби никто не пошёл, первым зомби становится случайный человек
	if (zombies.Count === 0 && humans.Count > 1) {
		const list = humans.Players;
		zombies.Add(list[Math.floor(Math.random() * list.length)]);
	}
	humans.Ui.Hint.Value = 'Продержитесь до конца времени';
	zombies.Ui.Hint.Value = 'Заразите всех людей';
	Spawns.GetContext().Enable = true;
	for (const team of [humans, zombies]) team.Spawns.Spawn();
	mainTimer.Restart(GAME_TIME);
	checkTimer.RestartLoop(1);
}

function endGame(winner) {
	if (state.Value !== GAME) return; // GameOver — ровно один раз
	state.Value = END;
	checkTimer.Stop();
	humans.Ui.Hint.Reset();
	zombies.Ui.Hint.Reset();
	Ui.GetContext().Hint.Value = winner === humans ? 'Люди выжили' : 'Зомби победили';
	const spawns = Spawns.GetContext();
	spawns.Enable = false;
	spawns.Despawn();
	Game.GameOver(winner);
	mainTimer.Restart(END_TIME);
}

startWaiting();
