import re
import random
import string
from pathlib import Path

# ================= RANDOM GENERATORS =================

def _rand_hex(n):
    return ''.join(random.choices('0123456789abcdef', k=n))

def _rand_uuid():
    return (
        f"{_rand_hex(8)}-{_rand_hex(4)}-4{_rand_hex(3)}-"
        f"{random.choice('89ab')}{_rand_hex(3)}-{_rand_hex(12)}"
    )

DEVICE_MODELS = [
    "samsung-SM-G991B", "samsung-SM-G998B", "samsung-SM-S908B",
    "Google-Pixel 7", "Google-Pixel 6", "Xiaomi-2201123G",
    "OnePlus-CPH2451", "OPPO-CPH2451", "vivo-V2145",
    "realme-RMX3491", "motorola-moto g(60)", "Nothing-A063",
]


# ================= PATCH FUNCTION =================

def apply_pub_patch(work_dir: str):
    """Patch Pubscale w0.smali — randomize tracking IDs + spoof device model"""
    print("🔍 Searching Pubscale w0 class...")
    patched = 0

    for f in Path(work_dir).rglob("*.smali"):
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        if 'Lcom/pubscale/sdkone/offerwall/w0;' not in content:
            continue

        new_content = content

        # 1. Device model spoof
        model = random.choice(DEVICE_MODELS)
        new_content = new_content.replace(
            'const-string v1, "samsung-SM-G991B"',
            f'const-string v1, "{model}"'
        )

        # 2. Randomize hardcoded fallback IDs (agar file mein const-string ke roop mein hain)
        #    w0 class mein ye randomHex16/64/UUID se generate hote hain,
        #    lekin agar koi fixed string ho to replace kar do
        new_content = re.sub(
            r'const-string v1, "[0-9a-f]{16}"',
            f'const-string v1, "{_rand_hex(16)}"',
            new_content
        )
        new_content = re.sub(
            r'const-string v1, "[0-9a-f]{64}"',
            f'const-string v1, "{_rand_hex(64)}"',
            new_content
        )
        new_content = re.sub(
            r'const-string v1, "[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"',
            f'const-string v1, "{_rand_uuid()}"',
            new_content
        )

        if new_content != content:
            f.write_text(new_content, encoding='utf-8')
            print(f"  ✅ Patched w0 class: {f}")
            print(f"     ↳ deviceModel = {model}")
            patched += 1

    print(f"📊 Summary -> w0 patched: {patched}")
    if patched == 0:
        print("⚠️ Warning: Pubscale w0 class not found or already patched.")
