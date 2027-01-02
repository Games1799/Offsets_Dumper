// Version: v751
// Duration: 25.533s
#pragma once
#include <cstdint>

namespace Roblox {
   namespace Luau {
      constexpr std::uintptr_t lua_execute = 0x23968c4;
      constexpr std::uintptr_t luaL_newstate = 0x4312eac;
      constexpr std::uintptr_t lua_newstate = 0x22b6988;
      constexpr std::uintptr_t lua_pushboolean = 0x239900c;
      constexpr std::uintptr_t lua_pushvector = 0x22b9f34;
      constexpr std::uintptr_t luaO_pushfstring = 0x2719374;
      constexpr std::uintptr_t luaO_pushvfstring = 0x241da60;
      constexpr std::uintptr_t luaA_pushvalue = 0x241d41c;
      constexpr std::uintptr_t lua_pushunsigned = 0x2447eec;
      constexpr std::uintptr_t lua_gettable = 0x239b004;
      constexpr std::uintptr_t luaG_runerror = 0x27192cc;
      constexpr std::uintptr_t luaB_setmetatable = 0x4313948;
      constexpr std::uintptr_t luaB_getmetatable = 0x4315600;
      constexpr std::uintptr_t luau_yield = 0x243329c;
      constexpr std::uintptr_t lua_loadsafe = 0x51530c4;
      constexpr std::uintptr_t luaD_checkCstack = 0x3212b48;
      constexpr std::uintptr_t lua_pushinstance = 0x22c1598;
      constexpr std::uintptr_t lua_GcInfo = 0x431341c;
      constexpr std::uintptr_t luaV_gettable = 0x22b8b44;
      constexpr std::uintptr_t luaV_settable = 0x22b7cdc;
      constexpr std::uintptr_t lua_gettop = 0x2397d08;
      constexpr std::uintptr_t luaB_setfenv = 0x4313874;
      constexpr std::uintptr_t lua_getglobal = 0x22b89f8;
      constexpr std::uintptr_t lua_setglobal = 0x2c49140;
      constexpr std::uintptr_t luau_load = 0x2391680;
      constexpr std::uintptr_t lua_newthread = 0x238f060;
      constexpr std::uintptr_t lua_pushvalue = 0x22b7b10;
      constexpr std::uintptr_t pushcclosurek = 0x22b8d4c;
      constexpr std::uintptr_t lua_setfield = 0x2c49140;
      constexpr std::uintptr_t lua_tolstring = 0x2396ae4;
      constexpr std::uintptr_t luaD_callny = 0x2429300;
      constexpr std::uintptr_t luaD_throw = 0x271940c;
      constexpr std::uintptr_t luaE_newthread = 0x238f130;
      constexpr std::uintptr_t luaC_step = 0x22bccdc;
      constexpr std::uintptr_t luaF_newCclosure = 0x22b8ebc;
      constexpr std::uintptr_t lua_getthreaddata = 0x2000258;
      constexpr std::uintptr_t luaL_register = 0x22b8338;
      constexpr std::uintptr_t luaU_watchdog = 0x22c432c;
      constexpr std::uintptr_t luaM_toobig = 0x320b938;
      constexpr std::uintptr_t luaH_newkey = 0x22b8248;
      constexpr std::uintptr_t luaH_next = 0x23fa6f8;
      constexpr std::uintptr_t lauG_indexerror = 0x320d068;
      constexpr std::uintptr_t luaG_typeerror = 0x320cedc;
      constexpr std::uintptr_t luaG_readonlyerror = 0x320d0fc;
      constexpr std::uintptr_t luaG_concaterror = 0x320cf3c;
      constexpr std::uintptr_t luaG_ordererror = 0x320cff8;
      constexpr std::uintptr_t luaV_objlen = 0x242f730;
      constexpr std::uintptr_t luaB_assert = 0x4313348;
      constexpr std::uintptr_t luaB_rawlen = 0x431376c;
      constexpr std::uintptr_t luaD_growstack = 0x241e40c;
      constexpr std::uintptr_t luaG_tableindexerror = 0x22b8248;
      constexpr std::uintptr_t luaL_tostring = 0x241d664;
      constexpr std::uintptr_t luaL_typeerrorL = 0x32204c4;
      constexpr std::uintptr_t lua_codegencompile = 0x42ed9f8;
      constexpr std::uintptr_t lua_pushlstring = 0x22b8580;
      constexpr std::uintptr_t lua_error = 0x320a0e8;
      constexpr std::uintptr_t luaS_newlstr = 0x22b7348;
      constexpr std::uintptr_t lua_settop = 0x22b8764;
      constexpr std::uintptr_t lua_setmetatable = 0x22b9748;
      constexpr std::uintptr_t lua_type = 0x22b86f8;
      constexpr std::uintptr_t lua_getfield = 0x22b89f8;
      constexpr std::uintptr_t luaL_error = 0x57bdcd0;
      constexpr std::uintptr_t luaL_checkany = 0x23f8928;
      constexpr std::uintptr_t lua_toboolean = 0x2397f60;
      constexpr std::uintptr_t lua_pushnumber = 0x22b9c08;
      constexpr std::uintptr_t lua_objlen = 0x23fa558;
      constexpr std::uintptr_t lua_createtable = 0x22b880c;
      constexpr std::uintptr_t luaH_new = 0x22b6d90;
      constexpr std::uintptr_t luaF_newlclosure = 0x2392c8c;
      constexpr std::uintptr_t luau_precall = 0x239668c;
      constexpr std::uintptr_t luaL_getfuncname = 0x32203a4;
      constexpr std::uintptr_t lua_gc = 0x22b7790;
      constexpr std::uintptr_t lua_index2addr = 0x320b5d4;
      constexpr std::uintptr_t lua_getcapmask = 0x238f430;
      constexpr std::uintptr_t lua_capabilitywalk = 0x22c1700;
      constexpr std::uintptr_t lua_getreadonly = 0x23f35c0;
      constexpr std::uintptr_t lua_setreadonly = 0x22b93d0;
      constexpr std::uintptr_t lua_iscfunction = 0x320a1a0;
      constexpr std::uintptr_t lua_insert = 0x242e204;
      constexpr std::uintptr_t TeleportImpl = 0x4cc53dc;
      constexpr std::uintptr_t lua_pushstring = 0x22b99d0;
      constexpr std::uintptr_t lua_pushinteger = 0x22c01cc;
      constexpr std::uintptr_t lua_pushnil = 0x22ba124;
      constexpr std::uintptr_t luaC_threadbarrier = 0x23f3280;
      constexpr std::uintptr_t ensure_stack = 0x23f96a0;
   }
   namespace ScriptContext {
      constexpr std::uintptr_t ScriptContextResume = 0x2393a8c;
      constexpr std::uintptr_t StartScript = 0x238c564;
      constexpr std::uintptr_t EnableLoadModule = 0x434f0b4;
      constexpr std::uintptr_t ScriptContextTaskResume = 0x22b1460;
      constexpr std::uintptr_t ResumeWaitingScripts = 0x24a8fc8;
      constexpr std::uintptr_t ScriptContextResumeScript = 0x2393a8c;
   }
   namespace RakNet {
      constexpr std::uintptr_t PeerReceive = 0x3feb840;
      constexpr std::uintptr_t ReportNetworkError = 0x5c307a4;
      constexpr std::uintptr_t HandleConnection = 0x5c31a78;
      constexpr std::uintptr_t ReliabilityLayerSend = 0x3fd70a4;
      constexpr std::uintptr_t Send = 0x5daacdc;
      constexpr std::uintptr_t ProcessNetworkPacket = 0x3fdfec0;
      constexpr std::uintptr_t Receive = 0x3fd1480;
   }
   namespace FFlags {
      constexpr std::uintptr_t GetFFlag = 0x20428d4;
      constexpr std::uintptr_t SetFFlag = 0x202fa14;
      constexpr std::uintptr_t GetLuauSecurityFlags = 0x431f9b4;
   }
   namespace Identity {
      constexpr std::uintptr_t GetThreadContext = 0x239d9a8;
      constexpr std::uintptr_t CheckCapabilities = 0x2249ba4;
      constexpr std::uintptr_t IdentityToCapabilities = 0x2115088;
      constexpr std::uintptr_t ArmThreadContext = 0x239d9a8;
      constexpr std::uintptr_t ThreadContextGetter = 0x2249b98;
      constexpr std::uintptr_t GetThreadCapabilities = 0x238f430;
      constexpr std::uintptr_t RefreshCapabilities = 0x2397730;
      constexpr std::uintptr_t EvaluateCapabilities = 0x431dab8;
      constexpr std::uintptr_t SecurityContextForThread = 0x22c1700;
      constexpr std::uintptr_t CapDeny = 0x312ad78;
      constexpr std::uintptr_t AccessCheckInstance = 0x2401af8;
      constexpr std::uintptr_t AccessCheckInstance64 = 0x2397a58;
      constexpr std::uintptr_t IdentityGetCapabilities = 0x211510c;
   }
   namespace Game {
      constexpr std::uintptr_t OnGameLoaded = 0x244c684;
      constexpr std::uintptr_t OnGameLeave = 0x2a7c75c;
      constexpr std::uintptr_t Print = 0x2000ab8;
      constexpr std::uintptr_t PrintIdentity = 0x4359fe8;
      constexpr std::uintptr_t Require = 0x239932c;
      constexpr std::uintptr_t Wait = 0x26416bc;
      constexpr std::uintptr_t Spawn = 0x24394ac;
      constexpr std::uintptr_t loadstring = 0x4359bd0;
      constexpr std::uintptr_t Thread_Cancel = 0x262c8d4;
   }
   namespace Instance {
      constexpr std::uintptr_t New = 0x2403064;
      constexpr std::uintptr_t GetAttribute = 0x5e40f8c;
      constexpr std::uintptr_t SetAttribute = 0x23fcd78;
   }
   namespace Job {
      constexpr std::uintptr_t Start = 0x20b4154;
      constexpr std::uintptr_t Stop = 0x20b4400;
   }
   namespace Fire {
      constexpr std::uintptr_t FireProximityPrompt = 0x4a5ce98;
      constexpr std::uintptr_t FireClickDetector = 0x51a23c8;
      constexpr std::uintptr_t FireRightMouseClick = 0x1d87b60;
      constexpr std::uintptr_t FireMouseHoverEnter = 0x1d87b60;
      constexpr std::uintptr_t FireMouseHoverLeave = 0x1d87b60;
      constexpr std::uintptr_t FireTouchInterest = 0x5b0d58c;
   }
   namespace LuaState {
      constexpr std::uintptr_t GetGlobalState = 0x431f908;
      constexpr std::uintptr_t ScriptContextToOwner = 0x238a088;
      constexpr int lua_state = 0x118;
   }
   namespace task {
      constexpr std::uintptr_t wait = 0x260f894;
      constexpr std::uintptr_t defer = 0x249bc1c;
      constexpr std::uintptr_t delay = 0x2447600;
      constexpr std::uintptr_t cancel = 0x262c8d4;
      constexpr std::uintptr_t spawn = 0x249bc1c;
      constexpr std::uintptr_t synchronize = 0x42fc824;
      constexpr std::uintptr_t taskscheduler = 0x20498f0;
      constexpr std::uintptr_t TaskSheduler_Ptr = 0x2065d20;
      constexpr std::uintptr_t TaskScheduler_JobStart = 0x20b4154;
      constexpr std::uintptr_t TaskScheduler_JobStop = 0x20b4400;
      constexpr std::uintptr_t TaskScheduler_JobConstructor = 0x2065984;
      constexpr int TaskScheduler_Mutex = 0x98;
      constexpr int TaskScheduler_CycleOverrideMutex = 0x190;
      constexpr int TaskScheduler_RescheduleMutex = 0x1b0;
      constexpr int TaskScheduler_InFlightCondition = 0x120;
   }
   namespace Remote {
      constexpr std::uintptr_t FireServer = 0x4b3ec50;
      constexpr std::uintptr_t FireAllClients = 0x4b3f4d8;
      constexpr std::uintptr_t InvokeServer = 0x56329f0;
      constexpr std::uintptr_t InvokeClient = 0x5633508;
      constexpr std::uintptr_t OnServerEvent = 0x4b401d8;
      constexpr std::uintptr_t OnClientEvent = 0x4b401d8;
      constexpr std::uintptr_t OnClientInvoke = 0x5633eac;
      constexpr std::uintptr_t OnServerInvoke = 0x5633d3c;
   }
   namespace Telemetry {
      constexpr std::uintptr_t Ecv2Label = 0x3d691e;
      constexpr std::uintptr_t Ecsv2Url = 0x50a25d;
      constexpr std::uintptr_t ClientEndpoint = 0x5df791;
   }
   namespace BrowserService {
      constexpr std::uintptr_t ExecuteJavaScript = 0x4833224;
      constexpr std::uintptr_t CloseBrowserWindow = 0x4832d2c;
      constexpr std::uintptr_t BrowserWindowClosed = 0x5f74e68;
      constexpr std::uintptr_t JavaScriptCallback = 0x227baac;
      constexpr std::uintptr_t OpenBrowserWindow = 0x48319e8;
      constexpr std::uintptr_t SendCommand = 0x48328e4;
   }
   namespace Connection {
      constexpr std::uintptr_t Connect = 0x23ff14c;
      constexpr std::uintptr_t ConnectParallel = 0x42e5018;
      constexpr std::uintptr_t Disconnect = 0x24e6424;
      constexpr std::uintptr_t Once = 0x42e5550;
      constexpr std::uintptr_t Wait = 0x243f8dc;
   }
   namespace Memory {
      constexpr std::uintptr_t GetTotalMemoryUsageMb = 0x49f3b20;
      constexpr std::uintptr_t GetMemoryUsageMbForTag = 0x49f338c;
   }
   namespace DataModel {
      constexpr std::uintptr_t HeartBeat = 0x2179ec0;
      constexpr std::uintptr_t Setup = 0x217c074;
      constexpr std::uintptr_t ClearContent = 0x4b5a7f4;
      constexpr std::uintptr_t HeartBeatJob = 0x247a370;
      constexpr std::uintptr_t PhysicsJob = 0x2461de0;
      constexpr std::uintptr_t GcStep = 0x250f040;
   }
   namespace Misc {
      constexpr std::uintptr_t ResumeStart = 0x3212e8c;
      constexpr std::uintptr_t pushinstance_registry = 0x22c17cc;
      constexpr std::uintptr_t Get_Property = 0x57a7b0c;
      constexpr std::uintptr_t queue_on_teleport = 0x4cce018;
      constexpr std::uintptr_t RunService_RenderStepped = 0x241e7d8;
      constexpr std::uintptr_t rbxcrash = 0x6509824;
      constexpr std::uintptr_t enumgco = 0x3225188;
      constexpr std::uintptr_t table_unpack = 0x4314984;
      constexpr std::uintptr_t Resume = 0x3212f28;
      constexpr std::uintptr_t getfield = 0x4316118;
      constexpr std::uintptr_t RenderJobConstructor = 0x23eeed8;
      constexpr std::uintptr_t ScriptContextSpawn = 0x42929a4;
      constexpr std::uintptr_t NetworkClient = 0x5c196a4;
      constexpr std::uintptr_t Replicator = 0x5d342ac;
      constexpr std::uintptr_t String_Format = 0x43163a8;
      constexpr std::uintptr_t debug_profilebegin = 0x436b004;
      constexpr std::uintptr_t debug_profileend = 0x436b08c;
      constexpr std::uintptr_t WaitForChild = 0x243a3a4;
      constexpr std::uintptr_t SetParentInternal = 0x211b09c;
      constexpr std::uintptr_t PlayerVerifySetParent = 0x2352b60;
      constexpr std::uintptr_t SetSandboxed = 0x3122554;
      constexpr std::uintptr_t RenderViewBindWorkspace = 0x24f1428;
      constexpr std::uintptr_t MarketPlaceService_PromptPremiumPurchase = 0x3cda4a4;
      constexpr std::uintptr_t RequireModuleScript = 0x239cb3c;
      constexpr std::uintptr_t ScriptsSignalConnect = 0x487f96c;
      constexpr std::uintptr_t GetDetailsForBundle = 0x4a9726c;
      constexpr std::uintptr_t RegisterDataModelInstances = 0x1eaced0;
      constexpr std::uintptr_t TelemetryAddField = 0x208800c;
      constexpr std::uintptr_t PerformCall = 0x3212b80;
      constexpr std::uintptr_t GetExtraSpace = 0x20f19cc;
      constexpr std::uintptr_t SetExtraSpace = 0x21f01e4;
      constexpr std::uintptr_t ExtraSpaceCopyCtor = 0x238f298;
      constexpr std::uintptr_t ExtraSpaceLink = 0x238f298;
      constexpr std::uintptr_t ScriptContextFromState = 0x238f038;
      constexpr std::uintptr_t ExtraContainerGet = 0x22c14a8;
      constexpr std::uintptr_t ExtraContainerNew = 0x22c14f4;
      constexpr std::uintptr_t ExtraContainerRelease = 0x22c1550;
      constexpr std::uintptr_t NewStateWrapper = 0x22b3c90;
      constexpr std::uintptr_t tlsThreadContext = 0x2249b98;
      constexpr std::uintptr_t GlobalCallbacksGetter = 0x22b755c;
   }
}
