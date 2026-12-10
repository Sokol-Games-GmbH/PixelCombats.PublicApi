using JavaScriptEngine.DataAnnotations;
using PixelCombats.DTO.Room.GameMode;

namespace PixelCombats.Api.RoomServer.Services.GameMode
{
	/// <summary>
	/// хранит значения параметров игрового режима
	/// </summary>
	[ScriptObject("GameMode", ScriptModuleNames.ROOM_API)]
	public interface IGameModeService
	{
		/// <summary>
		/// текущий игровой режим
		/// </summary>
		GameModeMeta Value { get; }
		/// <summary>
		/// значения параметров
		/// </summary>
		GameModeParametersValues Parameters { get; }
		/// <summary>
		/// уровень API клиента, на котором исполняется скрипт (у хозяина комнаты). 2 — есть MoveSpeedMul/JumpHeightMul,
		/// ZombieLook/PumpLevel/ZombieSounds, Spawns.AutoRespawn, Inventory.Hurt, AreaEffectService,
		/// SeeThroughWalls = 3 (Enemies) и InventoryType 2..4
		/// <para>у клиентов до этого свойства его нет (undefined): проверка (room.GameMode.ClientApiLevel|0) >= 2</para>
		/// </summary>
		int ClientApiLevel { get; }
	}
}