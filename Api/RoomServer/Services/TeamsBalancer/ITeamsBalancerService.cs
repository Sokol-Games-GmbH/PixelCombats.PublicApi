using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;

namespace PixelCombats.Api.RoomServer.Services.TeamsBalancer
{
	/// <summary>
	/// Определяет баланс команд в игре
	/// </summary>
	[ScriptObject("TeamsBalancer", ScriptModuleNames.ROOM_API)]
	public interface ITeamsBalancerService
	{
		/// <summary>
		/// если true то будет всегда балансировать автоматически
		/// </summary>
		bool IsAutoBalance { get; set; }
		/// <summary>
		/// максимальная разница игроков.
		/// <para>по умолчанию 1 и если 0 то не работает</para>
		/// </summary>
		uint MaxPlayerDifference { get; set; }
		/// <summary>
		/// Выравнивает команды по явному вызову хозяина комнаты. В бою действуют обычные пороги,
		/// без ожидания перекоса; в последнюю минуту и при недостоверном таймере переносов нет.
		/// <para>С версии клиента 1.805: в фазе главного таймера короче 120 секунд или без запущенного
		/// главного таймера сразу переносит столько игроков, сколько нужно для MaxPlayerDifference.
		/// Сначала погибших, затем живых; уже перенесённых в этой фазе пропускает (без таймера — за последние 180 секунд).
		/// Режим сам отвечает за выбор фазы: не вызывайте в овертайме, решающем раунде или на итогах.</para>
		/// </summary>
		void BalanceTeams();

		/// <summary>
		/// сменился флаг автобаланса
		/// </summary>
		ApiEvent<ITeamsBalancerService> OnIsAutoBalance { get; }
		/// <summary>
		/// если изменилась максимальная разница в командах
		/// </summary>
		ApiEvent<ITeamsBalancerService> OnMaxPlayerDifference { get; }
		/// <summary>
		/// после балансировки команд
		/// </summary>
		ApiEvent<ITeamsBalancerService> OnBalanceTeams { get; }
	}
}