using System;
using JavaScriptEngine.DataAnnotations;

namespace PixelCombats.Api.RoomServer.Basic
{
	/// <summary>
	/// описывает функцию, которая возвращает значение в апи
	/// </summary>
	/// <typeparam name="T1">тип агрумента</typeparam>
	/// <typeparam name="TRes">тип результата</typeparam>
	[ScriptAllowed]
	public class ApiFunc<T1,TRes>
	{
		public event Func<T1, TRes> Func;
		event Func<object, object> FuncObj;

		public void Set(Func<object, object> action)
		{
			FuncObj = action;
		}
		public void Remove()
		{
			FuncObj = null;
		}
		/// <summary>
		/// выполняет функцию, которая задана в делегатах
		/// </summary>
		/// <param name="param1">аргумент функции</param>
		/// <returns>если есть подписка через <see cref="Set"/>, то вернет ее значение, если нет то <see cref="Func"/>, а если и ее нет то <see cref="default(TRes)"/></returns>
		public TRes Invoke(T1 param1)
		{
			if (FuncObj != null) {
				// вызов JS через ScriptCallGuard: ошибка обработчика — лог и default, а не исключение в код игры
				if (!ScriptCallGuard.TryCall<object, object>(FuncObj, param1, true, "ApiFunc", out var obj)) return default;
				if (obj?.GetType() == typeof(double)) {
					var resDouble = (double) obj;
					var resType = typeof(TRes);
					if (resType == typeof(int)) return (TRes)(object)Convert.ToInt32(resDouble);
					if (resType == typeof(float)) return (TRes) (object) (float) resDouble;
					return (TRes) obj;
				}

				if (obj is TRes res) return res;
				return default;
			}
			if (Func != null) return ScriptCallGuard.TryCall(Func, param1, false, "ApiFunc", out var funcRes) ? funcRes : default;
			return default;
		}
	}
}