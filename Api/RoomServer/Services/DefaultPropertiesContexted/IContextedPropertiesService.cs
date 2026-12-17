using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;
using PixelCombats.Api.RoomServer.Interfaces;

namespace PixelCombats.Api.RoomServer.Services.DefaultPropertiesContexted
{
	/// <summary>
	/// типы скинов
	/// </summary>
	public enum SkinTypes : int
	{
		/// <summary>
		/// стандартный скин
		/// </summary>
		Default = 0,
		/// <summary>
		/// зомби
		/// </summary>
		Zombie = 1,
		/// <summary>
		/// заключенный
		/// </summary>
		Prizoner = 2
	}

	/// <summary>
	/// типы инвентарей
	/// </summary>
	public enum InventoryTypes
	{
		/// <summary>
		/// стандартный инвентарь
		/// </summary>
		Default = 0,
		/// <summary>
		/// зомби
		/// </summary>
		Zombie = 1,
		/// <summary>
		/// зомби-подрывник: подрыв цепью (слот Main), бросок блока (Secondary), руки (Melee), блоки (Build)
		/// <para>клиенты до уровня API 2 этого значения не знают: проверяйте room.GameMode.ClientApiLevel >= 2 перед записью</para>
		/// </summary>
		ZombieBomber = 2,
		/// <summary>
		/// зомби-плевун: бросок блока (Secondary), руки (Melee), кислотный плевок (Explosive, 8 зарядов), блоки (Build)
		/// <para>клиенты до уровня API 2 этого значения не знают: проверяйте room.GameMode.ClientApiLevel >= 2 перед записью</para>
		/// </summary>
		ZombieSpitter = 3,
		/// <summary>
		/// зомби-прыгун: бросок блока (Secondary), руки (Melee), блоки (Build); высоту прыжка режим задаёт через JumpHeightMul
		/// <para>клиенты до уровня API 2 этого значения не знают: проверяйте room.GameMode.ClientApiLevel >= 2 перед записью</para>
		/// </summary>
		ZombieJumper = 4,
		/// <summary>
		/// базовый зомби Infection v2: как <see cref="Zombie"/>, но нож бьёт раз в 0,45 с (псевдоним ножа 44; урон 75 тот же).
		/// Другие режимы с <see cref="Zombie"/> не меняются (баланс скоростью удара — только в Infection v2)
		/// <para>клиенты до этой версии значения не знают — режим пишет его только при room.GameMode.ClientApiLevel >= 2</para>
		/// </summary>
		ZombieBase = 5
	}

	/// <summary>
	/// скорость строительства
	/// </summary>
	public enum BuildSpeedTypes
	{
		/// <summary>
		/// скорость строительства по умолчанию
		/// </summary>
		Default = 1,
		/// <summary>
		/// скорость строительства х2
		/// </summary>
		X2 = 2,
		/// <summary>
		/// скорость строительства х3
		/// </summary>
		X3 = 3
	}

	/// <summary>
	/// кого игрок видит сквозь стены карты: вблизи — контур тела, над головой — стрелка, ник и оружие в руках, на любом расстоянии
	/// </summary>
	public enum SeeThroughWallsTypes
	{
		/// <summary>
		/// только союзников — свою команду, если в комнате не меньше двух команд (по умолчанию). Цвет — по цвету команды
		/// </summary>
		Allies = 0,
		/// <summary>
		/// союзников и всех остальных игроков (например, зомби видят живых); остальные — красным
		/// </summary>
		AlliesAndEnemies = 1,
		/// <summary>
		/// никого
		/// </summary>
		Nobody = 2,
		/// <summary>
		/// только чужих (красным), своих не подсвечивать; в комнате с одной командой — всех остальных
		/// <para>пример, зомби видят живых: infected.ContextedProperties.SeeThroughWalls.Value = 3</para>
		/// <para>клиенты до уровня API 2 примут 3 как Allies: проверяйте room.GameMode.ClientApiLevel >= 2</para>
		/// </summary>
		Enemies = 3
	}
	/// <summary>
	/// контекст стандартных контекстных свойств
	/// </summary>
	public interface IContextedPropertiesContext
	{
		/// <summary>
		/// тип скина
		/// </summary>
		IApiProp<SkinTypes, IContextedPropertiesContext> SkinType { get; }
		/// <summary>
		/// тип инвентаря
		/// </summary>
		IApiProp<InventoryTypes, IContextedPropertiesContext> InventoryType { get; }
		/// <summary>
		/// максимальный запас HP
		/// </summary>
		IApiProp<float, IContextedPropertiesContext> MaxHp { get; }
		/// <summary>
		/// скорость строительства блоками
		/// </summary>
		IApiProp<BuildSpeedTypes, IContextedPropertiesContext> BuildSpeed { get; }
		/// <summary>
		/// количество строительных блоков на старте (после спавна или пополнения боекомплекта)
		/// <para>если заданы бесконечные блоки то не учитывается</para>
		/// </summary>
		IApiProp<int, IContextedPropertiesContext> StartBlocksCount { get; }
		/// <summary>
		/// кого игрок видит сквозь стены карты; свойство смотрящего — задаётся комнате, команде или игроку
		/// <para>пример, зомби видят живых: infected.ContextedProperties.SeeThroughWalls.Value = 1</para>
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<SeeThroughWallsTypes, IContextedPropertiesContext> SeeThroughWalls { get; }
		/// <summary>
		/// до какого расстояния (м) от игрока бойцы сквозь стены обведены контуром; дальше — только стрелка. По умолчанию 15.
		/// <para>пример, зомби видят живых через всю карту: infected.ContextedProperties.SeeThroughWallsDistance.Value = 1000</para>
		/// <para>вблизи (до 15 м) контур со свечением, дальше — тонкая линия</para>
		/// </summary>
		IApiProp<float, IContextedPropertiesContext> SeeThroughWallsDistance { get; }
		/// <summary>
		/// контур бойцов сквозь стены (по умолчанию да); нет — только стрелки и подписи
		/// </summary>
		IApiProp<bool, IContextedPropertiesContext> SeeThroughWallsOutline { get; }
		/// <summary>
		/// стрелка, оружие и ник над бойцами сквозь стены (по умолчанию да); нет — только контур, ник — по обычному правилу
		/// (виден и ближе 15 м)
		/// </summary>
		IApiProp<bool, IContextedPropertiesContext> SeeThroughWallsArrows { get; }
		/// <summary>
		/// имя зоны (AreaService), внутри которой игрок видит чужих сквозь стены — только красным контуром, без стрелки,
		/// оружия и ника над головой; союзники — как раньше (SeeThroughWalls*). Пустая строка (по умолчанию) — выключено.
		/// Свойство смотрящего — задаётся комнате, команде или игроку. Чужой — тот, кто не союзник по правилу SeeThroughWalls
		/// (в комнате с одной командой — все остальные). Боец внутри, если клетка его ног, тела или головы входит в один из
		/// диапазонов зоны (начало включительно, конец — нет); выходит, когда отошёл от диапазона больше чем на 0,5 м.
		/// Контур виден на любом расстоянии; SeeThroughWallsDistance, SeeThroughWallsOutline и SeeThroughWallsArrows на таких
		/// бойцов не действуют. Если чужой и так виден по SeeThroughWalls (AlliesAndEnemies, Enemies) — действует прежнее правило.
		/// Несуществующая зона или зона без диапазонов — никого. Клиент проверяет 10 раз в секунду, без работы в сети.
		/// Имя длиннее 64 символов — выключено.
		/// <para>пример, радар команды: team.ContextedProperties.SeeThroughWallsEnemyArea.Value = "radar_" + team.Id;
		/// AreaService.Get("radar_" + team.Id).Ranges.Add(tunnel)</para>
		/// <para>выключить: очистить диапазоны зоны (Ranges.Clear() — работает у любого хозяина) или Reset() свойства</para>
		/// <para>новый диапазон зоны (например, построен радар) клиент 5 с показывает тонкой рамкой коробки цветом своей команды,
		/// затем плавно гасит — только тем, у кого это свойство указывает на эту зону (своей команде)</para>
		/// <para>с версии после 1.802: клиенты до неё ключ пропускают — не падают и чужих не видят; проверяйте
		/// team.ContextedProperties.SeeThroughWallsEnemyArea !== undefined перед записью</para>
		/// </summary>
		IApiProp<string, IContextedPropertiesContext> SeeThroughWallsEnemyArea { get; }
		/// <summary>
		/// множитель скорости ходьбы, бега и движения в воздухе своего игрока (по умолчанию 1). Клиент ограничивает 0.1…3
		/// <para>пример, быстрые зомби: infected.ContextedProperties.MoveSpeedMul.Value = 1.2</para>
		/// <para>применяется сразу, не ждёт возрождения; замедление зон и отравления умножается поверх</para>
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<float, IContextedPropertiesContext> MoveSpeedMul { get; }
		/// <summary>
		/// множитель высоты прыжка (по умолчанию 1; 2 — вдвое выше). Клиент ограничивает 0.25…4
		/// <para>пример, прыгун: player.ContextedProperties.JumpHeightMul.Value = 2</para>
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<float, IContextedPropertiesContext> JumpHeightMul { get; }
		/// <summary>
		/// какой из скинов зомби показывать при SkinType = 1: 0 — базовый (по умолчанию), 1 — подрывник, 2 — плевун, 3 — прыгун
		/// <para>свойство того, кто выглядит; видят все игроки</para>
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<int, IContextedPropertiesContext> ZombieLook { get; }
		/// <summary>
		/// уровень накачки: 0 — нет (по умолчанию), 1 — слабое зелёное пиксельное свечение, 2 — горящие зелёные глаза и зелёные квадратики
		/// <para>свойство того, кто выглядит; видят все игроки</para>
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<int, IContextedPropertiesContext> PumpLevel { get; }
		/// <summary>
		/// максимальная длина сообщения чата комнаты, которое может отправить игрок этого контекста (игрок → команда → комната)
		/// <para>по умолчанию 50; допустимо 20–140, значения вне диапазона приводятся к ближайшей границе</para>
		/// <para>в ленте над боем длинное сообщение показывается в 2 строки с «…», целиком — в окне «Чат комнаты»</para>
		/// <para>пример для комнаты: <c>contextedProperties.GetContext().ChatMaxLength.Value = 140</c>; старые клиенты свойства не знают — перед записью проверяйте <c>ChatMaxLength !== undefined</c></para>
		/// <para>с версии клиента 1.806 (в 1.805 свойства нет)</para>
		/// </summary>
		IApiProp<int, IContextedPropertiesContext> ChatMaxLength { get; }
		/// <summary>
		/// звуки зомби для других игроков (по умолчанию нет): хрип при беге, редкие стоны, рык при атаке.
		/// Переход false → true у живого игрока — вой заражения, слышен всем
		/// <para>клиенты до этого свойства его не знают: в режиме проверяйте, что свойство есть, перед записью</para>
		/// </summary>
		IApiProp<bool, IContextedPropertiesContext> ZombieSounds { get; }
	}

	/// <summary>
	/// контекст стандартных контекстных свойств в комнате
	/// </summary>
	public interface IRoomContextedPropertiesContext : IContextedPropertiesContext { }
	/// <summary>
	/// контекст стандартных контекстных свойств в команде
	/// </summary>
	public interface ITeamContextedPropertiesContext : IContextedPropertiesContext, ITeamContext { }
	/// <summary>
	/// контекст стандартных контекстных свойств игрока
	/// </summary>
	public interface IPlayerContextedPropertiesContext : IContextedPropertiesContext, IPlayerContext { }

	[ScriptObject("contextedProperties", ScriptModuleNames.ROOM_API)]
	public interface IContextedPropertiesService :
		IContextedService<IRoomContextedPropertiesContext, ITeamContextedPropertiesContext, IPlayerContextedPropertiesContext>
	{ }
}