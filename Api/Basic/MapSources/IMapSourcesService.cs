using PixelCombats.DTO.Room.Map;
using System.Collections.Generic;

namespace PixelCombats.Api.Basic.MapSources
{
	/// <summary>
	/// сервис источников карт
	/// </summary>
	public interface IMapSourcesService
	{
		/// <summary>
		/// все возможные источники карт (дефолтные карты и заготовки для строительства вместе)
		/// </summary>
		List<MapMeta> AllMapSources { get; }
	}
}