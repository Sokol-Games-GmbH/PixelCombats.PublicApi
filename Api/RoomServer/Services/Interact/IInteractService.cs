using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;
using PixelCombats.Api.RoomServer.Services.Areas;
using PixelCombats.Api.RoomServer.Services.Players;

namespace PixelCombats.Api.RoomServer.Services.Interact
{
	/// <summary>
	/// интерактив: место на карте, где игрок может нажать «Использовать» (клавиша E на ПК, кнопка «Use» под прицелом на телефоне)
	/// <para>каждый клиент сам, без сети, проверяет «я стою в зоне» и показывает подсказку у прицела и кнопку</para>
	/// <para>нажатие уходит хозяину; хозяин проверяет (жив, в зоне с допуском 1 блок, включён, прошло 0,5 с с прошлого нажатия
	/// этого интерактива) и только тогда поднимает <see cref="OnUse"/></para>
	/// <para>с версии клиента: 1.805; у старого клиента нет ни подсказки, ни кнопки — дайте ему запасной путь (зону)</para>
	/// </summary>
	public interface IInteractable
	{
		/// <summary>
		/// имя интерактива (то, что передали в <see cref="IInteractService.Get"/>)
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		string Name { get; }
		/// <summary>
		/// зона, в которой надо стоять, чтобы нажать; null — интерактив нигде не работает
		/// <para>хранится имя зоны; диапазоны задаются как обычно через <see cref="IArea.Ranges"/></para>
		/// <para>записывает только хозяин; у остальных запись молча ничего не делает</para>
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		IArea Area { get; set; }
		/// <summary>
		/// текст у прицела для того, кто стоит в зоне (как есть, без перевода); не длиннее 48 символов — длиннее обрезается,
		/// переводы строк заменяются пробелом
		/// <para>записывает только хозяин</para>
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		string Hint { get; set; }
		/// <summary>
		/// включён ли интерактив; по умолчанию false. Выключенный не показывает подсказку и кнопку, хозяин отклоняет нажатия
		/// <para>записывает только хозяин</para>
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		bool Enable { get; set; }
		/// <summary>
		/// игрок нажал «Использовать» в зоне этого интерактива; срабатывает только у хозяина и только после проверок
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		ApiEvent<IPlayerApi> OnUse { get; }
	}

	/// <summary>
	/// служба интерактивов: кнопка «Использовать» в зоне (двери, рычаги, лифты)
	/// <para>состояние интерактивов хранится в свойствах комнаты, его видят все клиенты, пишет только хозяин</para>
	/// <para>не больше 32 интерактивов в комнате</para>
	/// <para>с версии клиента: 1.805; в старом клиенте службы нет (undefined)</para>
	/// </summary>
	[ScriptObject("Interact", ScriptModuleNames.ROOM_API)]
	public interface IInteractService
	{
		/// <summary>
		/// возвращает интерактив по имени; если его нет — создаёт выключенный и пустой
		/// <para>имя — от 1 до 32 символов; 33-й новый интерактив в комнате — ошибка</para>
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		/// <param name="name">имя интерактива</param>
		IInteractable Get(string name);

		/// <summary>
		/// игрок нажал «Использовать» в зоне любого интерактива (после проверок хозяина); только у хозяина
		/// <para>срабатывает после <see cref="IInteractable.OnUse"/> этого интерактива</para>
		/// <para>с версии клиента: 1.805</para>
		/// </summary>
		ApiEvent<IInteractable, IPlayerApi> OnUse { get; }
	}
}
