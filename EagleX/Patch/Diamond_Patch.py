import re
from pathlib import Path

# ================= JAILMONKEY PATCHED SMALI =================

PATCHED_CONSTANTS = '''.method public getConstants()Ljava/util/Map;
    .registers 4

    new-instance v0, Ljava/util/HashMap;

    invoke-direct {v0}, Ljava/util/HashMap;-><init>()V

    const-string v1, "isJailBroken"

    const/4 v2, 0x0

    invoke-static {v2}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v1, "rootedDetectionMethods"

    new-instance v3, Ljava/util/HashMap;

    invoke-direct {v3}, Ljava/util/HashMap;-><init>()V

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v1, "hookDetected"

    invoke-static {v2}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v1, "canMockLocation"

    invoke-static {v2}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v1, "isOnExternalStorage"

    invoke-static {v2}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    const-string v1, "AdbEnabled"

    invoke-static {v2}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v3

    invoke-interface {v0, v1, v3}, Ljava/util/Map;->put(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;

    return-object v0
.end method'''

PATCHED_DEBUG = '''.method public isDebuggedMode(Lcom/facebook/react/bridge/Promise;)V
    .registers 2

    const/4 v0, 0x0

    invoke-static {v0}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v0

    invoke-interface {p1, v0}, Lcom/facebook/react/bridge/Promise;->resolve(Ljava/lang/Object;)V

    return-void
.end method'''

PATCHED_DEV = '''.method public isDevelopmentSettingsMode(Lcom/facebook/react/bridge/Promise;)V
    .registers 2

    const/4 v0, 0x0

    invoke-static {v0}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v0

    invoke-interface {p1, v0}, Lcom/facebook/react/bridge/Promise;->resolve(Ljava/lang/Object;)V

    return-void
.end method'''


# ================= VPN DETECT PATCHED SMALI =================

PATCHED_PROXY = '''.method public final detectProxy(Lcom/facebook/react/bridge/Promise;)V
    .registers 2

    const/4 v0, 0x0

    invoke-static {v0}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v0

    invoke-interface {p1, v0}, Lcom/facebook/react/bridge/Promise;->resolve(Ljava/lang/Object;)V

    return-void
.end method'''

PATCHED_VPN = '''.method public final detectVPN(Lcom/facebook/react/bridge/Promise;)V
    .registers 2

    const/4 v0, 0x0

    invoke-static {v0}, Ljava/lang/Boolean;->valueOf(Z)Ljava/lang/Boolean;

    move-result-object v0

    invoke-interface {p1, v0}, Lcom/facebook/react/bridge/Promise;->resolve(Ljava/lang/Object;)V

    return-void
.end method'''


# ================= PATCH FUNCTION =================

def apply_diamond_patch(work_dir: str):
    """Patch JailMonkeyModule + VpnDetectModule (Root/Debug/Hook + VPN/Proxy bypass)"""
    print("🔍 Searching Rooted class..")

    smali_files = list(Path(work_dir).rglob("*.smali"))
    jail_files = []
    vpn_files = []

    for f in smali_files:
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        if 'Lcom/gantix/JailMonkey/JailMonkeyModule;' in content:
            jail_files.append((f, content))
        elif 'Lcom/diamondwalafireffmaxredeemcode/VpnDetectModule;' in content:
            vpn_files.append((f, content))

    # ---------------- JailMonkey Patch ----------------
    if jail_files:
        print("✅ Class found, patching...")
        for f, content in jail_files:
            new_content = content

            new_content = re.sub(
                r'\.method public getConstants\(\)Ljava/util/Map;.*?\.end method',
                PATCHED_CONSTANTS,
                new_content,
                count=1,
                flags=re.DOTALL
            )

            new_content = re.sub(
                r'\.method public isDebuggedMode\(Lcom/facebook/react/bridge/Promise;\)V.*?\.end method',
                PATCHED_DEBUG,
                new_content,
                count=1,
                flags=re.DOTALL
            )

            new_content = re.sub(
                r'\.method public isDevelopmentSettingsMode\(Lcom/facebook/react/bridge/Promise;\)V.*?\.end method',
                PATCHED_DEV,
                new_content,
                count=1,
                flags=re.DOTALL
            )

            if new_content != content:
                f.write_text(new_content, encoding='utf-8')

    # ---------------- VPN Detect Patch ----------------
    if vpn_files:
        print("✅ Class found, patching...")
        for f, content in vpn_files:
            new_content = content

            new_content = re.sub(
                r'\.method public final detectProxy\(Lcom/facebook/react/bridge/Promise;\)V.*?\.end method',
                PATCHED_PROXY,
                new_content,
                count=1,
                flags=re.DOTALL
            )

            new_content = re.sub(
                r'\.method public final detectVPN\(Lcom/facebook/react/bridge/Promise;\)V.*?\.end method',
                PATCHED_VPN,
                new_content,
                count=1,
                flags=re.DOTALL
            )

            if new_content != content:
                f.write_text(new_content, encoding='utf-8')

    print("📊 Patch Done.")
