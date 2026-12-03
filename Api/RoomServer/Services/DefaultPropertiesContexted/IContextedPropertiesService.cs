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
		Zombie = 1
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
		Nobody = 2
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