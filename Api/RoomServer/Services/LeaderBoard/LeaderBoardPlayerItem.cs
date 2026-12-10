using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Interfaces;
using PixelCombats.Api.RoomServer.Services.Players;

namespace PixelCombats.Api.RoomServer.Services.LeaderBoard
{
	/// <summary>
	/// элемент лидерборда для игроков
	/// <para>Виден из JS (Player, Weight) с версии: следующая после 1.802. Раньше не было [ScriptAllowed],
	/// и LeaderBoard.GetPlayers()[i].Weight в JS был undefined.</para>
	/// </summary>
	[ScriptAllowed]
	public struct LeaderBoardPlayerItem: IPlayerContext
	{
		/// <summary>
		/// игрок
		/// </summary>
		public IPlayerApi Player { get; set; }
		/// <summary>
		/// какой вес у игрока в лидерборде
		/// </summary>
		public int Weight;
	}
}