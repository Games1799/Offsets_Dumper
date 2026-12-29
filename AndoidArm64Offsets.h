// Version: v750
#pragma once
#include <cstdint>

namespace Roblox {
   namespace Luau {
      constexpr std::uintptr_t lua_execute = 0x235c534;
      constexpr std::uintptr_t luaG_runerror = 0x26de9c0;
      constexpr std::uintptr_t luaB_setmetatable = 0x415a0cc;
      constexpr std::uintptr_t luaB_getmetatable = 0x415bd30;
      constexpr std::uintptr_t luau_yield = 0x23f9c28;
      constexpr std::uintptr_t lua_loadsafe = 0x31bc784;
      constexpr std::uintptr_t luaD_checkCstack = 0x31c0ab0;
      constexpr std::uintptr_t lua_pushinstance = 0x227fd84;
      constexpr std::uintptr_t lua_GcInfo = 0x4159ba0;
      constexpr std::uintptr_t luaV_gettable = 0x2277140;
      constexpr std::uintptr_t luaV_settable = 0x22762e4;
      constexpr std::uintptr_t lua_gettop = 0x235d984;
      constexpr std::uintptr_t luaB_setfenv = 0x4159ff8;
      constexpr std::uintptr_t lua_getglobal = 0x2276ff8;
      constexpr std::uintptr_t lua_setglobal = 0x22761f8;
      constexpr std::uintptr_t luau_load = 0x2356308;
      constexpr std::uintptr_t lua_newthread = 0x2353b34;
      constexpr std::uintptr_t lua_pushvalue = 0x227611c;
      constexpr std::uintptr_t pushcclosurek = 0x2277348;
      constexpr std::uintptr_t lua_setfield = 0x22761f8;
      constexpr std::uintptr_t lua_tolstring = 0x235c754;
      constexpr std::uintptr_t luaD_callny = 0x23efc74;
      constexpr std::uintptr_t luaD_throw = 0x26deb00;
      constexpr std::uintptr_t luaE_newthread = 0x2353c04;
      constexpr std::uintptr_t luaC_step = 0x227b2b8;
      constexpr std::uintptr_t luaF_newCclosure = 0x22774b4;
// Version: v750
#pragma once
#include <cstdint>

namespace Roblox {
   namespace Luau {
      constexpr std::uintptr_t lua_execute = 0x235c534;
      constexpr std::uintptr_t luaG_runerror = 0x26de9c0;
      constexpr std::uintptr_t luaB_setmetatable = 0x415a0cc;
      constexpr std::uintptr_t luaB_getmetatable = 0x415bd30;
      constexpr std::uintptr_t luau_yield = 0x23f9c28;
      constexpr std::uintptr_t lua_loadsafe = 0x31bc784;
      constexpr std::uintptr_t luaD_checkCstack = 0x31c0ab0;
      constexpr std::uintptr_t lua_pushinstance = 0x227fd84;
      constexpr std::uintptr_t lua_GcInfo = 0x4159ba0;
      constexpr std::uintptr_t luaV_gettable = 0x2277140;
      constexpr std::uintptr_t luaV_settable = 0x22762e4;
      constexpr std::uintptr_t lua_gettop = 0x235d984;
      constexpr std::uintptr_t luaB_setfenv = 0x4159ff8;
      constexpr std::uintptr_t lua_getglobal = 0x2276ff8;
      constexpr std::uintptr_t lua_setglobal = 0x22761f8;
      constexpr std::uintptr_t luau_load = 0x2356308;
      constexpr std::uintptr_t lua_newthread = 0x2353b34;
      constexpr std::uintptr_t lua_pushvalue = 0x227611c;
      constexpr std::uintptr_t pushcclosurek = 0x2277348;
      constexpr std::uintptr_t lua_setfield = 0x22761f8;
      constexpr std::uintptr_t lua_tolstring = 0x235c754;
      constexpr std::uintptr_t luaD_callny = 0x23efc74;
      constexpr std::uintptr_t luaD_throw = 0x26deb00;
      constexpr std::uintptr_t luaE_newthread = 0x2353c04;
      constexpr std::uintptr_t luaC_step = 0x227b2b8;
      constexpr std::uintptr_t luaF_newCclosure = 0x22774b4;
      constexpr std::uintptr_t lua_newstate = 0x2274f88;
      constexpr std::uintptr_t lua_getthreaddata = 0x35ff17c;
      constexpr std::uintptr_t luaL_register = 0x2276940;
      constexpr std::uintptr_t luaU_watchdog = 0x22827c0;
      constexpr std::uintptr_t luaM_toobig = 0x31b995c;
      constexpr std::uintptr_t luaH_newkey = 0x2276850;
      constexpr std::uintptr_t luaH_next = 0x23c0cac;
      constexpr std::uintptr_t lauG_indexerror = 0x31bb070;
      constexpr std::uintptr_t luaG_typeerror = 0x31baee4;
      constexpr std::uintptr_t luaG_readonlyerror = 0x31bb104;
      constexpr std::uintptr_t luaG_concaterror = 0x31baf44;
      constexpr std::uintptr_t luaG_ordererror = 0x31bb000;
      constexpr std::uintptr_t luaV_objlen = 0x23f6090;
      constexpr std::uintptr_t luaB_assert = 0x4159acc;
      constexpr std::uintptr_t luaB_rawlen = 0x4159ef0;
      constexpr std::uintptr_t luaD_growstack = 0x23e4d18;
      constexpr std::uintptr_t luaG_tableindexerror = 0x2276850;
      constexpr std::uintptr_t luaL_tostring = 0x23e3f70;
      constexpr std::uintptr_t luaL_typeerrorL = 0x31ce2f0;
      constexpr std::uintptr_t lua_codegencompile = 0x4137440;
      constexpr std::uintptr_t lua_pushlstring = 0x2276b88;
      constexpr std::uintptr_t lua_error = 0x31b8140;
      constexpr std::uintptr_t luaS_newlstr = 0x227595c;
      constexpr std::uintptr_t lua_settop = 0x2276d68;
      constexpr std::uintptr_t lua_setmetatable = 0x2277d30;
      constexpr std::uintptr_t lua_type = 0x2276cfc;
      constexpr std::uintptr_t lua_getfield = 0x2276ff8;
      constexpr std::uintptr_t luaL_error = 0x31ce24c;
      constexpr std::uintptr_t luaL_checkany = 0x23beed0;
      constexpr std::uintptr_t lua_toboolean = 0x235dbdc;
      constexpr std::uintptr_t lua_pushnumber = 0x227e790;
      constexpr std::uintptr_t lua_objlen = 0x23c0b10;
      constexpr std::uintptr_t lua_createtable = 0x2276e10;
      constexpr std::uintptr_t luaH_new = 0x22753b0;
      constexpr std::uintptr_t luaF_newlclosure = 0x23578a0;
      constexpr std::uintptr_t luau_precall = 0x235c304;
      constexpr std::uintptr_t luaL_getfuncname = 0x31ce1d0;
      constexpr std::uintptr_t lua_gc = 0x2275d9c;
      constexpr std::uintptr_t lua_index2addr = 0x31b9614;
      constexpr std::uintptr_t lua_getcapmask = 0x2353ef0;
      constexpr std::uintptr_t lua_capabilitywalk = 0x227fcb8;
      constexpr std::uintptr_t lua_getreadonly = 0x23b9b5c;
      constexpr std::uintptr_t lua_setreadonly = 0x22779c4;
      constexpr std::uintptr_t lua_isCclosure = 0x31b81f4;
      constexpr std::uintptr_t lua_clonefunction = 0x23f4b6c;
      constexpr std::uintptr_t TeleportImpl = 0x4af235c;
   }
   namespace ScriptContext {
      constexpr std::uintptr_t ScriptContextResume = 0x23595b8;
      constexpr std::uintptr_t StartScript = 0x2351420;
      constexpr std::uintptr_t EnableLoadModule = 0x4193cf0;
      constexpr std::uintptr_t ScriptContextTaskResume = 0x226fa50;
      constexpr std::uintptr_t ResumeWaitingScripts = 0x246f720;
      constexpr std::uintptr_t ScriptContextResumeScript = 0x23595b8;
   }
   namespace RakNet {
      constexpr std::uintptr_t PeerReceive = 0x3f7a040;
      constexpr std::uintptr_t ReportNetworkError = 0x5b59688;
      constexpr std::uintptr_t HandleConnection = 0x5b5a95c;
      constexpr std::uintptr_t ReliabilityLayerSend = 0x3f659ac;
      constexpr std::uintptr_t Send = 0x5cc78f8;
      constexpr std::uintptr_t ProcessNetworkPacket = 0x3f6e710;
      constexpr std::uintptr_t Receive = 0x3f5fda0;
   }
   namespace FFlags {
      constexpr std::uintptr_t GetFFlag = 0x1ffeff4;
      constexpr std::uintptr_t SetFFlag = 0x1fec108;
      constexpr std::uintptr_t GetLuauSecurityFlags = 0x4164c44;
   }
   namespace Identity {
      constexpr std::uintptr_t GetThreadContext = 0x2363880;
      constexpr std::uintptr_t CheckCapabilities = 0x2207c3c;
      constexpr std::uintptr_t IdentityToCapabilities = 0x20d2058;
      constexpr std::uintptr_t ArmThreadContext = 0x2363880;
      constexpr std::uintptr_t ThreadContextGetter = 0x2207c30;
      constexpr std::uintptr_t GetThreadCapabilities = 0x2353ef0;
      constexpr std::uintptr_t RefreshCapabilities = 0x235d3ac;
      constexpr std::uintptr_t EvaluateCapabilities = 0x4162d48;
      constexpr std::uintptr_t SecurityContextForThread = 0x227fcb8;
      constexpr std::uintptr_t CapDeny = 0x30e79c4;
      constexpr std::uintptr_t AccessCheckInstance = 0x23c812c;
      constexpr std::uintptr_t AccessCheckInstance64 = 0x235d6d4;
      constexpr std::uintptr_t IdentityGetCapabilities = 0x20d20dc;
   }
   namespace Game {
      constexpr std::uintptr_t OnGameLoaded = 0x2412edc;
      constexpr std::uintptr_t OnGameLeave = 0x2a41f3c;
      constexpr std::uintptr_t Print = 0x1fbd1e0;
      constexpr std::uintptr_t PrintIdentity = 0x419ed18;
      constexpr std::uintptr_t Require = 0x235efa4;
      constexpr std::uintptr_t Wait = 0x2607748;
      constexpr std::uintptr_t Spawn = 0x23ffe48;
      constexpr std::uintptr_t loadstring = 0x419e910;
      constexpr std::uintptr_t Thread_Cancel = 0x25f277c;
   }
   namespace Job {
      constexpr std::uintptr_t Start = 0x20715bc;
      constexpr std::uintptr_t Stop = 0x2071868;
   }
   namespace Fire {
      constexpr std::uintptr_t FireProximityPrompt = 0x48d65b8;
      constexpr std::uintptr_t FireClickDetector = 0x4fd6720;
      constexpr std::uintptr_t FireRightMouseClick = 0x1d45e48;
      constexpr std::uintptr_t FireMouseHoverEnter = 0x1d45e48;
      constexpr std::uintptr_t FireMouseHoverLeave = 0x1d45e48;
      constexpr std::uintptr_t FireTouchInterest = 0x5a3bf04;
   }
   namespace LuaState {
      constexpr std::uintptr_t GetGlobalState = 0x2353404;
      constexpr std::uintptr_t ScriptContextToOwner = 0x234f2e4;
      constexpr int lua_state = 0x210;
   }
   namespace task {
      constexpr std::uintptr_t wait = 0x25d5378;
      constexpr std::uintptr_t defer = 0x2462374;
      constexpr std::uintptr_t delay = 0x240de50;
      constexpr std::uintptr_t cancel = 0x25f277c;
      constexpr std::uintptr_t spawn = 0x2462374;
      constexpr std::uintptr_t synchronize = 0x4145c94;
      constexpr std::uintptr_t taskscheduler = 0x20066ac;
      constexpr std::uintptr_t TaskSheduler_Ptr = 0x2022ad8;
      constexpr std::uintptr_t TaskScheduler_JobStart = 0x20715bc;
      constexpr std::uintptr_t TaskScheduler_JobStop = 0x2071868;
      constexpr std::uintptr_t TaskScheduler_JobConstructor = 0x202273c;
   }
}
