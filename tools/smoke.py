"""Compile and run the archived Android AUTO tests using a local JDK."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import subprocess

source = Path(__file__).resolve().parents[1] / "Source"
app = source / "android/app/src/main/java/cn/acg138/rover"
tests = source / "tests/auto_phone"
service = (app / "SemanticTaskService.java").read_text(encoding="utf8")
method = service[service.index(" public static void awaitRevocationForAuto()"):service.index(" private ScheduledExecutorService heartbeat,reader;")]
activity = (app / "MainActivity.java").read_text(encoding="utf8").split("    private void startAutomatic(){", 1)[1].split("    private final class Bridge", 1)[0]
assert activity.index("awaitRevocationForAuto();") < activity.index('postControl("stop"') < activity.index("AutoSwitch.execute(")
phone = (app / "AutoSwitch.java").read_text(encoding="utf8")
server = (source / "board/phone_auto_switch.h").read_text(encoding="utf8")
assert int(re.search(r"expires-issued>(\d+)", phone)[1]) == int(re.search(r"PHONE_AUTO_INTENT_US\s+UINT64_C\((\d+)\)", server)[1]) == 8000000
with TemporaryDirectory() as tmp:
    fixture = Path(tmp) / "SemanticTaskService.java"
    fixture.write_text("package cn.acg138.rover;\nimport java.io.*; import java.util.concurrent.*;\nfinal class SemanticTaskService { static Future<?> revocation;\n" + method + "}\n", encoding="utf8")
    subprocess.run(["javac", "-encoding", "UTF-8", "-d", tmp, app / "AutoSwitch.java", fixture, tests / "AutoSwitchTest.java", tests / "RevocationTest.java"], check=True)
    for test in ["AutoSwitchTest", "RevocationTest"]:
        subprocess.run(["java", "-cp", tmp, "cn.acg138.rover." + test], check=True)
print("PASS start order and 8-second client/server token lifetime")
