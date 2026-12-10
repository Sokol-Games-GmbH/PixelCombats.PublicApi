using JavaScriptEngine.DataAnnotations;

namespace PixelCombats.Api.RoomServer.Services.Room
{
	/// <summary>
	/// сервис управления комнатой
	/// </summary>
	[ScriptObject("Room", ScriptModuleNames.ROOM_API)]
	public interface IRoomService
	{
		/// <summary>
		/// истина у хозяина комнаты: только у него действуют записи в сеть и идут таймеры режима
		/// <para>у остальных игроков ложь; при смене хозяина значение меняется само</para>
		/// <para>с версии клиента: следующая после 1.802; в старом клиенте свойства нет (undefined)</para>
		/// </summary>
		bool IsHost { get; }
		/// <summary>
		/// закрывает комнату
		/// <para>заставляет всех, кто есть в комнате выйти из нее</para>
		/// </summary>
		void Close();
		/// <summary>
		/// исполняется ли скрипт у хозяина комнаты (только хозяин может записывать свойства)
		/// <para>то же, что IsHost; оставлено для совместимости, в новых режимах используйте IsHost</para>
		/// <para>у клиентов до уровня API 2 свойства нет (undefined)</para>
		/// </summary>
		bool IsMasterClient { get; }
	}
}