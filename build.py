"""Build the Fabric mod with Java 25 and locally installed dependencies."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parent
VERSION = "1.0.0"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--minecraft", type=Path, required=True, help="Minecraft 26.3 client JAR")
    parser.add_argument("--mixin", type=Path, required=True, help="Fabric's Sponge Mixin JAR")
    parser.add_argument("--asm", type=Path, required=True, help="Fabric's ASM core JAR")
    parser.add_argument("--javac", default="javac", help="Java 25 compiler executable")
    args = parser.parse_args()
    dependencies = [args.minecraft, args.mixin, args.asm]
    for jar in dependencies:
        if not jar.is_file():
            parser.error(f"Missing dependency JAR: {jar}")

    output = ROOT / "build" / f"decocraft-depth-fix-{VERSION}.jar"
    output.parent.mkdir(exist_ok=True)
    source = ROOT / "src" / "main"
    with tempfile.TemporaryDirectory(dir=output.parent) as temporary:
        work = Path(temporary)
        classes = work / "classes"
        classes.mkdir()
        sources = sorted((source / "java").rglob("*.java"))
        subprocess.run(
            [args.javac, "--release", "25", "-encoding", "UTF-8", "-proc:none",
             "-cp", os.pathsep.join(str(jar.resolve()) for jar in dependencies),
             "-d", str(classes), *map(str, sources)],
            check=True,
        )
        artifact = work / output.name
        with ZipFile(artifact, "w") as archive:
            for directory in (classes, source / "resources"):
                for file in sorted(path for path in directory.rglob("*") if path.is_file()):
                    entry = ZipInfo(file.relative_to(directory).as_posix(), date_time=(2026, 12, 17, 0, 0, 0))
                    archive.writestr(entry, file.read_bytes(), compress_type=ZIP_DEFLATED)
        shutil.move(artifact, output)
    print(output.relative_to(ROOT))


if __name__ == "__main__":
    main()
