using System;
using System.Runtime.ExceptionServices;

namespace PixelCombats.Api.RoomServer.Basic
{
	/// <summary>
	/// единая точка вызова обработчиков режима (JS) из C#: <see cref="ApiEvent"/>, <see cref="ApiFunc{T1,TRes}"/>, слушатели свойств.
	/// <para>- каждый обработчик многоадресного делегата вызывается отдельно в своём try/catch: упавший не глушит соседних;</para>
	/// <para>- вложенность входов в JS ограничена <see cref="MaxDepth"/>: глубже — лог и пропуск обработчика;</para>
	/// <para>- перед внешним входом в JS (вложенность 0) вызывается <see cref="BeforeOuterCall"/>
	/// (хост ставит туда Engine.Constraints.Reset, когда включены лимиты времени/операций).</para>
	/// Это не член API режимов: нет [ScriptAllowed] и интерфейса, JS этот класс не видит.
	/// Крючки ставит хост комнаты (RoomScriptingInstaller). Если <see cref="OnError"/> не задан,
	/// соседние обработчики всё равно вызываются, а первая ошибка бросается дальше после них (как раньше, без хоста).
	/// </summary>
	public static class ScriptCallGuard
	{
		/// <summary>
		/// наибольшая вложенность входов в JS (обработчик поднял событие, его обработчик поднял ещё одно...)
		/// </summary>
		public const int MaxDepth = 8;

		/// <summary>
		/// вызывается перед внешним входом в JS (вложенность 0); хост сбрасывает здесь счётчики ограничений движка
		/// </summary>
		public static Action BeforeOuterCall;
		/// <summary>
		/// куда сообщать об ошибке обработчика: (где, исключение). Пропуск по вложенности приходит сюда же с <see cref="ScriptCallDepthException"/>
		/// </summary>
		public static Action<string, Exception> OnError;

		[ThreadStatic]
		static int s_Depth;

		/// <summary>
		/// текущая вложенность входов в JS
		/// </summary>
		public static int Depth => s_Depth;

		/// <summary>
		/// снять крючки хоста и обнулить вложенность (выход из комнаты, тесты)
		/// </summary>
		public static void Clear()
		{
			BeforeOuterCall = null;
			OnError = null;
			s_Depth = 0;
		}

		/// <summary>
		/// вход в JS: false — вложенность исчерпана, вызывать нельзя (об этом уже сообщено). При true обязательно <see cref="Exit"/>
		/// </summary>
		public static bool Enter(string where)
		{
			if (s_Depth >= MaxDepth) {
				OnError?.Invoke(where, new ScriptCallDepthException(where, MaxDepth));
				return false;
			}
			if (s_Depth == 0) BeforeOuterCall?.Invoke();
			s_Depth++;
			return true;
		}

		/// <summary>
		/// выход из JS после <see cref="Enter"/>
		/// </summary>
		public static void Exit()
		{
			if (s_Depth > 0) s_Depth--;
		}

		/// <summary>
		/// сообщить об ошибке обработчика. true — ошибку забрал хост, false — хоста нет, бросать дальше
		/// </summary>
		static bool Report(string where, Exception e)
		{
			var sink = OnError;
			if (sink == null) return false;
			try {
				sink(where, e);
			}
			catch {
				// ошибка в самом журнале не должна ронять вызов
			}
			return true;
		}

		static void Rethrow(Exception first)
		{
			if (first != null) ExceptionDispatchInfo.Capture(first).Throw();
		}

		// ---- события: каждый обработчик отдельно ----

		public static void InvokeEach(Action handlers, bool script, string where)
		{
			if (handlers == null) return;
			Exception first = null;
			foreach (var d in handlers.GetInvocationList()) {
				if (script && !Enter(where)) continue;
				try {
					((Action) d)();
				}
				catch (Exception e) {
					if (!Report(where, e) && first == null) first = e;
				}
				finally {
					if (script) Exit();
				}
			}
			Rethrow(first);
		}

		public static void InvokeEach<T>(Action<T> handlers, T param, bool script, string where)
		{
			if (handlers == null) return;
			Exception first = null;
			foreach (var d in handlers.GetInvocationList()) {
				if (script && !Enter(where)) continue;
				try {
					((Action<T>) d)(param);
				}
				catch (Exception e) {
					if (!Report(where, e) && first == null) first = e;
				}
				finally {
					if (script) Exit();
				}
			}
			Rethrow(first);
		}

		public static void InvokeEach<T1, T2>(Action<T1, T2> handlers, T1 param1, T2 param2, bool script, string where)
		{
			if (handlers == null) return;
			Exception first = null;
			foreach (var d in handlers.GetInvocationList()) {
				if (script && !Enter(where)) continue;
				try {
					((Action<T1, T2>) d)(param1, param2);
				}
				catch (Exception e) {
					if (!Report(where, e) && first == null) first = e;
				}
				finally {
					if (script) Exit();
				}
			}
			Rethrow(first);
		}

		public static void InvokeEach<T1, T2, T3>(Action<T1, T2, T3> handlers, T1 param1, T2 param2, T3 param3, bool script, string where)
		{
			if (handlers == null) return;
			Exception first = null;
			foreach (var d in handlers.GetInvocationList()) {
				if (script && !Enter(where)) continue;
				try {
					((Action<T1, T2, T3>) d)(param1, param2, param3);
				}
				catch (Exception e) {
					if (!Report(where, e) && first == null) first = e;
				}
				finally {
					if (script) Exit();
				}
			}
			Rethrow(first);
		}

		// ---- функции: одно значение ----

		/// <summary>
		/// вызвать функцию; false — ошибка (сообщена хосту) или пропуск по вложенности, <paramref name="result"/> = default.
		/// Многоадресная функция вызывается целиком (значение — от последнего обработчика, как у обычного делегата)
		/// </summary>
		public static bool TryCall<T, TRes>(Func<T, TRes> func, T param, bool script, string where, out TRes result)
		{
			result = default;
			if (func == null) return false;
			if (script && !Enter(where)) return false;
			try {
				result = func(param);
				return true;
			}
			catch (Exception e) {
				if (!Report(where, e)) throw;
				result = default;
				return false;
			}
			finally {
				if (script) Exit();
			}
		}
	}

	/// <summary>
	/// обработчик пропущен: слишком глубокая вложенность вызовов JS
	/// </summary>
	public sealed class ScriptCallDepthException : Exception
	{
		public ScriptCallDepthException(string where, int maxDepth)
			: base($"{where}: вложенность вызовов обработчиков режима больше {maxDepth}, обработчик пропущен") { }
	}
}
