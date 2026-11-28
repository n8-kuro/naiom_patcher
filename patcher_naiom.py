from pathlib import Path 
import shutil
import sys 

TARGET_DLL = Path("dinput8.dll")
BACKUP_DLL = Path("dinput8.dll.bak")
WINDOW_SIZE = 440

PATCHES = [
    {
        "name": "Pattern 1 (0x86C6B4 -> 0x86CAD4)",
        "old_hint": "B9 B4 C6 86 00",
        "new_hint": "B9 D4 CA 86 00",
        "replacements": [
            ("41 bb ff 00 00 00", "41 bb ff ff 00 00"),
            ("b8 a0 00 00 00", "b8 ff ff 00 00"),
            ("c7 84 24 20 02 00 00 06 00 00 00", "c7 84 24 20 02 00 00 ff ff 00 00"),
            ("41 ba 8b 00 00 00", "41 ba ff ff 00 00"),
            ("b9 45 00 00 00", "b9 ff ff 00 00"),
            ("b8 41 00 00 00", "b8 ff ff 00 00"),
            ("c7 84 24 a8 01 00 00 f7 00 00 00", "c7 84 24 a8 01 00 00 ff ff 00 00"),
            ("b8 01 00 00 00", "b8 ff ff 00 00"),
        ],
    },
    {
        "name": "Pattern 2 (0x7DB2C0 -> 0x7DB6C0)",
        "old_hint": "c7 85 80 00 00 00 c0 b2 7d 00",
        "new_hint": "c7 85 80 00 00 00 c0 b6 7d 00",
        "replacements": [
            ("c7 45 a4 81 00 f0 00", "c7 45 a4 81 00 ff ff"),
            ("c7 45 a8 57 00 49 00", "c7 45 a8 ff ff ff ff"),
            ("c7 45 ac 01 00 8b 00", "c7 45 ac ff ff 8b 00"),
            ("c7 45 b4 70 00 56 00", "c7 45 b4 ff ff ff ff"),
            ("c7 45 b8 f5 00 00 00", "c7 45 b8 ff ff ff ff"),
        ],
    },
    {
        "name": "Pattern 3 (0x86BEF0 -> 0x86C310)",
        "old_hint": "41 b9 f0 be 86 00",
        "new_hint": "41 b9 10 c3 86 00",
        "replacements": [
            ("b8 a0 00 00 00", "b8 ff ff 00 00"),
            ("41 bb c0 00 00 00", "41 bb ff ff 00 00"),
            ("c7 84 24 e0 01 00 00 a6 00 00 00", "c7 84 24 e0 01 00 00 ff ff 00 00"),
            ("b8 bc 00 00 00", "b8 ff ff 00 00"),
            ("c7 84 24 70 01 00 00 b4 00 00 00", "c7 84 24 70 01 00 00 ff ff 00 00"),
        ],
    },
    {
        "name": "Pattern 4 (0x48A9C3 -> 0x48AAC3)",
        "old_hint": "48 c7 85 80 00 00 00 c3 a9 48 00",
        "new_hint": "48 c7 85 80 00 00 00 c3 aa 48 00",
        "replacements": [
            ("c7 45 80 e8 00 88 00", "c7 45 80 e8 00 ff ff"),
            ("c7 45 84 b2 00 2b 00", "c7 45 84 ff ff 2b 00"),
        ],
    },
    {
        "name": "Pattern 5 (0x73F7A0 -> 0x73F8A0)",
        "old_hint": "48 c7 85 80 00 00 00 a0 f7 73 00",
        "new_hint": "48 c7 85 80 00 00 00 a0 f8 73 00",
        "replacements": [
            ("c7 45 bc 5e 00 64 00", "c7 45 bc ff ff ff ff"),
        ],
    },
    {
        "name": "Pattern 6 (0x41B180 -> 0x41CB40)",
        "old_hint": "48 c7 85 80 00 00 00 80 b1 41 00",
        "new_hint": "48 c7 85 80 00 00 00 40 cb 41 00",
        "replacements": [
            ("c7 45 c0 fc 00 7f 00", "c7 45 c0 ff ff ff ff"),
            ("c7 45 d8 30 00 d5 00", "c7 45 d8 ff ff ff ff"),
            ("c7 45 f0 44 00 d5 00", "c7 45 f0 ff ff ff ff"),
        ],
    },
    {
        "name": "Pattern 7 (0x44E650 -> 0x44FF50)",
        "old_hint": "48 c7 85 80 00 00 00 50 e6 44 00",
        "new_hint": "48 c7 85 80 00 00 00 50 ff 44 00",
        "replacements": [
            ("c7 45 b8 80 00 2f 00", "c7 45 b8 80 00 ff ff"),
            ("c7 45 f4 a2 00 69 00", "c7 45 f4 ff ff ff ff"),
        ],
    },
    {
        "name": "Pattern 8 (0x4259E0 -> 0x427360)",
        "old_hint": "48 c7 85 80 00 00 00 e0 59 42 00",
        "new_hint": "48 c7 85 80 00 00 00 60 73 42 00",
        "replacements": [
            ("c7 45 ac e8 00 15 00", "c7 45 ac e8 00 ff ff"),
            ("c7 45 b0 32 00 d3 00", "c7 45 b0 ff ff d3 00"),
            ("c7 45 bc e8 00 3d 00", "c7 45 bc e8 00 ff ff"),
            ("c7 45 c0 c2 00 03 00", "c7 45 c0 ff ff 03 00"),
            ("c7 45 e0 e8 00 c7 00", "c7 45 e0 e8 00 ff ff"),
            ("c7 45 e4 f3 00 5a 00", "c7 45 e4 ff ff 5a 00"),
        ],
    },
    {
        "name": "Pattern 9 (0x4622D0 -> 0x463BD0)",
        "old_hint": "48 c7 85 80 00 00 00 d0 22 46 00",
        "new_hint": "48 c7 85 80 00 00 00 d0 3b 46 00",
        "replacements": [
            ("c7 45 a8 e8 00 27 00", "c7 45 a8 e8 00 ff ff"),
            ("c7 45 ac 69 00 cf 00", "c7 45 ac ff ff cf 00"),
            ("c7 45 c0 e8 00 1b 00", "c7 45 c0 e8 00 ff ff"),
            ("c7 45 c4 69 00 cf 00", "c7 45 c4 ff ff cf 00"),
            ("c7 45 d8 e8 00 0f 00", "c7 45 d8 e8 00 ff ff"),
            ("c7 45 dc 69 00 cf 00", "c7 45 dc ff ff cf 00"),
            ("c7 45 f0 e8 00 03 00", "c7 45 f0 e8 00 ff ff"),
            ("c7 45 f4 69 00 cf 00", "c7 45 f4 ff ff cf 00"),
        ],
    },
    {
        "name": "Pattern 10 (0x93CED0 -> 0x93D490)",
        "old_hint": "48 c7 85 80 00 00 00 d0 ce 93 00",
        "new_hint": "48 c7 85 80 00 00 00 90 d4 93 00",
        "replacements": [
            ("c7 45 ac 76 00 39 00", "c7 45 ac ff ff ff ff"),
            ("c7 45 bc de 00 af 00", "c7 45 bc ff ff af 00"),
        ],
    },
    {
        "name": "Pattern 11 (0x951E10 -> 0x9526F0)",
        "old_hint": "48 c7 85 80 00 00 00 10 1e 95 00",
        "new_hint": "48 c7 85 80 00 00 00 f0 26 95 00",
        "replacements": [
            ("c7 45 94 42 00 ea 00", "c7 45 94 ff ff ff ff"),
        ],
    },
]

def apply_patch(data: bytearray, patch: dict) -> bytearray:
    old_hint = bytes.fromhex(patch["old_hint"])
    new_hint = bytes.fromhex(patch["new_hint"])
    
    if old_hint in data:
        data = data.replace(old_hint, new_hint, 1)
    
    pos = data.find(new_hint)
    if pos == -1:
        raise RuntimeError(f"Не найден блок: {patch['name']}")
    
    start = max(0, pos - WINDOW_SIZE)
    chunk = bytes(data[start:pos])
    
    for old_hex, new_hex in patch["replacements"]:
        old_b = bytes.fromhex(old_hex)
        new_b = bytes.fromhex(new_hex)
        if old_b in chunk:
            chunk = chunk.replace(old_b, new_b)
    
    data[start:pos] = chunk
    return data

def main() -> int:
    print("=== NAIOM Compatibility Patcher (NieR:Automata november language update) ===\n")
    
    if not TARGET_DLL.exists():
        print(f"[ERROR] File '{TARGET_DLL}' not found in the current folder.")
        print("Place the patcher in the NieR:Automata game folder, next to dinput8.dll.")
        return 1
    
    if not BACKUP_DLL.exists():
        shutil.copy2(TARGET_DLL, BACKUP_DLL)
        print(f"[OK] A backup copy has been created: {BACKUP_DLL}")
    
    data = bytearray(TARGET_DLL.read_bytes())
    
    for patch in PATCHES:
        data = apply_patch(data, patch)
        print(f"[OK] {patch['name']}")
        
    try:
        TARGET_DLL.write_bytes(data)
    except PermissionError:
        print(f"\n[ERROR] Cannot access '{TARGET_DLL}'. Close NieRAutomata.exe and try again.")
        return 1
    print("\n[DONE] All 11 patterns have been successfully applied!")

if __name__ == "__main__":
    try: 
        code = main()
    except Exception as exc:
        print(f"\n[ERROR] {exc}")
        code =1 
    input("\nPress ENTER to exit...")
    sys.exit(code)