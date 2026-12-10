using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;
using System.Collections.Generic;

namespace PixelCombats.Api.RoomServer.Services.Players
{
	/// <summary>
	/// сервис для работы с игроками
	/// </summary>
	[ScriptObject("Players", ScriptModuleNames.ROOM_API)]
	public interface IPlayersService : IEnumerable<IPlayerApi>
	{
		/// <summary>
		/// количество игроков в комнате
		/// </summary>
		int Count { get; }
		/// <summary>
		/// возвращает всех игроков в комнате
		/// <para>Не рекомендуется использовать каждый раз в цикле. Выностие за цикл</para>
		/// </summary>
		IPlayerApi[] All { get; }
		/// <summary>
		/// максимум игроков в комнате
		/// </summary>
		int MaxCount { get; }
		/// <summary>
		/// наименьшая версия клиента (число минора, 1.741 → 741) среди игроков в комнате
		/// <para>0, если в комнате нет игроков или версия хотя бы одного неизвестна</para>
		/// <para>значение считается при каждом чтении: после входа или выхода игрока оно может измениться</para>
		/// <para>с версии клиента: следующая после 1.802; в старом клиенте свойства нет (undefined)</para>
		/// </summary>
		int MinClientVersion { get; }

		/// <summary>
		/// возвращает объект, для работы с игроком или null
		/// </summary>
		/// <param name="playerId">ID игрока</param>
		IPlayerApi Get(string playerId);
		/// <summary>
		/// позволяет получить игрока по его внутрикомнатному ID
		/// <para>работает быстрее чем получение по обычному ID игрока, однако внутрикомнатный ID всегда разный</para>
		/// </summary>
		/// <param name="roomId">внутрикомнатный ID</param>
		IPlayerApi GetByRoomId(int roomId);

		/// <summary>
		/// если подключился игрок
		/// </summary>
		ApiEvent<IPlayerApi, IPlayersService> OnPlayerConnected { get; }
		/// <summary>
		/// если игрок отключился
		/// </summary>
		ApiEvent<IPlayerApi, IPlayersService> OnPlayerDisconnected { get; }
	}
}