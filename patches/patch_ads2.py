#!/usr/bin/env python3
"""Follow-up patch: neutralise HsHelper.v(Runnable) — the OLD-model ad-SDK init path
(used when AB switch ad_init_new_switch_39 is off). Same treatment as P3: run the
continuation, never call TAdManager.init."""
import re
import sys
from pathlib import Path

path = Path("/home/z/my-project/work/decoded/smali_classes4/net/bat/store/ad/HsHelper.smali")
src = path.read_text(encoding="utf-8")
pat = re.compile(
    r"(\.method public v\(Ljava/lang/Runnable;\)V\n)(.*?)(\n\.end method)",
    re.DOTALL,
)
m = pat.search(src)
if not m:
    print("[FAIL] v() not found")
    sys.exit(1)
body = """    .locals 1

    invoke-interface {p1}, Ljava/lang/Runnable;->run()V

    return-void
"""
src = src[: m.start()] + m.group(1) + body + m.group(3) + src[m.end():]
path.write_text(src, encoding="utf-8")
print("[OK] P3b: HsHelper.v(Runnable)V init path neutralised")
