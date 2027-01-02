Targets = {
   "Luau": {
      "lua_execute": {
         "Bytes": "? ? ? 39 ? ? ? 34 ? ? ? 14 ? ? ? 14 ? ? ? A9 ? ? ? F9",
      },
      "luaL_newstate": {
         "Bytes": "1F 20 03 D5 ? ? ? 10 E1 03 1F AA ? ? ? 17",
      },
      "lua_newstate": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F4 03 01 AA F5 03 00 AA E0 03 01 AA E1 03 1F AA",
      },
      "lua_pushboolean": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 ? ? ? F9 F3 03 00 AA F4 03 01 2A ? ? ? F9 ? ? ? 91 5F 01 09 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 94 ? ? ? 34 ? ? ? F9 9F 02 00 71",
      },
      "lua_pushvector": {
         "Bytes": "? ? ? FC ? ? ? 6D ? ? ? A9 ? ? ? F9 ? ? ? 91 ? ? ? F9 48 40 20 1E",
      },
      "luaO_pushfstring": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? A9 ? ? ? 90 E9 03 00 91 ? ? ? A9 ? ? ? 91 ? ? ? 91 ? ? ? A9 ? ? ? D1 ? ? ? AD ? ? ? AD ? ? ? AD ? ? ? F9 ? ? ? AD ? ? ? F9 ? ? ? F8 ? ? ? ? ? ? ? F2 ? ? ? A9 ? ? ? 91 ? ? ? 91 ? ? ? D1 ? ? ? A9 ? ? ? AD ? ? ? AD ? ? ? 97 ? ? ? F9 ? ? ? F8 1F 01 09 EB ? ? ? 54 ? ? ? A9 ? ? ? A9 ? ? ? 91 C0 03 5F D6 ? ? ? 94 ? ? ? A9",
      },
      "luaO_pushvfstring": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? D1 ? ? ? 90 E8 03 01 AA",
      },
      "luaA_pushvalue": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 ? ? ? F9 F3 03 00 AA F4 03 01 AA ? ? ? F9 ? ? ? 91 5F 01 09 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 97 ? ? ? 34 ? ? ? F9 ? ? ? 3D",
      },
      "lua_pushunsigned": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 ? ? ? F9 F3 03 00 AA F4 03 01 2A ? ? ? F9 ? ? ? 91 5F 01 09 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 97",
      },
      "lua_gettable": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? 39 F3 03 00 AA F4 03 01 2A ? ? ? 36 ? ? ? 91 E0 03 13 AA E1 03 13 AA ? ? ? 94 ? ? ? F9 ? ? ? F9 ? ? ? F9 ? ? ? 91 3F 01 08 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 94 ? ? ? 34 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? ? ? ? ? 91 09 51 34 8B ? ? ? F9 ? ? ? D1 3F 01 08 EB 20 31 8A 9A ? ? ? 14 ? ? ? 12 9F 02 08 6B ? ? ? 54 ? ? ? F9 00 D1 34 8B ? ? ? 14 E0 03 13 AA E1 03 14 2A ? ? ? 94 ? ? ? F9 ? ? ? B9",
      },
      "luaG_runerror": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? D1 ? ? ? A9 ? ? ? 90 ? ? ? 91 ? ? ? A9 EB 03 00 91",
      },
      "luaB_setmetatable": {
         "String": "tonumber",
         "UseXref": True,
         "IsData": True,
      },
      "luaB_getmetatable": {
         "String": "isfrozen",
         "UseXref": True,
         "IsData": True,
      },
      "luau_yield": {
         "String": "attempt to yield across metamethod/C-call boundary",
         "UseXref": True,
      },
      "lua_loadsafe": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? D0 F3 03 01 AA ? ? ? D1",
      },
      "luaD_checkCstack": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 79 ? ? ? 71",
      },
      "lua_pushinstance": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 01 AA F4 03 00 AA ? ? ? 94 ? ? ? 36 E0 03 14 AA E1 03 13 AA",
      },
      "lua_GcInfo": {
         "String": "getfenv",
         "Xref_Count_On_Xref": 1,
         "Data_Size_Max": 400,
         "UseXref": True,
         "IsData": True,
      },
      "luaV_gettable": {
         "String": "'__index' chain too long; possible loop",
         "UseXref": True,
      },
      "luaV_settable": {
         "String": "'__newindex' chain too long; possible loop",
         "UseXref": True,
      },
      "lua_gettop": {
         "Bytes": "? ? ? F9 ? ? ? F9 08 01 09 CB ? ? ? D3 C0 03 5F D6 ? ? ? D1",
      },
      "luaB_setfenv": {
         "String": "setmetatable",
         "UseXref": True,
         "IsData": True,
      },
      "lua_getglobal": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? B0 F4 03 02 AA F3 03 00 AA ? ? ? F9 F5 03 01 2A",
      },
      "lua_setglobal": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? 90 F4 03 02 AA F3 03 00 AA ? ? ? F9 ? ? ? 71",
      },
      "luau_load": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? 90 F4 03 04 2A",
      },
      "lua_newthread": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F3 03 00 AA ? ? ? A9 3F 01 08 EB ? ? ? 54 E0 03 13 AA",
      },
      "lua_pushvalue": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? 39 F3 03 00 AA F4 03 01 2A ? ? ? 36 ? ? ? 91 E0 03 13 AA E1 03 13 AA ? ? ? 94 ? ? ? F9 ? ? ? F9 ? ? ? F9 ? ? ? 91 3F 01 08 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 94 ? ? ? 34 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? ? ? ? ? 91 09 51 34 8B ? ? ? F9 ? ? ? D1 3F 01 08 EB 20 31 8A 9A ? ? ? 14 ? ? ? 12 9F 02 08 6B ? ? ? 54 ? ? ? F9 00 D1 34 8B ? ? ? 14 E0 03 13 AA E1 03 14 2A ? ? ? 94 ? ? ? F9 ? ? ? 3D",
      },
      "pushcclosurek": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F6 03 04 AA F4 03 03 2A",
      },
      "lua_setfield": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? 90 F4 03 02 AA F3 03 00 AA ? ? ? F9 ? ? ? 71",
      },
      "lua_tolstring": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 02 AA F4 03 01 2A ? ? ? 71",
      },
      "luaD_callny": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 FD 03 00 91 ? ? ? 79 F4 03 02 2A",
      },
      "luaD_throw": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F4 03 00 AA ? ? ? 52 F3 03 01 2A",
      },
      "luaE_newthread": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 FD 03 00 91 ? ? ? 39 ? ? ? 52 ? ? ? 52 E4 03 1F 2A F3 03 00 AA ? ? ? 52 ? ? ? 97 E1 03 1F 2A",
      },
      "luaC_step": {
         "Bytes": "? ? ? FC ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F9 ? ? ? 39",
      },
      "luaF_newCclosure": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 01 2A ? ? ? 39",
      },
      "lua_getthreaddata": {
         "Bytes": "? ? ? F9 C0 03 5F D6 ? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F5 03 03 AA",
      },
      "luaL_register": {
         "String": "name conflict for module '%s'",
         "UseXref": True,
      },
      "luaU_watchdog": {
         "String": "ScriptWatchdogGuard",
         "UseXref": True,
      },
      "luaM_toobig": {
         "String": "memory allocation error: %s (exceeds maximum of %zu bytes)",
         "UseXref": True,
      },
      "luaH_newkey": {
         "String": "table index is NaN",
         "UseXref": True,
      },
      "luaH_next": {
         "String": "invalid key to 'next'",
         "UseXref": True,
      },
      "lauG_indexerror": {
         "String": "this %s does not have a key named '%s'",
         "UseXref": True,
      },
      "luaG_typeerror": {
         "String": "invalid 'for' %s (number expected, got %s)",
         "UseXref": True,
      },
      "luaG_readonlyerror": {
         "String": "attempt to modify a readonly table",
         "UseXref": True,
      },
      "luaG_concaterror": {
         "String": "attempt to concatenate %s with %s",
         "UseXref": True,
      },
      "luaG_ordererror": {
         "String": "attempt to compare %s %s %s",
         "UseXref": True,
      },
      "luaV_objlen": {
         "String": "'__len' must return a number",
         "UseXref": True,
      },
      "luaB_assert": {
         "String": "assertion failed!",
         "UseXref": True,
      },
      "luaB_rawlen": {
         "String": "table or string expected",
         "UseXref": True,
      },
      "luaD_growstack": {
         "String": "stack overflow (%s)",
         "UseXref": True,
      },
      "luaG_tableindexerror": {
         "String": "table index contains NaN",
         "UseXref": True,
      },
      "luaL_tostring": {
         "String": "'__tostring' must return a string",
         "UseXref": True,
      },
      "luaL_typeerrorL": {
         "String": "invalid argument #%d to '%s' (%s expected, got %s)",
         "UseXref": True,
      },
      "lua_codegencompile": {
         "String": "Memory allocation limit reached for native code generation",
         "UseXref": True,
      },
      "lua_pushlstring": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F4 03 02 AA F3 03 00 AA F5 03 01 AA ? ? ? A9",
      },
      "lua_error": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 52 ? ? ? 97 ? ? ? A9 ? ? ? A9",
      },
      "luaS_newlstr": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? 90 F3 03 02 AA F4 03 01 AA",
      },
      "lua_settop": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F4 03 01 2A F3 03 00 AA ? ? ? 37",
      },
      "lua_setmetatable": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 ? ? ? 71 F3 03 00 AA ? ? ? 54 ? ? ? F9 ? ? ? ? ? ? ? 91 09 51 21 8B ? ? ? F9 ? ? ? D1 3F 01 08 EB 20 31 8A 9A ? ? ? 14 ? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? F9 00 D1 21 8B ? ? ? 14 E0 03 13 AA ? ? ? 94 ? ? ? F9 ? ? ? B8",
      },
      "lua_type": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? F9 08 51 21 8B ? ? ? D1 1F 00 09 EB",
      },
      "lua_getfield": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? B0 F4 03 02 AA F3 03 00 AA ? ? ? F9 F5 03 01 2A",
      },
      "luaL_error": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? A9 ? ? ? 90 E9 03 00 91",
      },
      "luaL_checkany": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 01 2A F4 03 00 AA ? ? ? 97 ? ? ? 31",
      },
      "lua_toboolean": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? F9 08 51 21 8B ? ? ? D1 1F 01 09 EB ? ? ? ? ? ? ? 91 00 31 89 9A ? ? ? 14 ? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? F9 00 D1 21 8B ? ? ? 14 ? ? ? 94 ? ? ? B9 ? ? ? 34",
      },
      "lua_pushnumber": {
         "Bytes": "? ? ? FC ? ? ? A9 ? ? ? F9 ? ? ? 91 ? ? ? F9 ? ? ? F9 08 40 60 1E",
      },
      "lua_objlen": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? F9 08 51 21 8B ? ? ? D1 1F 01 09 EB ? ? ? ? ? ? ? 91 00 31 89 9A ? ? ? 14 ? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? F9 00 D1 21 8B ? ? ? 14 ? ? ? 94 ? ? ? B9 E8 03 1F 2A",
      },
      "lua_createtable": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F4 03 02 2A F3 03 00 AA F5 03 01 2A",
      },
      "luaH_new": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F5 03 02 2A ? ? ? 39",
      },
      "luaF_newlclosure": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 01 2A ? ? ? 39",
      },
      "luau_precall": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? B9 F4 03 02 2A",
      },
      "luaL_getfuncname": {
         "String": "__namecall",
         "UseXref": True,
         "Xref_Function_Size_Max": 200,
      },
      "lua_gc": {
         "Bytes": "? ? ? 6D ? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F9 F3 03 00 AA",
      },
      "lua_index2addr": {
         "Bytes": "? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? 12",
      },
      "lua_getcapmask": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 ? ? ? F9 ? ? ? F9 ? ? ? 97 ? ? ? B4",
      },
      "lua_capabilitywalk": {
         "Bytes": "? ? ? F9 ? ? ? F9 1F 01 09 EB ? ? ? 54 ? ? ? F9 ? ? ? B9 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? 39 ? ? ? 34 ? ? ? D1",
      },
      "lua_getreadonly": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 FD 03 00 91 F3 03 02 2A F4 03 01 2A F5 03 00 AA ? ? ? 97 1F 00 13 6B",
      },
      "lua_setreadonly": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 02 2A ? ? ? 71 F4 03 00 AA",
      },
      "lua_iscfunction": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? F9 08 51 21 8B ? ? ? D1 1F 01 09 EB ? ? ? ? ? ? ? 91 00 31 89 9A ? ? ? 14 ? ? ? 12 3F 00 08 6B ? ? ? 54 ? ? ? F9 00 D1 21 8B ? ? ? 14 ? ? ? 94 ? ? ? B9 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? 39 1F 01 00 71 E0 07 9F 1A",
      },
      "lua_insert": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? 39 F3 03 00 AA F4 03 01 2A ? ? ? 36 ? ? ? 91 E0 03 13 AA E1 03 13 AA ? ? ? 97 ? ? ? 71",
      },
      "TeleportImpl": {
         "String": "The previous teleport is in processing",
         "UseXref": True,
      },
      "lua_pushstring": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F4 03 00 AA ? ? ? B4 E0 03 01 AA F3 03 01 AA ? ? ? 95",
      },
      "lua_pushinteger": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 ? ? ? F9 F3 03 00 AA F4 03 01 2A ? ? ? F9 ? ? ? 91 5F 01 09 EB ? ? ? 54 E0 03 13 AA ? ? ? 52 ? ? ? 94 ? ? ? 34 ? ? ? F9 80 02 62 1E",
      },
      "lua_pushnil": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 ? ? ? F9 ? ? ? F9 F3 03 00 AA ? ? ? F9 ? ? ? 91",
      },
      "luaC_threadbarrier": {
         "Bytes": "? ? ? 39 ? ? ? F9 ? ? ? 12 ? ? ? 39 ? ? ? F9 ? ? ? F9 ? ? ? F9 C0 03 5F D6",
      },
      "ensure_stack": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? 91 ? ? ? 90 ? ? ? 52 ? ? ? F9 3F 00 08 6B",
      },
   },
   "ScriptContext": {
      "ScriptContextResume": {
         "String": "Can't resume script in this context",
         "UseXref": True,
      },
      "StartScript": {
         "String": "Script \"{}\" was blocked from being ran under a restricted container.",
         "UseXref": True,
      },
      "EnableLoadModule": {
         "String": "debug.loadmodule is not enabled.",
         "UseXref": True,
      },
      "ScriptContextTaskResume": {
         "String": "ScriptContextTaskQueue",
         "UseXref": True,
      },
      "ResumeWaitingScripts": {
         "String": "stepDataModelJob",
         "UseXref": True,
      },
      "ScriptContextResumeScript": {
         "String": "Can't resume script in this context",
         "UseXref": True,
      },
   },
   "RakNet": {
      "PeerReceive": {
         "String": "[DFLog::RakNetMissingPingPong] Decryption failure rate: {}, failed to decrypt last {} packets",
         "UseXref": True,
      },
      "ReportNetworkError": {
         "String": "%s_%s_RakRecvBeforeFail",
         "UseXref": True,
      },
      "HandleConnection": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? D1 ? ? ? F9 ? ? ? 90 F5 03 05 AA",
      },
      "ReliabilityLayerSend": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F9 ? ? ? D0 00 E4 00 6F ? ? ? F9 FB 03 00 AA",
      },
      "Send": {
         "String": "Sending Globals",
         "UseXref": True,
      },
      "ProcessNetworkPacket": {
         "String": "InvalidPortPktsDropped",
         "UseXref": True,
      },
      "Receive": {
         "String": "[DFLog::RaknetJoinOrDisconnectRequest] RakNet Receiving %s packet",
         "UseXref": True,
      },
   },
   "FFlags": {
      "GetFFlag": {
         "String": "[FLog::ResetFilters] ParseAndSetFilterValue saving {} = {} for {}",
         "UseXref": True,
      },
      "SetFFlag": {
         "String": "[FLog::FastLogValueChanged] ...(previously unknown)...",
         "UseXref": True,
      },
      "GetLuauSecurityFlags": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? 91 ? ? ? D0 F4 03 00 AA E0 03 00 91 ? ? ? F9 ? ? ? 52",
      },
   },
   "Identity": {
      "GetThreadContext": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 F3 03 00 AA ? ? ? 97 ? ? ? ? ? ? ? 91 ? ? ? F9 ? ? ? F9 ? ? ? F9 ? ? ? A8 C0 03 5F D6 ? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9",
      },
      "CheckCapabilities": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F6 03 00 AA ? ? ? A9 F3 03 03 AA",
      },
      "IdentityToCapabilities": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F3 03 04 AA F4 03 02 AA",
      },
      "ArmThreadContext": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 F3 03 00 AA ? ? ? 97 ? ? ? ? ? ? ? 91 ? ? ? F9 ? ? ? F9 ? ? ? F9 ? ? ? A8 C0 03 5F D6 ? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9",
      },
      "ThreadContextGetter": {
         "Bytes": "? ? ? ? ? ? ? 91 ? ? ? 15 ? ? ? A9",
      },
      "GetThreadCapabilities": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 ? ? ? F9 ? ? ? F9 ? ? ? 97 ? ? ? B4",
      },
      "RefreshCapabilities": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 00 AA ? ? ? 97 ? ? ? F9 F4 03 00 AA",
      },
      "EvaluateCapabilities": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 00 AA ? ? ? B4 ? ? ? F9 E0 03 01 AA ? ? ? F9",
      },
      "SecurityContextForThread": {
         "Bytes": "? ? ? F9 ? ? ? F9 1F 01 09 EB ? ? ? 54 ? ? ? F9 ? ? ? B9 ? ? ? 71 ? ? ? 54 ? ? ? F9 ? ? ? 39 ? ? ? 34 ? ? ? D1",
      },
      "CapDeny": {
         "String": "The current thread cannot {} '{}' ({} {})",
         "UseXref": True,
      },
      "AccessCheckInstance": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F3 03 01 AA F4 03 00 AA EA 03 33 2A",
      },
      "AccessCheckInstance64": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 F4 03 00 AA F3 03 01 AA ? ? ? F9 1F 01 21 EA",
      },
      "IdentityGetCapabilities": {
         "Bytes": "? ? ? B9 ? ? ? 51 ? ? ? 71 ? ? ? 54 ? ? ? ? ? ? ? 91 ? ? ? F8 C0 03 5F D6 E0 03 1F AA C0 03 5F D6 ? ? ? A9 ? ? ? A9",
      },
   },
   "Game": {
      "OnGameLoaded": {
         "String": "onGameLoaded() SessionReporterState_GameLoaded placeId:%lld",
         "UseXref": True,
      },
      "OnGameLeave": {
         "String": "onGameLeaveBegin() SessionReporterState_GameExitRequested placeId:%lld",
         "UseXref": True,
      },
      "Print": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? 91 ? ? ? A9 ? ? ? B0 ? ? ? 91 ? ? ? A9 EB 03 00 91 E9 03 01 AA ? ? ? A9 ? ? ? 91 F3 03 00 2A",
      },
      "PrintIdentity": {
         "String": "Current identity is %d",
         "UseXref": True,
      },
      "Require": {
         "String": "require(assetId) cannot be called from a client.  assetId = %lld",
         "UseXref": True,
      },
      "Wait": {
         "String": "wait is not available for AuroraScripts",
         "UseXref": True,
      },
      "Spawn": {
         "String": "spawn is not available for AuroraScripts",
         "UseXref": True,
      },
      "loadstring": {
         "String": "loadstring() is not available in RobloxScript context.",
         "UseXref": True,
      },
      "Thread_Cancel": {
         "String": "cannot cancel thread",
         "UseXref": True,
      },
   },
   "Instance": {
      "New": {
         "String": "Unable to parent new Instance during parallel execution.",
         "UseXref": True,
      },
      "GetAttribute": {
         "String": "[DFLog::HugeHugePersistentLog] Part {} is too large, treating as persistent.",
         "UseXref": True,
      },
      "SetAttribute": {
         "String": "Attempt to assign attribute %s. CoreScript permission required",
         "UseXref": True,
      },
   },
   "Job": {
      "Start": {
         "String": "[FLog::TaskSchedulerRun] JobStart. this: %p arbiter: %p time: %u",
         "UseXref": True,
      },
      "Stop": {
         "String": "[FLog::TaskSchedulerRun] JobStop. This: %p arbiter: %p time: %u",
         "UseXref": True,
      },
   },
   "Fire": {
      "FireProximityPrompt": {
         "String": "ProximityPrompt_Triggered",
         "UseXref": True,
      },
      "FireClickDetector": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F0 ? ? ? F9 ? ? ? F9 ? ? ? F8 ? ? ? BD 20 20 20 1E ? ? ? 54 F3 03 00 AA ? ? ? 91 E0 03 01 AA F4 03 01 AA ? ? ? 97 ? ? ? B0 ? ? ? F9 60 02 08 8B ? ? ? 91 ? ? ? 97 ? ? ? F9 ? ? ? B4 ? ? ? 91 ? ? ? 92 ? ? ? 97 ? ? ? B5 ? ? ? F9 E0 03 15 AA ? ? ? F9 00 01 3F D6 E0 03 15 AA ? ? ? 97 ? ? ? 91 E0 03 14 AA ? ? ? 97 ? ? ? ? ? ? ? 91 ? ? ? 91 E1 03 13 AA E3 03 1F 2A",
      },
      "FireRightMouseClick": {
         "String": "playerWhoClicked",
         "UseXref": True,
      },
      "FireMouseHoverEnter": {
         "String": "playerWhoClicked",
         "UseXref": True,
      },
      "FireMouseHoverLeave": {
         "String": "playerWhoClicked",
         "UseXref": True,
      },
      "FireTouchInterest": {
         "Bytes": "? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? F9 ? ? ? B4 F7 03 00 AA",
      },
   },
   "LuaState": {
      "GetGlobalState": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 01 AA ? ? ? 97 F4 03 00 AA E0 03 13 AA ? ? ? 97 E1 03 00 2A",
      },
      "ScriptContextToOwner": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? 91 ? ? ? 91 ? ? ? 88 ? ? ? 71 ? ? ? 54 ? ? ? D1 ? ? ? A9 ? ? ? 91 C0 03 5F D6 ? ? ? ? ? ? ? 91 ? ? ? 91 ? ? ? 91 ? ? ? F9 ? ? ? F9 ? ? ? D1 E0 03 1F 2A ? ? ? D1 ? ? ? 95 ? ? ? 94 ? ? ? 39",
      },
      "lua_state": {
         "Bytes": "? ? ? B9 ? ? ? B9 ? ? ? F9 ? ? ? F8 1F 01 09 EB ? ? ? 54 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 C0 03 5F D6 ? ? ? ? ? ? ? 91 ? ? ? 94",
         "IsStruct": True,
      },
   },
   "task": {
      "wait": {
         "String": "task.wait is not available for AuroraScripts",
         "UseXref": True,
      },
      "defer": {
         "String": "task.defer is not available for AuroraScripts",
         "UseXref": True,
      },
      "delay": {
         "String": "task.delay is not available for AuroraScripts",
         "UseXref": True,
      },
      "cancel": {
         "String": "cannot cancel thread",
         "UseXref": True,
      },
      "spawn": {
         "String": "Exponential deferred event growth detected calling task.defer",
         "UseXref": True,
      },
      "synchronize": {
         "String": "task.synchronize() may only be called from a script that is a descendant of an Actor",
         "UseXref": True,
      },
      "taskscheduler": {
         "String": "Can't initialize the TaskScheduler before flags have been loaded",
         "UseXref": True,
      },
      "TaskSheduler_Ptr": {
         "String": "Default job arbiter must always be valid",
         "UseXref": True,
      },
      "TaskScheduler_JobStart": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 ? ? ? 90 F3 03 00 AA ? ? ? 52 ? ? ? F9 ? ? ? 39",
      },
      "TaskScheduler_JobStop": {
         "Bytes": "? ? ? FC ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? 91 F3 03 00 AA",
      },
      "TaskScheduler_JobConstructor": {
         "String": "TS::JobCondition",
         "UseXref": True,
      },
      "TaskScheduler_Mutex": {
         "Bytes": "? ? ? 91 ? ? ? A9 ? ? ? FD ? ? ? F9 ? ? ? 97",
         "IsStruct": True,
      },
      "TaskScheduler_CycleOverrideMutex": {
         "Bytes": "? ? ? 91 ? ? ? 39 ? ? ? 39 ? ? ? 39 ? ? ? 97 ? ? ? ? ? ? ? 91 ? ? ? 91",
         "IsStruct": True,
      },
      "TaskScheduler_RescheduleMutex": {
         "Bytes": "? ? ? 91 ? ? ? 97 ? ? ? F0 ? ? ? 52 ? ? ? B9 ? ? ? B9",
         "IsStruct": True,
      },
      "TaskScheduler_InFlightCondition": {
         "Bytes": "? ? ? 91 ? ? ? B9 ? ? ? 39 ? ? ? B9 ? ? ? F9 ? ? ? 97",
         "IsStruct": True,
      },
   },
   "Remote": {
      "FireServer": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F0 F3 03 02 AA F5 03 01 AA ? ? ? F9 F4 03 00 AA ? ? ? F9 ? ? ? F8 ? ? ? 97",
      },
      "FireAllClients": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? D0 F4 03 02 AA F5 03 01 AA ? ? ? F9 F3 03 00 AA ? ? ? F9 ? ? ? F8 ? ? ? 97 ? ? ? 37",
      },
      "InvokeServer": {
         "String": "InvokeServer can only be called from the client",
         "UseXref": True,
      },
      "InvokeClient": {
         "String": "InvokeClient: player %s must be a child of game.Players",
         "UseXref": True,
      },
      "OnServerEvent": {
         "String": "OnServerEvent can only be used on the server",
         "UseXref": True,
         "Xref": 2,
      },
      "OnClientEvent": {
         "String": "OnClientEvent can only be used on the client",
         "UseXref": True,
      },
      "OnClientInvoke": {
         "String": "OnClientInvoke can only be implemented on the client",
         "UseXref": True,
      },
      "OnServerInvoke": {
         "String": "OnServerInvoke can only be implemented on the server",
         "UseXref": True,
      },
   },
   "Telemetry": {
      "Ecv2Label": {
         "String": "ecsv2",
      },
      "Ecsv2Url": {
         "String": "https://ecsv2.roblox.com/client/pbe",
      },
      "ClientEndpoint": {
         "String": "https://client-telemetry.roblox.com",
      },
   },
   "BrowserService": {
      "ExecuteJavaScript": {
         "String": "[FLog::BrowserServiceDiagnose] BrowserServiceDiagnose BrowserService::executeJavaScript %s",
         "UseXref": True,
      },
      "CloseBrowserWindow": {
        "String": "[FLog::BrowserServiceDiagnose] BrowserServiceDiagnose BrowserService::closeBrowserWindow",
        "UseXref": True,
     },
     "BrowserWindowClosed": {
         "String": "[DFLog::StratusWebView] WebView bridge activated",
         "UseXref": True,
      },
      "JavaScriptCallback": {
         "String": "[FLog::BrowserServiceDiagnose] BrowserServiceDiagnose BrowserService::onServiceProvider",
         "UseXref": True,
      },
      "OpenBrowserWindow": {
         "String": "[FLog::BrowserServiceDiagnose] BrowserServiceDiagnose BrowserService::openBrowserWindow %s",
         "UseXref": True,
      },
      "SendCommand": {
         "String": "[FLog::BrowserServiceDiagnose] BrowserServiceDiagnose BrowserService::sendCommand %s",
         "UseXref": True,
      },
   },
   "Connection": {
      "Connect": {
         "String": "Function Event.Connect is not safe to call in parallel",
         "UseXref": True,
      },
      "ConnectParallel": {
         "String": "Function Event.ConnectParallel can only be used inside scripts",
         "UseXref": True,
      },
      "Disconnect": {
         "String": "Function Connection.Disconnect is not safe to call in parallel",
         "UseXref": True,
      },
      "Once": {
         "String": "Function Event.Once is not safe to call in parallel",
         "UseXref": True,
      },
      "Wait": {
         "String": "Wait() on a plugin-scoped event is not supported from a parallel context",
         "UseXref": True,
      },
   },
   "Memory": {
      "GetTotalMemoryUsageMb": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 97 ? ? ? 9E ? ? ? 52 01 01 27 1E 00 08 21 1E ? ? ? A8 C0 03 5F D6 ? ? ? D0",
      },
      "GetMemoryUsageMbForTag": {
         "Bytes": "? ? ? FC ? ? ? A9 ? ? ? F9 ? ? ? A9 ? ? ? 91 ? ? ? D0 F3 03 01 2A",
      },
   },
   "DataModel": {
      "HeartBeat": {
         "String": "[FLog::CloseDataModel] Create DataModel - heartbeat(%d)",
         "UseXref": True,
      },
      "Setup": {
         "String": "ContentInitResult",
         "UseXref": True,
      },
      "ClearContent": {
         "String": "[FLog::CloseDataModel] Clearing StarterPack -- %d Instances",
         "UseXref": True,
      },
      "HeartBeatJob": {
         "String": "[FLog::DataModelJobs] Heartbeat start, data model: %p",
         "UseXref": True,
      },
      "PhysicsJob": {
         "String": "[FLog::DataModelJobs] Physics Job start, data model: %p",
         "UseXref": True,
      },
      "GcStep": {
         "String": "[FLog::DataModelJobs] GC step start, data model: %p",
         "UseXref": True,
      },
   },
   "Misc": {
      "ResumeStart": {
         "String": "cannot resume non-suspended coroutine",
         "UseXref": True,
      },
      "pushinstance_registry": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? F9 F3 03 00 AA ? ? ? B4",
      },
      "Get_Property": {
         "String": "Unable to query property {}. It is not scriptable",
         "UseXref": True,
      },
      "queue_on_teleport": {
         "String": "Teleport timed out",
         "UseXref": True,
      },
      "RunService_RenderStepped": {
         "String": "RenderStepped event can only be used from local scripts",
         "UseXref": True,
      },
      "rbxcrash": {
         "String": "[LOGCHANNELS + 1] RBXCRASH: %s (%s)",
         "UseXref": True,
      },
      "enumgco": {
         "String": "instancemetatable",
         "UseXref": True,
      },
      "table_unpack": {
         "String": "too many results to unpack",
         "UseXref": True,
      },
      "Resume": {
         "String": "cannot resume dead coroutine",
         "UseXref": True,
      },
      "getfield": {
         "String": "field '%s' missing in date table",
         "UseXref": True,
      },
      "RenderJobConstructor": {
         "String": "RenderJobStoppedMutex",
         "UseXref": True,
      },
      "ScriptContextSpawn": {
         "String": "Behavior.ExportMethod",
         "UseXref": True,
      },
      "NetworkClient": {
         "String": "[FLog::Network] NetworkClient:Remove",
         "UseXref": True,
      },
      "Replicator": {
         "String": "[FLog::Network] Replicator destroyed: %p",
         "UseXref": True,
      },
      "String_Format": {
         "String": "invalid format (width or precision too long)",
         "UseXref": True,
      },
      "debug_profilebegin": {
         "String": "debug.profilebegin(string) parameter must be string, got an unexpected type. Not opening profile block.",
         "UseXref": True,
      },
      "debug_profileend": {
         "String": "debug.profileEnd() - No active profile annotation. At: %s",
         "UseXref": True,
      },
      "WaitForChild": {
         "String": "Infinite yield possible on '",
         "UseXref": True,
      },
      "SetParentInternal": {
         "Bytes": "? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? D0 ? ? ? F9 ? ? ? F9 ? ? ? F8 ? ? ? F9 1F 01 01 EB ? ? ? 54",
      },
      "PlayerVerifySetParent": {
         "String": "Parent of Player can not be changed",
         "UseXref": True,
      },
      "SetSandboxed": {
         "String": "Sandboxed cannot be changed on a %s",
         "UseXref": True,
      },
      "RenderViewBindWorkspace": {
         "String": "onWriteBorrow > currentThreadId: {}, history: {}",
         "UseXref": True,
      },
      "MarketPlaceService_PromptPremiumPurchase": {
         "String": "First argument to PromptPremiumPurchase must be a Player",
         "UseXref": True,
      },
      "RequireModuleScript": {
         "String": "require() should not be called on a destroyed ModuleScript, this will become an error in the future",
         "UseXref": True,
      },
      "ScriptsSignalConnect": {
         "String": "Expected function, got {}",
         "UseXref": True,
      },
      "GetDetailsForBundle": {
         "String": "AssetService::getDetailsForBundle",
         "UseXref": True,
      },
      "RegisterDataModelInstances": {
         "String": "{\n    Text: string,\n    ButtonType: Enum.NotificationButtonType,\n    OnActivated: () -> any\n}",
         "UseXref": True,
      },
      "TelemetryAddField": {
         "String": "_from_uint64_overflow",
         "UseXref": True,
      },
      "PerformCall": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 FD 03 00 91 F4 03 03 2A F3 03 00 AA",
      },
      "GetExtraSpace": {
         "Bytes": "? ? ? F9 C0 03 5F D6 ? ? ? D1 ? ? ? A9 ? ? ? A9 ? ? ? A9 ? ? ? 91 ? ? ? 90 F3 03 04 AA",
      },
      "SetExtraSpace": {
         "Bytes": "? ? ? F9 C0 03 5F D6 ? ? ? A9 ? ? ? F9 FD 03 00 91 F3 03 00 AA ? ? ? 52",
      },
      "ExtraSpaceCopyCtor": {
         "Bytes": "? ? ? A9 ? ? ? F9 ? ? ? A9 FD 03 00 91 ? ? ? A9 F4 03 01 AA F3 03 00 AA ? ? ? F9",
      },
      "ExtraSpaceLink": {
         "Bytes": "? ? ? F9 1F 01 00 EB ? ? ? 54 ? ? ? B4 ? ? ? F9 ? ? ? F9",
      },
      "ScriptContextFromState": {
         "Bytes": "? ? ? A9 FD 03 00 91 ? ? ? 97 ? ? ? F9 ? ? ? F9 ? ? ? A8 C0 03 5F D6 ? ? ? 91",
      },
      "ExtraContainerGet": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 08 AA ? ? ? B4 ? ? ? 97",
      },
      "ExtraContainerNew": {
         "Bytes": "? ? ? A9 ? ? ? A9 FD 03 00 91 F3 03 00 AA ? ? ? 52 ? ? ? 97 F4 03 00 AA ? ? ? F9",
      },
      "ExtraContainerRelease": {
         "Bytes": "? ? ? A9 ? ? ? F9 FD 03 00 91 F3 03 00 AA ? ? ? 12 E1 03 13 AA ? ? ? 94 ? ? ? 71 ? ? ? 54 E0 03 13 AA ? ? ? 94 E0 03 13 AA",
      },
      "NewStateWrapper": {
         "String": "Failed to create Lua state",
         "UseXref": True,
      },
      "tlsThreadContext": {
         "Bytes": "? ? ? ? ? ? ? 91 ? ? ? 15 ? ? ? A9",
      },
      "GlobalCallbacksGetter": {
         "Bytes": "? ? ? F9 ? ? ? 91 C0 03 5F D6 ? ? ? D1 ? ? ? A9 ? ? ? 91 ? ? ? 52",
      },
   },
} 
