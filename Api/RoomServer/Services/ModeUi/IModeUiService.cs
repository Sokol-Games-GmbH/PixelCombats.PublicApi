using System;
using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;
using PixelCombats.Api.RoomServer.Services.Players;

namespace PixelCombats.Api.RoomServer.Services.ModeUi
{
	/// <summary>Личное окно режима. Правила и результат действия определяет хозяин комнаты.</summary>
	[ScriptObject("ModeUi", ScriptModuleNames.ROOM_API)]
	public interface IModeUiService
	{
		/// <summary>Подключите один раз на каждом клиенте. У хозяина обработчик получает игрока, которому нужно обновить окно.</summary>
		void WatchView(Action<object> handler);
		/// <summary>Хозяин заменяет окно игрока. Пустая строка скрывает его. Возвращает false, если данные не приняты.</summary>
		bool TrySetView(IPlayerApi player, string viewJson);
		/// <summary>У хозяина: игрок, номер запроса, ключ действия. Проверьте условия перед применением.</summary>
		ApiEvent<IPlayerApi, string, string> OnAction { get; }
		/// <summary>В обработчике подтвердите запрос и передайте обновлённое окно. Пустой ключ ошибки означает успех. Возвращает false, если ответ не принят.</summary>
		bool TryResolve(IPlayerApi player, string requestId, string errorKey, string viewJson);
	}
}
