// Пример режима Pixel Combats: двери из блоков, которые автор карты расставляет только зонами с тегами.
// Кнопка — зона с тегом `knopka` и именем `<тег двери>@<id блока>` (например `dver@1`),
// проём — одна или несколько зон с тегом двери (`dver`). Координат в скрипте нет.
import * as roomApi from 'pixel_combats/room';
import { Teams, Spawns, Properties, Timers, Map, AreaService, AreaPlayerTriggerService, MapEditor } from 'pixel_combats/room';
import { Color } from 'pixel_combats/basic';
import { log } from 'pixel_combats/debug';

// --- настройки ---
const BUTTON_TAG = 'knopka';                 // тег зоны-кнопки
const HINT = 'Открыть / закрыть дверь';      // подсказка у прицела (до 48 символов)
const MAX_INTERACTS = 32;                    // столько интерактивов можно в комнате
const MAX_NAME = 32;                         // длина имени интерактива
const COOLDOWN_MS = 1000;                    // пауза между переключениями одной двери
const SCAN_SECONDS = 5;                      // как часто искать кнопки, пока карта догружается

// Служба Interact есть с клиента 1.805. У хозяина со старым клиентом её нет:
// берём через пространство имён, чтобы получить undefined, а не ошибку импорта.
const Interact = roomApi.Interact;
const hasInteract = Interact !== undefined && Interact !== null;

// --- простая песочница: одна команда, появление ---
Teams.Add('Players', 'Teams/Blue', new Color(0, 0, 1, 0));
const players = Teams.Get('Players');
players.Spawns.SpawnPointsGroups.Add(1);
Spawns.GetContext().RespawnTime.Value = 3;
Teams.OnRequestJoinTeam.Add(function (player, team) { team.Add(player); });
Teams.OnPlayerChangeTeam.Add(function (player) { player.Spawns.Spawn(); });

// --- двери ---
const roomProps = Properties.GetContext();
const doors = {};    // тег двери → { tag, blockId, areas, inside, state, last }
const buttons = {};  // имя зоны-кнопки → true (уже подключена или пропущена навсегда)
let interactCount = 0;

// `dver@1` или `dver@1@2` (хвост после второго @ — чтобы у одной двери было несколько кнопок: имена зон уникальны)
function parseButtonName(name) {
	const m = /^([^@]+)@(\d{1,5})(@.*)?$/.exec(name || '');
	if (!m) return null;
	const blockId = Number(m[2]);
	if (blockId < 1 || blockId > 65535) return null; // 0 стёр бы проём, а не закрыл; больше — не id блока
	return { tag: m[1], blockId: blockId };
}

function getDoor(tag, blockId) {
	let door = doors[tag];
	if (door) {
		if (door.blockId !== blockId) log.Warn('двери ' + tag + ': у кнопок разные id блока, беру ' + door.blockId);
		return door;
	}
	const areas = AreaService.GetByTag(tag);
	if (areas.length === 0) return null; // зоны двери ещё не пришли или их нет — попробуем при следующем поиске
	// кто стоит в проёме: триггер настраиваем один раз, на нажатиях его не трогаем
	const inside = AreaPlayerTriggerService.Get('door_' + tag);
	inside.Tags = [tag];
	inside.Enable = true;
	door = {
		tag: tag,
		blockId: blockId,
		areas: areas,
		inside: inside,
		// состояние одно на комнату: свойство комнаты переживает смену хозяина и одинаково у всех
		state: roomProps.Get('Door_' + tag),
		last: 0
	};
	doors[tag] = door;
	// новая комната: дверь закрыта, если в проёме никого (запишет только хозяин)
	if (door.state.Value === null || door.state.Value === undefined) setDoor(door, inside.Count > 0);
	return door;
}

function setDoor(door, open) {
	door.state.Value = open;
	const fresh = AreaService.GetByTag(door.tag); // части проёма могли догрузиться позже
	if (fresh.length > 0) door.areas = fresh;
	for (let i = 0; i < door.areas.length; ++i) MapEditor.SetBlock(door.areas[i], open ? 0 : door.blockId);
}

function toggle(door) {
	const now = Date.now();
	if (now - door.last < COOLDOWN_MS) return;
	if (door.state.Value === true) {
		if (door.inside.Count > 0) return; // в проёме кто-то стоит: блок выкинул бы его на крышу двери
		setDoor(door, false);
	} else {
		setDoor(door, true);
	}
	door.last = now;
}

function setupButton(area) {
	const name = area.Name;
	if (buttons[name]) return;
	const parsed = parseButtonName(name);
	if (!parsed) {
		buttons[name] = true;
		log.Warn('кнопка ' + name + ': имя должно быть вида <тег двери>@<id блока>, пропускаю');
		return;
	}
	const door = getDoor(parsed.tag, parsed.blockId);
	if (!door) return; // нет зоны двери: не помечаем, вдруг она догрузится

	if (!hasInteract) {
		// старый хозяин: дверь переключается входом в зону кнопки
		const t = AreaPlayerTriggerService.Get('btn_' + name);
		t.Area = area;
		t.Enable = true;
		t.OnEnter.Add(function () { toggle(door); });
		buttons[name] = true;
		return;
	}
	if (name.length > MAX_NAME || interactCount >= MAX_INTERACTS) {
		buttons[name] = true;
		log.Warn('кнопка ' + name + ': имя длиннее ' + MAX_NAME + ' или кнопок больше ' + MAX_INTERACTS + ', пропускаю');
		return;
	}
	let item;
	try {
		item = Interact.Get(name);
	} catch (e) {
		buttons[name] = true;
		log.Warn('кнопка ' + name + ': ' + e);
		return;
	}
	interactCount++;
	// пишет только хозяин; одинаковое значение повторно в сеть не уходит
	item.Area = area;
	item.Hint = HINT;
	item.Enable = true;
	item.OnUse.Add(function () { toggle(door); });
	buttons[name] = true;
}

function scan() {
	const list = AreaService.GetByTag(BUTTON_TAG);
	for (let i = 0; i < list.length; ++i) {
		try {
			setupButton(list[i]);
		} catch (e) {
			buttons[list[i].Name] = true;
			log.Warn('кнопка ' + list[i].Name + ' пропущена: ' + e);
		}
	}
}

// Зоны карты приходят не сразу: ищем при запуске, после загрузки карты и ещё раз время от времени.
scan();
Map.OnLoad.Add(scan);
const scanTimer = Timers.GetContext().Get('DoorsScan');
scanTimer.OnTimer.Add(scan);
scanTimer.RestartLoop(SCAN_SECONDS);
