using JavaScriptEngine.DataAnnotations;
using PixelCombats.Annotation;
using PixelCombats.Api.Basic.Structures.Math;
using PixelCombats.Api.RoomServer.Basic;
using PixelCombats.Api.RoomServer.Services.Players;
using System;

namespace PixelCombats.Api.RoomServer.Services.Bots
{
	/// <summary>
	/// бот
	/// </summary>
	public interface IBot
	{
		/// <summary>
		/// ID бота
		/// </summary>
		int Id { get; }
		/// <summary>
		/// позиция бота
		/// </summary>
		Vector3 Position { get; set; }
		/// <summary>
		/// вращение бота
		/// </summary>
		Vector2 Rotation { get; set; }
		/// <summary>
		/// ID оружия или 0, если его нет
		/// </summary>
		ushort WeaponId { get; set; }
		/// <summary>
		/// атакует ли бот
		/// </summary>
		bool Attack { get; set; }
		/// <summary>
		/// id скина бота
		/// </summary>
		byte SkinId { get; set; }
		/// <summary>
		/// направление взгляда
		/// </summary>
		Vector3 LookDirection { get; set; }
		/// <summary>
		/// если истина, то бот жив
		/// </summary>
		bool Alive { get; }
		/// <summary>
		/// Набор поведения бота. На устройстве гостя возвращает None.
		/// <para>с версии клиента 1.806</para>
		/// </summary>
		BotBehavior Behavior { get; }
		/// <summary>
		/// Текущее здоровье бота; у погибшего равно нулю.
		/// <para>с версии клиента 1.806</para>
		/// </summary>
		float Health { get; }
		/// <summary>
		/// задает точку, в которую смотрит бот
		/// </summary>
		/// <param name="lookPoint">точка, в которую смотрит</param>
		void LookAt(Vector3 lookPoint);
		/// <summary>
		/// задает позицию и вектор взгляда бота
		/// <para>предпочтительно для тех случаев, когда 2 параметра задаются одновременно, например спавн или телепорт</para>
		/// </summary>
		/// <param name="position">позиция бота</param>
		/// <param name="lookDirection">вектор взгляда бота</param>
		void SetPositionAndDirection(Vector3 position, Vector3 lookDirection);
		/// <summary>
		/// уничтожает бота
		/// </summary>
		void Destroy();
	}

	[ScriptType("HumanBotSpawnData", ScriptModuleNames.ROOM_API)]
	[ScriptAllowed]
	[Serializable]
	public class HumanBotSpawnData
	{
		[SerializeMember(1)]
		public Vector3 Position;
		[SerializeMember(2)]
		public Vector2 Rotation;
		[SerializeMember(3)]
		public ushort WeaponId;
		[SerializeMember(4)]
		public byte SkinId = 11;
		/// <summary>
		/// если задано, то вместо <see cref="Rotation"/>
		/// </summary>
		[SerializeMember(5)]
		public Vector3? LookAt;
	}
	/// <summary>
	/// Готовые наборы поведения бота.
	/// <para>с версии клиента 1.806</para>
	/// </summary>
	public enum BotBehavior
	{
		/// <summary>Обычный бот без автоматического поведения.</summary>
		None = 0,
		/// <summary>Зомби с ударом руками.</summary>
		Zombie = 1,
		/// <summary>Зомби с ножом.</summary>
		ZombieKnife = 2,
		/// <summary>Стрелок с MP5.</summary>
		Shooter = 3,
		/// <summary>Мишень: по умолчанию стоит и не стреляет.</summary>
		Target = 4,
		/// <summary>Зомби с MP5: стреляет на бегу и не отступает. С версии клиента 1.807.</summary>
		ZombieShooter = 5,
	}

	/// <summary>Занятие бота вне боя. С версии клиента 1.807.</summary>
	public enum BotDuty { None = 0, Guard = 1, Patrol = 2, Wander = 3 }

	[ScriptAllowed]
	[ScriptType("BotDuty", ScriptModuleNames.ROOM_API)]
	public static class BotDutyValues
	{
		public const BotDuty None = BotDuty.None;
		public const BotDuty Guard = BotDuty.Guard;
		public const BotDuty Patrol = BotDuty.Patrol;
		public const BotDuty Wander = BotDuty.Wander;
	}

	/// <summary>Задание для бота с автоматическим движением. С версии клиента 1.807.</summary>
	[ScriptAllowed]
	[ScriptType("BotDutyData", ScriptModuleNames.ROOM_API)]
	public sealed class BotDutyData
	{
		/// <summary>None снимает задание, Guard охраняет пост, Patrol обходит точки по порядку, Wander бродит в прямоугольнике.</summary>
		public BotDuty Kind;
		/// <summary>Координаты ног: одна точка поста, от 2 до 8 точек маршрута или два противоположных угла прямоугольника на одной высоте.</summary>
		public Vector3[] Points;
		/// <summary>Скорость вне боя. Ноль — половина боевой скорости.</summary>
		public float WalkSpeed;
		/// <summary>Остановка в точке в секундах, от 0 до 30.</summary>
		public float PauseSeconds = 2;
		/// <summary>Сколько секунд ждать после потери контакта перед возвратом, от 1 до 30.</summary>
		public float LoseContactSeconds = 5;
	}

	/// <summary>
	/// Как движется бот.
	/// <para>с версии клиента 1.806</para>
	/// </summary>
	public enum BotMove
	{
		/// <summary>Движение по правилам набора; мишень стоит.</summary>
		Auto = 0,
		/// <summary>Стоит на месте.</summary>
		Stand = 1,
		/// <summary>Прыгает на месте.</summary>
		Jump = 2,
		/// <summary>Бегает влево и вправо поперёк начального взгляда.</summary>
		Strafe = 3,
	}

	/// <summary>Значения BotBehavior для JavaScript.</summary>
	[ScriptAllowed]
	[ScriptType("BotBehavior", ScriptModuleNames.ROOM_API)]
	public static class BotBehaviorValues
	{
		public const BotBehavior None = BotBehavior.None;
		public const BotBehavior Zombie = BotBehavior.Zombie;
		public const BotBehavior ZombieKnife = BotBehavior.ZombieKnife;
		public const BotBehavior Shooter = BotBehavior.Shooter;
		public const BotBehavior Target = BotBehavior.Target;
		public const BotBehavior ZombieShooter = BotBehavior.ZombieShooter;
	}

	/// <summary>Значения BotMove для JavaScript.</summary>
	[ScriptAllowed]
	[ScriptType("BotMove", ScriptModuleNames.ROOM_API)]
	public static class BotMoveValues
	{
		public const BotMove Auto = BotMove.Auto;
		public const BotMove Stand = BotMove.Stand;
		public const BotMove Jump = BotMove.Jump;
		public const BotMove Strafe = BotMove.Strafe;
	}

	/// <summary>
	/// Настройки поведения. Получите их через Bots.CreateBehaviorData и измените нужные поля.
	/// Числа вне диапазона ограничиваются. В дробных полях NaN и бесконечность заменяются значениями набора.
	/// <para>с версии клиента 1.806</para>
	/// </summary>
	[ScriptAllowed]
	[ScriptType("BotBehaviorData", ScriptModuleNames.ROOM_API)]
	public sealed class BotBehaviorData
	{
		/// <summary>Набор поведения. None выключает поведение, не возвращая прежнее оружие.</summary>
		public BotBehavior Behavior;
		/// <summary>Максимальное здоровье: 1–1000; по умолчанию 100, у зомби с ножом 200.</summary>
		public float Health;
		/// <summary>Скорость в клетках в секунду: 0,5–8; по умолчанию 4, у зомби с ножом 4,5.</summary>
		public float Speed;
		/// <summary>Урон за попадание: 1–100; по умолчанию 20 / 40 / 8 / 8 для зомби, зомби с ножом, стрелка и мишени.</summary>
		public float Damage;
		/// <summary>Пауза между ударами или очередями в секундах: 0,35–5; по умолчанию 1, у зомби с ножом 0,8.</summary>
		public float AttackPause;
		/// <summary>Дальность зрения в клетках: 0–40; по умолчанию 20 у зомби и 30 у стрелка и мишени.</summary>
		public float SightRange;
		/// <summary>Дальность слышимости выстрелов в клетках: 0–24; по умолчанию 10 у зомби и 15 у стрелка и мишени.</summary>
		public float HearRange;
		/// <summary>Просыпается при виде врага. По умолчанию включено.</summary>
		public bool WakeOnSight;
		/// <summary>Просыпается, услышав начало стрельбы врага. По умолчанию включено.</summary>
		public bool WakeOnNoise;
		/// <summary>Просыпается, получив урон от живого врага. По умолчанию включено.</summary>
		public bool WakeOnHit;
		/// <summary>Сложность стрельбы: целое число 1–3; по умолчанию 1.</summary>
		public int Difficulty;
		/// <summary>ID команды бота, до 32 символов. По умолчанию пусто — враг всем. Своих бот не атакует; их урон по нему зависит от FriendlyFire.</summary>
		public string Team;
		/// <summary>Как движется бот. По умолчанию Auto, у мишени Stand.</summary>
		public BotMove Move;
		/// <summary>Полный размах бега влево-вправо в клетках: 1–10; по умолчанию 4.</summary>
		public float StrafeWidth;
		/// <summary>Разрешает бить и стрелять. По умолчанию выключено у Target и None, включено у остальных наборов.</summary>
		public bool Attack;
		/// <summary>Разрешает наносить урон. Если выключено, атака только видна. По умолчанию включено.</summary>
		public bool DealDamage;
	}

	/// <summary>
	/// гуманоидный бот
	/// </summary>
	public interface IHumanBot : IBot
	{
	}

	/// <summary>
	/// данные смерти бота
	/// </summary>
	public interface IBotDeathData
	{
		public IBot Bot { get; }
		public IPlayerApi Player { get; }
	}
	/// <summary>
	/// управляет ботами в комнате
	/// </summary>
	[ScriptObject("Bots", ScriptModuleNames.ROOM_API)]
	public interface IBotsService
	{
		/// <summary>
		/// сколько всего создано ботов
		/// </summary>
		int Count { get; }
		/// <summary>
		/// размер пула ботов
		/// <para>сколько максимум может быть ботов одновременно. указывать нужно максимальное число, сколько нужно создать скрытых ботов вначале, чтобы не было лага при спавне ботов</para>
		/// </summary>
		int PoolSize { get; set; }
		/// <summary>
		/// возвращает всех ботов
		/// <para>использование в цикле не рекомендуется. Получайте всех ботов до цикла</para>
		/// </summary>
		IBot[] All { get; }
		/// <summary>
		/// возвращает всех живых ботов
		/// <para>использование в цикле не рекомендуется. Получайте до цикла</para>
		/// </summary>
		IBot[] Alive { get; }
		/// <summary>
		/// порождает нового гуманоидного бота
		/// </summary>
		/// <returns>гуманоидный бот или null, если вызвано не на сервере.
		/// Возвращаемое значение рекомендуется использовать только для инициализации и только если не null.
		/// Не храните эти значения - они не синхронизированы между игроками,
		/// для этого есть синхронизованный метод <see cref="OnNewBot"/>, значения которого можно хранить</returns>
		IBot CreateHuman(HumanBotSpawnData data);
		/// <summary>
		/// Возвращает настройки выбранного набора со значениями по умолчанию.
		/// <para>с версии клиента 1.806</para>
		/// <para>На старых клиентах сначала проверьте <c>typeof Bots.CreateBehaviorData === "function"</c>.</para>
		/// </summary>
		BotBehaviorData CreateBehaviorData(BotBehavior behavior);
		/// <summary>
		/// Включает или перенастраивает поведение у хозяина комнаты. None выключает его, не возвращая прежнее оружие.
		/// <para>Возвращает false без изменений у гостя, для мёртвого или чужого бота либо при достижении предела для нового бота с поведением.</para>
		/// <para>с версии клиента 1.806</para>
		/// <para>На старых клиентах сначала проверьте <c>typeof Bots.SetBehavior === "function"</c>.</para>
		/// </summary>
		bool SetBehavior(IBot bot, BotBehaviorData data);

		/// <summary>Задаёт или снимает занятие вне боя у живого бота с автоматическим движением. Только у хозяина комнаты. При отказе возвращает false и сохраняет прежнее задание. С версии клиента 1.807.</summary>
		bool TrySetDuty(IBot bot, BotDutyData duty);
		/// <summary>
		/// Не более 20 ботов с поведением; погибшие считаются до удаления.
		/// <para>с версии клиента 1.806</para>
		/// <para>На старых клиентах сначала проверьте <c>typeof Bots.MaxBehaviorBots !== "undefined"</c>.</para>
		/// </summary>
		int MaxBehaviorBots { get; }
		/// <summary>
		/// возвращает бота по его ID или null, если такого бота нет
		/// </summary>
		/// <param name="id">ID бота</param>
		IBot Get(int id);

		/// <summary>
		/// создан бот
		/// </summary>
		ApiEvent<IBot, IBotsService> OnNewBot { get; }
		/// <summary>
		/// когда умер бот
		/// </summary>
		ApiEvent<IBotDeathData, IBotsService> OnBotDeath { get; }
		/// <summary>
		/// когда бот удален
		/// </summary>
		ApiEvent<IBot, IBotsService> OnBotRemove { get; }
	}
}