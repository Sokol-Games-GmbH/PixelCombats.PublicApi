using JavaScriptEngine.DataAnnotations;
using PixelCombats.Api.RoomServer.Basic;
using PixelCombats.Api.RoomServer.Services.Players;
using System.Collections.Generic;

namespace PixelCombats.Api.RoomServer.Services.Areas.Effects
{
	/// <summary>
	/// эффект зоны: ранит, убивает, замедляет или не пускает игроков внутри зоны
	/// <para>свойства зоны — свойства комнаты; каждый клиент применяет зону к своему игроку</para>
	/// <para>записывает только хозяин комнаты; изменения за кадр уходят одним пакетом</para>
	/// </summary>
	public interface IAreaEffect
	{
		/// <summary>
		/// имя эффекта (как в AreaEffectService.Get)
		/// </summary>
		string Name { get; }
		/// <summary>
		/// зона из диапазонов, на которую действует эффект (как у AreaPlayerTriggerService); по умолчанию null
		/// </summary>
		IArea Area { get; set; }
		/// <summary>
		/// включён ли эффект (по умолчанию нет); выключенный ничего не делает
		/// </summary>
		bool Enable { get; set; }
		/// <summary>
		/// кого касается эффект: массив Team.Id; пустой (по умолчанию) — всех
		/// <para>пример: fx.Teams = [infected.Id]</para>
		/// </summary>
		string[] Teams { get; set; }
		/// <summary>
		/// «ранит»: урон раз в TickSec игроку внутри зоны (по умолчанию 0 — не ранит)
		/// </summary>
		float DamagePerTick { get; set; }
		/// <summary>
		/// период урона в секундах (по умолчанию 1; клиент — не меньше 0.25, 0 — как 1)
		/// </summary>
		float TickSec { get; set; }
		/// <summary>
		/// «замедляет»: множитель скорости внутри зоны (по умолчанию 1; 0 — как 1)
		/// </summary>
		float SlowMul { get; set; }
		/// <summary>
		/// «убивает»: мгновенная смерть при входе (по умолчанию нет)
		/// </summary>
		bool Kill { get; set; }
		/// <summary>
		/// «не пускает»: твёрдая стена для игроков из Teams, остальные проходят; пули и гранаты летят насквозь (по умолчанию нет)
		/// <para>игрок, который уже внутри при включении, проходит насквозь до выхода</para>
		/// </summary>
		bool Solid { get; set; }
		/// <summary>
		/// автор эффекта: урон и фраги засчитываются ему; null (по умолчанию) — без автора, как от среды
		/// <para>если автор вышел из комнаты — читается null</para>
		/// </summary>
		IPlayerApi Owner { get; set; }

		/// <summary>
		/// данные эффекта изменились (пришли по сети)
		/// </summary>
		ApiEvent<IAreaEffect> OnData { get; }
	}

	/// <summary>
	/// сервис эффектов зон (только комната)
	/// <para>есть только у клиентов уровня API 2 и выше: import * as room from 'pixel_combats/room'; typeof room.AreaEffectService !== 'undefined'</para>
	/// </summary>
	[ScriptObject("AreaEffectService", ScriptModuleNames.ROOM_API)]
	public interface IAreaEffectService : IEnumerable<IAreaEffect>
	{
		/// <summary>
		/// все эффекты
		/// </summary>
		IAreaEffect[] All { get; }
		/// <summary>
		/// эффект по имени; создаётся при первом обращении
		/// </summary>
		/// <param name="name">имя эффекта</param>
		IAreaEffect Get(string name);

		/// <summary>
		/// эффект создан или его данные изменились
		/// </summary>
		ApiEvent<IAreaEffect, IAreaEffectService> OnEffect { get; }
	}
}
