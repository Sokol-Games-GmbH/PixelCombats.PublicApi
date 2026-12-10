using JavaScriptEngine.DataAnnotations;
using System;

namespace PixelCombats.Api.RoomServer.Basic
{
	[ScriptAllowed]
	public sealed class ApiEvent
	{
		public event Action Event;

		public void Add(Action action)
		{
			Event += action;
		}
		public void Remove(Action action)
		{
			Event -= action;
		}
		public void Invoke()
		{
			// каждый обработчик отдельно: упавший не глушит соседних (ScriptCallGuard)
			ScriptCallGuard.InvokeEach(Event, true, "ApiEvent");
		}
	}
	[ScriptAllowed]
	public sealed class ApiEvent<T>
	{
		public event Action<T> Event;
		event Action<object> EventObj;

		public void Add(Action<object> action)
		{
			EventObj += action;
		}
		public void Remove(Action<object> action)
		{
			EventObj -= action;
		}
		public void Invoke(T param)
		{
			ScriptCallGuard.InvokeEach(Event, param, false, "ApiEvent<T>");
			ScriptCallGuard.InvokeEach<object>(EventObj, param, true, "ApiEvent<T>");
		}
	}
	[ScriptAllowed]
	public sealed class ApiEvent<T1, T2>
	{
		public event Action<T1, T2> Event;
		event Action<object, object> EventObj;

		public void Add(Action<object, object> action)
		{
			EventObj += action;
		}
		public void Remove(Action<object, object> action)
		{
			EventObj -= action;
		}
		public void Invoke(T1 param1, T2 param2)
		{
			ScriptCallGuard.InvokeEach(Event, param1, param2, false, "ApiEvent<T1,T2>");
			ScriptCallGuard.InvokeEach<object, object>(EventObj, param1, param2, true, "ApiEvent<T1,T2>");
		}
	}
	[ScriptAllowed]
	public sealed class ApiEvent<T1, T2, T3>
	{
		public event Action<T1, T2, T3> Event;
		event Action<object, object, object> EventObj;

		public void Add(Action<object, object, object> action)
		{
			EventObj += action;
		}
		public void Remove(Action<object, object, object> action)
		{
			EventObj -= action;
		}
		public void Invoke(T1 param1, T2 param2, T3 param3)
		{
			ScriptCallGuard.InvokeEach(Event, param1, param2, param3, false, "ApiEvent<T1,T2,T3>");
			ScriptCallGuard.InvokeEach<object, object, object>(EventObj, param1, param2, param3, true, "ApiEvent<T1,T2,T3>");
		}
	}
}