# Ida Pro Wevorn Offsets Dumper v2
import importlib.util
import ida_idaapi
import ida_bytes
import ida_funcs
import idautils
import ida_name
import ida_ida
import ida_ua
import time
import os

'''
Targets = { 
   "Luau": {
      "PerformPurchase": {
         "String": "PerformPurchase", # Строка для поиска (Обязательное поле)
         "String_Contains": False, # Точный поиск (по умолчанию False)
         "UseXref": True, # Переходить по xref у строки к другим адресам (по умолчанию False)
         "Xref": 1, # Выбрать xref вручную (Приоритет над UseXref, по умолчанию отключено)
         "Xref_Max": 2, # Максимальное количество xref у строки (по умолчанию отключено)
         "Xref_Min": 1, # Минимальное количество xref у строки (по умолчанию отключено)
         "Xref_Count": 1, # Количество xref у строки (по умолчанию отключено)
         "Xref_Count_On_Xref": 1, # Количество xref у найденной функции (по умолчанию отключено)
         "Xref_Min_On_Xref": 2, # Минимальное количество xref у нейденной функции (по умолчанию отключено)
         "Xref_Max_On_Xref": 10, # Максимальное количество xref у нейденной функции (по умолчанию отключено)
         "Xref_Function_Size_Min": 1, # Минимальный размер найденной функции (по умолчанию отключено)
         "Xref_Function_Size_Max": 1, # Максимальный размер найденной функции (по умолчанию отключено)
         "Bytes": "", # Поиск по байтам (высший приоритет, по умолчанию отключено)
         "IsStruct": False, # Является ли структурой (по умолчанию отелючено) (работает только вместе с поиском по байтам)
         "IsData": False, # Является ли Data (поиск по строке к LOC) (по умолчанию отключено)
         "Data_Size_Min": 100, # Минимальный размер функции у даты (по умолчанию отключено)
         "Data_Size_Max": 500, # Максимальный размер функции у даты (по умолчанию отключено)
      },
   },
}
'''

Desktop = os.path.join(os.path.expanduser("~"), "Desktop")
TargetsPath = os.path.join(Desktop, "RbxDumper", "Targets.py")
Spec = importlib.util.spec_from_file_location("Targets", TargetsPath)
Module = importlib.util.module_from_spec(Spec)
Spec.loader.exec_module(Module)
Targets = Module.Targets
StartTime = time.perf_counter()

Results = {category: {} for category in Targets}
ContainsTargets = []
ExactTargets = {}
for category, functions in Targets.items():
   for name, data in functions.items():
      if data.get("Bytes", ""):
         continue
      Target = (category, name, data)
      if data.get("String_Contains", False):
         ContainsTargets.append(Target)
      else:
         ExactTargets.setdefault(data["String"], []).append(Target)

XrefCache = {}
for category, functions in Targets.items():
   for name, data in functions.items():
      Bytes = data.get("Bytes", "")
      if not Bytes:
         continue
      Bytes = " ".join(Bytes.split())
      Address = ida_bytes.find_bytes(Bytes, ida_ida.inf_get_min_ea(), ida_ida.inf_get_max_ea())
      if Address == ida_idaapi.BADADDR:
         continue
      if data.get("IsStruct", False):
         Instruction = ida_bytes.get_dword(Address)
         Insn = ida_ua.insn_t()
         ida_ua.decode_insn(Insn, Address)
         Offset = (Instruction >> 10) & 0xFFF
         if Insn.get_canon_mnem() in ("ADD", "SUB"):
            if Instruction & (1 << 22):
               Offset <<= 12
         elif Insn.get_canon_mnem() in ("LDR", "STR"):
            Scale = (Instruction >> 30) & 3
            Offset *= 1 << Scale
         Results[category][name] = [Offset]
      else:
         Function = ida_funcs.get_func(Address)
         if Function:
            Address = Function.start_ea
         Results[category][name] = [Address]
                  
for string in idautils.Strings():
   String = str(string)
   Matches = list(ExactTargets.get(String, []))
   for Target in ContainsTargets:
      if Target[2]["String"] in String:
         Matches.append(Target)
   for category, name, data in Matches:
      Addresses = []
      if data.get("Xref", 0) > 0 or data.get("UseXref", False):
         Xrefs = list(idautils.XrefsTo(string.ea))
         for index, xref in enumerate(Xrefs, 1):
            if data.get("Xref", 0) > 0 and index != data["Xref"]:
               continue
            if data.get("IsData", False):
               Address = ida_bytes.get_qword(xref.frm - 8)
               if not ida_name.get_name(Address).startswith("loc_"):
                  continue
               Function = ida_funcs.get_func(Address)
               if not Function:
                  continue
               DataSize = Function.end_ea - Address
               if data.get("Data_Size_Min", 0) and DataSize < data["Data_Size_Min"]:
                  continue
               if data.get("Data_Size_Max", 0) and DataSize > data["Data_Size_Max"]:
                  continue
            else:
               Function = ida_funcs.get_func(xref.frm)
               if not Function:
                  continue
               Address = Function.start_ea
               Size = Function.end_ea - Address
               if data.get("Xref_Function_Size_Min", 0) and Size < data["Xref_Function_Size_Min"]:
                  continue
               if data.get("Xref_Function_Size_Max", 0) and Size > data["Xref_Function_Size_Max"]:
                  continue
               if any(key in data for key in ("Xref_Count_On_Xref", "Xref_Min_On_Xref", "Xref_Max_On_Xref")):
                  Count = sum(1 for _ in idautils.XrefsTo(Address))
                  if "Xref_Count_On_Xref" in data and Count != data["Xref_Count_On_Xref"]:
                     continue
                  if data.get("Xref_Min_On_Xref", 0) and Count < data["Xref_Min_On_Xref"]:
                     continue
                  if data.get("Xref_Max_On_Xref", 0) and Count > data["Xref_Max_On_Xref"]:
                     continue
            if Address not in Addresses:
               Addresses.append(Address)
         Count = len(Xrefs)
         if data.get("Xref_Count", 0) and Count != data["Xref_Count"]:
            continue
         if data.get("Xref_Min", 0) and Count < data["Xref_Min"]:
            continue
         if data.get("Xref_Max", 0) and Count > data["Xref_Max"]:
            continue
         Found = Results[category].setdefault(name, [])
         for Address in Addresses:
            if Address not in Found:
               Found.append(Address)
      else:
         Found = Results[category].setdefault(name, [])
         if string.ea not in Found:
            Found.append(string.ea)
               
Desktop = os.path.join(os.path.expanduser("~"), "Desktop")
OutputPath = os.path.join(os.path.dirname(TargetsPath), "offsets.h")

with open(OutputPath, "w", encoding="utf-8") as file:
   file.write("// Version: v750\n")
   file.write(f"// Duration: {time.perf_counter() - StartTime:.3f}s\n")
   file.write("#pragma once\n")
   file.write("#include <cstdint>\n\n")
   file.write("namespace Roblox {\n")
   for category, functions in Targets.items():
      file.write(f"   namespace {category} {{\n")
      for name in functions:
         Found = Results[category].get(name, [])
         if not Found:
            file.write(f"      // {name} - Not found\n")
            continue
         for index, address in enumerate(Found):
            symbol = name if len(Found) == 1 else f"{name}_{index + 1}"
            Type = "int" if functions[name].get("IsStruct", False) else "std::uintptr_t"
            file.write(f"      constexpr {Type} {symbol} = 0x{address:x};\n")
      file.write("   }\n")
   file.write("}\n")
