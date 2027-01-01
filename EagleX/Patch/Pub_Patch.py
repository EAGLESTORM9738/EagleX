import re
import random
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


# ================= PATCHED SMALI FOR u0 =================

PATCHED_U0_INVOKE = '''.method public final invokeSuspend(Ljava/lang/Object;)Ljava/lang/Object;
    .registers 4

    invoke-static {}, Lkotlin/coroutines/intrinsics/IntrinsicsKt;->getCOROUTINE_SUSPENDED()Ljava/lang/Object;

    invoke-static {p1}, Lkotlin/ResultKt;->throwOnFailure(Ljava/lang/Object;)V

    new-instance v0, Ljava/lang/StringBuilder;

    invoke-direct {v0}, Ljava/lang/StringBuilder;-><init>()V

    const-string v1, "0123456789abcdef"

    const/4 v2, 0x0

    :goto_0
    const/16 v3, 0x10

    if-ge v2, v3, :cond_1

    new-instance v3, Ljava/util/Random;

    invoke-direct {v3}, Ljava/util/Random;-><init>()V

    invoke-virtual {v3}, Ljava/util/Random;->nextInt()I

    move-result v3

    invoke-static {v3}, Ljava/lang/Math;->abs(I)I

    move-result v3

    rem-int/lit8 v3, v3, 0x10

    invoke-virtual {v1, v3}, Ljava/lang/String;->charAt(I)C

    move-result v3

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(C)Ljava/lang/StringBuilder;

    add-int/lit8 v2, v2, 0x1

    goto :goto_0

    :cond_1
    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    return-object v0
.end method'''


# ================= PATCH FUNCTION =================

def apply_pub_patch(work_dir: str):
    """Patch Pubscale — w0 mile to w0, warna fallback u0"""
    print("🔍 Searching Pubscale class...")

    smali_files = list(Path(work_dir).rglob("*.smali"))
    w0_files = []
    u0_files = []

    for f in smali_files:
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        if 'Lcom/pubscale/sdkone/offerwall/w0;' in content:
            w0_files.append((f, content))
        elif 'Lcom/pubscale/sdkone/offerwall/u0;' in content:
            u0_files.append((f, content))

    patched = 0

    # ---------------- w0 mile to w0 patch karo ----------------
    if w0_files:
        print("✅ Class found, patching...")
        for f, content in w0_files:
            new_content = content

            model = random.choice(DEVICE_MODELS)
            new_content = new_content.replace(
                'const-string v1, "samsung-SM-G991B"',
                f'const-string v1, "{model}"'
            )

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
                patched += 1

    # ---------------- w0 nahi mila to u0 patch karo ----------------
    elif u0_files:
        print("✅ Class found, patching...")
        for f, content in u0_files:
            new_content = re.sub(
                r'\.method public final invokeSuspend\(Ljava/lang/Object;\)Ljava/lang/Object;.*?\.end method',
                PATCHED_U0_INVOKE,
                content,
                count=1,
                flags=re.DOTALL
            )

            if new_content != content:
                f.write_text(new_content, encoding='utf-8')
                patched += 1

    else:
        print("⚠️ Class not found.")

    print("📊 Patch Done.")
