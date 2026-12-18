#!/usr/bin/env python3
"""AHA Games (net.bat.store) ad-removal patch set.

Layered patches, each using the app's own "no ad available" branch:
  P1  AdShieldManager.x(String)Z            -> always true  = "shield ads" (the app's master gate:
      popups, banners, anchored ads, JS-bridge queries, preloads, home/mine slots)
  P2  AdHolder.j(AdHolder)Z                 -> always false = no loaded ad is ever usable
  P3  HsHelper.u(Runnable)V                 -> run continuation only; TAdManager.init (hisavana ->
      AdMob/FB/Pangle/Mintegral) never runs, so the whole ad subsystem never starts
  P4  SplashObserver.a(Response)V           -> treat every splash-ad response as "none";
      startup splash ad never displays, routing continues normally
  P5  AndroidManifest.xml                   -> drop AdMob MobileAdsInitProvider and
      Facebook AudienceNetworkContentProvider (auto-init entry points)
"""
import re
import sys
from pathlib import Path

DECODED = Path("/home/z/my-project/work/decoded")
LOG = []


def replace_method(rel_path, signature, new_body, desc):
    path = DECODED / rel_path
    src = path.read_text(encoding="utf-8")
    pat = re.compile(
        r"(\.method[^\n]*" + re.escape(signature) + r"\n)(.*?)(\n\.end method)",
        re.DOTALL,
    )
    m = pat.search(src)
    if not m:
        print(f"[FAIL] {desc}: method not found -> {rel_path} :: {signature}")
        sys.exit(1)
    src = src[: m.start()] + m.group(1) + new_body + m.group(3) + src[m.end():]
    path.write_text(src, encoding="utf-8")
    LOG.append(f"P:{rel_path}::{signature}")
    print(f"[OK] {desc}: {rel_path} :: {signature}")


def remove_manifest(needle, desc):
    path = DECODED / "AndroidManifest.xml"
    src = path.read_text(encoding="utf-8")
    if needle not in src:
        print(f"[FAIL] {desc}: manifest entry not found -> {needle[:60]}...")
        sys.exit(1)
    src = src.replace(needle, "")
    path.write_text(src, encoding="utf-8")
    LOG.append(f"M:AndroidManifest.xml::{needle[:40]}")
    print(f"[OK] {desc}: removed provider entry")


# ---------------------------------------------------------------- P1
replace_method(
    "smali_classes4/net/bat/store/ad/shield/AdShieldManager.smali",
    "x(Ljava/lang/String;)Z",
    """    .locals 1

    const/4 v0, 0x1

    return v0
""",
    "P1 shield-gate always-on",
)

# ---------------------------------------------------------------- P2
replace_method(
    "smali_classes4/net/bat/store/ad/listener/AdHolder.smali",
    "j(Lnet/bat/store/ad/listener/AdHolder;)Z",
    """    .locals 1

    const/4 v0, 0x0

    return v0
""",
    "P2 readiness-gate always-false",
)

# ---------------------------------------------------------------- P3
replace_method(
    "smali_classes4/net/bat/store/ad/HsHelper.smali",
    "u(Ljava/lang/Runnable;)V",
    """    .locals 1

    invoke-interface {p1}, Ljava/lang/Runnable;->run()V

    return-void
""",
    "P3 ad-SDK init kill (keeps continuation chain)",
)

# ---------------------------------------------------------------- P4
replace_method(
    "smali_classes5/net/bat/store/widget/SplashObserver.smali",
    "a(Lnet/bat/store/repo/impl/SplashAdManager$Response;)V",
    """    .locals 1

    iget-object v0, p0, Lnet/bat/store/widget/SplashObserver;->a:Lnet/bat/store/work/SplashRouteController;

    if-nez v0, :cond_0

    return-void

    :cond_0
    invoke-static {}, Lnet/bat/store/ad/SplashAdHelper;->a()Landroidx/lifecycle/s;

    move-result-object v0

    invoke-virtual {v0, p0}, Landroidx/lifecycle/LiveData;->n(Landroidx/lifecycle/t;)V

    iget-object v0, p0, Lnet/bat/store/widget/SplashObserver;->a:Lnet/bat/store/work/SplashRouteController;

    invoke-virtual {v0}, Lnet/bat/store/work/SplashRouteController;->h()V

    return-void
""",
    "P4 startup splash-ad suppressed",
)

# ---------------------------------------------------------------- P5
remove_manifest(
    '<provider android:authorities="net.bat.store.mobileadsinitprovider" '
    'android:exported="false" android:initOrder="100" '
    'android:name="com.google.android.gms.ads.MobileAdsInitProvider"/>',
    "P5a AdMob auto-init provider",
)
remove_manifest(
    '<provider android:authorities="net.bat.store.AudienceNetworkContentProvider" '
    'android:exported="false" '
    'android:name="com.facebook.ads.AudienceNetworkContentProvider"/>',
    "P5b Facebook Audience Network auto-init provider",
)

Path("/home/z/my-project/work/patch_log.txt").write_text("\n".join(LOG), encoding="utf-8")
print(f"\nAll {len(LOG)} patches applied successfully.")
