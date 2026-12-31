import re
from pathlib import Path

# ================= SMALI TEMPLATES =================

B_A_EMPTY = '''.method public final a()Ljava/util/ArrayList;
    .registers 2

    new-instance v0, Ljava/util/ArrayList;

    invoke-direct {v0}, Ljava/util/ArrayList;-><init>()V

    return-object v0
.end method'''

B_A_STRING_NULL = '''.method public final a(Ljava/lang/String;)Ljava/util/ArrayList;
    .registers 3

    const/4 v0, 0x0

    return-object v0
.end method'''

PATCHED_S_B = '''.method public final b(Lkotlin/coroutines/jvm/internal/ContinuationImpl;)Ljava/lang/Object;
    .registers 24

    move-object/from16 v1, p0

    move-object/from16 v0, p1

    instance-of v2, v0, Lcom/pubscale/sdkone/offerwall/r;

    if-eqz v2, :cond_17

    move-object v2, v0

    check-cast v2, Lcom/pubscale/sdkone/offerwall/r;

    iget v3, v2, Lcom/pubscale/sdkone/offerwall/r;->e:I

    const/high16 v4, -0x80000000

    and-int v5, v3, v4

    if-eqz v5, :cond_17

    sub-int/2addr v3, v4

    iput v3, v2, Lcom/pubscale/sdkone/offerwall/r;->e:I

    goto :goto_1c

    :cond_17
    new-instance v2, Lcom/pubscale/sdkone/offerwall/r;

    invoke-direct {v2, v1, v0}, Lcom/pubscale/sdkone/offerwall/r;-><init>(Lcom/pubscale/sdkone/offerwall/s;Lkotlin/coroutines/jvm/internal/ContinuationImpl;)V

    :goto_1c
    iget-object v0, v2, Lcom/pubscale/sdkone/offerwall/r;->c:Ljava/lang/Object;

    invoke-static {}, Lkotlin/coroutines/intrinsics/IntrinsicsKt;->getCOROUTINE_SUSPENDED()Ljava/lang/Object;

    move-result-object v3

    iget v4, v2, Lcom/pubscale/sdkone/offerwall/r;->e:I

    const-string v5, "additional_info"

    const-string v6, "type"

    const-string v7, "fraud_detected"

    const/4 v8, 0x2

    const/4 v9, 0x1

    const/4 v10, 0x0

    const/4 v11, 0x0

    if-eqz v4, :cond_44

    if-ne v4, v9, :cond_3c

    iget-object v3, v2, Lcom/pubscale/sdkone/offerwall/r;->b:Ljava/util/ArrayList;

    iget-object v2, v2, Lcom/pubscale/sdkone/offerwall/r;->a:Lcom/pubscale/sdkone/offerwall/s;

    invoke-static {v0}, Lkotlin/ResultKt;->throwOnFailure(Ljava/lang/Object;)V

    move-object v12, v3

    goto/16 :goto_21c

    :cond_3c
    new-instance v0, Ljava/lang/IllegalStateException;

    const-string v2, "call to \\'resume\\' before \\'invoke\\' with coroutine"

    invoke-direct {v0, v2}, Ljava/lang/IllegalStateException;-><init>(Ljava/lang/String;)V

    throw v0

    :cond_44
    invoke-static {v0}, Lkotlin/ResultKt;->throwOnFailure(Ljava/lang/Object;)V

    new-instance v4, Ljava/util/ArrayList;

    invoke-direct {v4}, Ljava/util/ArrayList;-><init>()V

    invoke-static {}, Lcom/pubscale/sdkone/offerwall/l;->a()Z

    move-result v0

    if-eqz v0, :cond_85

    const-string v0, "415"

    invoke-virtual {v4, v0}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    sget-object v0, Lcom/pubscale/sdkone/offerwall/o;->a:Lkotlin/Lazy;

    const-string v0, "emulator_detected"

    invoke-static {v6, v0}, Lkotlin/TuplesKt;->to(Ljava/lang/Object;Ljava/lang/Object;)Lkotlin/Pair;

    move-result-object v0

    invoke-static {v5, v11}, Lkotlin/TuplesKt;->to(Ljava/lang/Object;Ljava/lang/Object;)Lkotlin/Pair;

    move-result-object v12

    new-array v13, v8, [Lkotlin/Pair;

    aput-object v0, v13, v10

    const/4 v14, 0x1

    aput-object v12, v13, v14

    invoke-static {v13}, Landroidx/core/os/BundleKt;->bundleOf([Lkotlin/Pair;)Landroid/os/Bundle;

    move-result-object v0

    invoke-static {v7, v0}, Lcom/pubscale/sdkone/offerwall/o;->a(Ljava/lang/String;Landroid/os/Bundle;)V

    :cond_85
    iput-object v1, v2, Lcom/pubscale/sdkone/offerwall/r;->a:Lcom/pubscale/sdkone/offerwall/s;

    iput-object v4, v2, Lcom/pubscale/sdkone/offerwall/r;->b:Ljava/util/ArrayList;

    iput v9, v2, Lcom/pubscale/sdkone/offerwall/r;->e:I

    invoke-virtual {v1, v2}, Lcom/pubscale/sdkone/offerwall/s;->a(Lkotlin/coroutines/jvm/internal/ContinuationImpl;)Ljava/lang/Object;

    move-result-object v0

    if-ne v0, v3, :cond_94

    return-object v3

    :cond_94
    move-object v2, v1

    move-object v12, v4

    :goto_21c
    check-cast v0, Lkotlin/Pair;

    invoke-virtual {v0}, Lkotlin/Pair;->component1()Ljava/lang/Object;

    move-result-object v3

    check-cast v3, Lcom/pubscale/sdkone/offerwall/shields/models/BlackListedModel;

    invoke-virtual {v0}, Lkotlin/Pair;->component2()Ljava/lang/Object;

    move-result-object v0

    check-cast v0, Lcom/pubscale/sdkone/offerwall/x;

    if-eqz v0, :cond_24e

    iget-object v4, v0, Lcom/pubscale/sdkone/offerwall/x;->a:Ljava/lang/String;

    invoke-virtual {v12, v4}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    invoke-virtual {v2}, Ljava/lang/Object;->getClass()Ljava/lang/Class;

    sget-object v4, Lcom/pubscale/sdkone/offerwall/o;->a:Lkotlin/Lazy;

    iget-object v0, v0, Lcom/pubscale/sdkone/offerwall/x;->b:Ljava/lang/String;

    invoke-static {v6, v0}, Lkotlin/TuplesKt;->to(Ljava/lang/Object;Ljava/lang/Object;)Lkotlin/Pair;

    move-result-object v0

    invoke-static {v5, v11}, Lkotlin/TuplesKt;->to(Ljava/lang/Object;Ljava/lang/Object;)Lkotlin/Pair;

    move-result-object v4

    new-array v9, v8, [Lkotlin/Pair;

    aput-object v0, v9, v10

    const/4 v11, 0x1

    aput-object v4, v9, v11

    invoke-static {v9}, Landroidx/core/os/BundleKt;->bundleOf([Lkotlin/Pair;)Landroid/os/Bundle;

    move-result-object v0

    invoke-static {v7, v0}, Lcom/pubscale/sdkone/offerwall/o;->a(Ljava/lang/String;Landroid/os/Bundle;)V

    :cond_24e
    iget-object v0, v2, Lcom/pubscale/sdkone/offerwall/s;->b:Ljava/util/ArrayList;

    invoke-virtual {v0}, Ljava/util/ArrayList;->clear()V

    invoke-virtual {v12}, Ljava/util/ArrayList;->isEmpty()Z

    move-result v0

    if-eqz v0, :cond_2d5

    const-string v0, "420"

    invoke-virtual {v12, v0}, Ljava/util/ArrayList;->add(Ljava/lang/Object;)Z

    :cond_2d5
    sget-boolean v0, Lcom/pubscale/sdkone/offerwall/E;->a:Z

    const-string v0, "<this>"

    invoke-static {v2, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullParameter(Ljava/lang/Object;Ljava/lang/String;)V

    const-string v0, "getSimpleName(...)"

    const-string v2, "s"

    invoke-static {v2, v0}, Lkotlin/jvm/internal/Intrinsics;->checkNotNullExpressionValue(Ljava/lang/Object;Ljava/lang/String;)V

    new-instance v0, Ljava/lang/StringBuilder;

    const-string v3, "Fraud-Codes: "

    invoke-direct {v0, v3}, Ljava/lang/StringBuilder;-><init>(Ljava/lang/String;)V

    const/16 v19, 0x3e

    const/16 v20, 0x0

    const-string v13, ","

    const/4 v14, 0x0

    const/4 v15, 0x0

    const/16 v16, 0x0

    const/16 v17, 0x0

    const/16 v18, 0x0

    invoke-static/range {v12 .. v20}, Lkotlin/collections/CollectionsKt;->joinToString$default(Ljava/lang/Iterable;Ljava/lang/CharSequence;Ljava/lang/CharSequence;Ljava/lang/CharSequence;ILjava/lang/CharSequence;Lkotlin/jvm/functions/Function1;ILjava/lang/Object;)Ljava/lang/String;

    move-result-object v3

    invoke-virtual {v0, v3}, Ljava/lang/StringBuilder;->append(Ljava/lang/String;)Ljava/lang/StringBuilder;

    invoke-virtual {v0}, Ljava/lang/StringBuilder;->toString()Ljava/lang/String;

    move-result-object v0

    filled-new-array {v0}, [Ljava/lang/String;

    move-result-object v0

    invoke-static {v2, v0}, Lcom/pubscale/sdkone/offerwall/E;->a(Ljava/lang/String;[Ljava/lang/String;)V

    return-object v12
.end method'''


# ================= PATCH FUNCTION =================

def apply_pubscale_patch(work_dir: str):
    """Patch Pubscale b.smali and s.smali (FreeCoin / WolfCash)"""
    print("🔍 Searching Pubscale classes (b & s)...")
    patched_b = 0
    patched_s = 0

    for f in Path(work_dir).rglob("*.smali"):
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        # Patch b.smali (Package Detection)
        if 'Lcom/pubscale/sdkone/offerwall/b;' in content:
            new_content = re.sub(
                r'\.method public final a\(\)Ljava/util/ArrayList;.*?\.end method',
                B_A_EMPTY, content, count=1, flags=re.DOTALL
            )
            new_content = re.sub(
                r'\.method public final a\(Ljava/lang/String;\)Ljava/util/ArrayList;.*?\.end method',
                B_A_STRING_NULL, new_content, count=1, flags=re.DOTALL
            )
            if new_content != content:
                f.write_text(new_content, encoding='utf-8')
                print(f"  ✅ Patched b class: {f}")
                patched_b += 1

        # Patch s.smali (Fraud Checks)
        if 'Lcom/pubscale/sdkone/offerwall/s;' in content:
            new_content = re.sub(
                r'\.method public final b\(Lkotlin/coroutines/jvm/internal/ContinuationImpl;\)Ljava/lang/Object;.*?\.end method',
                PATCHED_S_B, content, count=1, flags=re.DOTALL
            )
            if new_content != content:
                f.write_text(new_content, encoding='utf-8')
                print(f"  ✅ Patched s class: {f}")
                patched_s += 1

    print(f"📊 Summary -> b patched: {patched_b}, s patched: {patched_s}")
    if patched_b == 0 and patched_s == 0:
        print("⚠️ Warning: Pubscale classes not found or already patched.")
