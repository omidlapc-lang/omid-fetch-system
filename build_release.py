import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WORK = ROOT / "build-work"
RELEASE = ROOT / "release"
PRODUCT = "OmidFetchSystem"
PORTABLE = RELEASE / "portable" / PRODUCT
ICON = ROOT / "assets" / "omid_fetch.ico"
CSC = Path(os.environ["WINDIR"]) / "Microsoft.NET" / "Framework64" / "v4.0.30319" / "csc.exe"


def compiler_base():
    return [CSC, "/nologo", "/target:winexe", "/codepage:65001",
            "/win32icon:" + str(ICON),
            "/reference:System.Windows.Forms.dll", "/reference:System.Drawing.dll",
            "/reference:System.IO.Compression.dll", "/reference:System.Core.dll"]


def package_installer(run):
    shutil.copytree(ROOT / "assets" / "licenses", PORTABLE / "_internal" / "assets" / "licenses", dirs_exist_ok=True)
    print("Compiling the uninstaller...", flush=True)
    run(compiler_base() + ["/define:UNINSTALLER", "/out:" + str(PORTABLE / "Uninstall.exe"),
                          ROOT / "installer" / "Setup.cs"])
    print("Packing the offline installer...", flush=True)
    payload = WORK / "payload.zip"
    with zipfile.ZipFile(payload, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for file in sorted(PORTABLE.rglob("*")):
            if file.is_file():
                archive.write(file, file.relative_to(PORTABLE).as_posix())
    run(compiler_base() + ["/resource:" + str(payload) + ",Omid.Payload.zip",
                            "/out:" + str(RELEASE / "OmidFetchSystem-Setup.exe"),
                            ROOT / "installer" / "Setup.cs"])


def main():
    if sys.version_info[:2] != (3, 13) or sys.maxsize <= 2**32:
        raise SystemExit("Build requires 64-bit Python 3.13.")
    if not CSC.is_file():
        raise SystemExit(".NET Framework compiler not found: " + str(CSC))
    WORK.mkdir(exist_ok=True)
    RELEASE.mkdir(exist_ok=True)
    env = dict(os.environ, OMID_BUILD="1")
    log_path = WORK / "build.log"
    with log_path.open("w", encoding="utf-8") as log:
        def run(args):
            subprocess.run([str(x) for x in args], cwd=ROOT, env=env, stdout=log,
                           stderr=subprocess.STDOUT, check=True)
        try:
            if "--package-only" not in sys.argv:
                print("Building Omid Fetch System...", flush=True)
                run([sys.executable, "-m", "PyInstaller", "--noconfirm", "--clean", "--onedir",
                 "--windowed", "--name", PRODUCT,
                 "--icon", ICON,
                 "--add-data", str(ROOT / "assets") + ";assets",
                 "--collect-all", "cv2", "--hidden-import", "win32clipboard",
                 "--hidden-import", "pynput.mouse._win32", "--hidden-import", "pynput.keyboard._win32",
                 "--distpath", RELEASE / "portable", "--workpath", WORK / "pyinstaller",
                 "--specpath", WORK, ROOT / "main.py"])
            package_installer(run)
        except subprocess.CalledProcessError:
            print("Build failed. See " + str(log_path), file=sys.stderr)
            return 1
    print("Installer: " + str(RELEASE / "OmidFetchSystem-Setup.exe"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
