"""Compare installed skill contents to this release without running any skill."""
import argparse
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from install import SOURCE, check_source, fingerprint, inventory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, help="Check this project's skills instead of global skills")
    root = (parser.parse_args().project or Path.home()).expanduser().resolve()
    target = root / ".agents" / "skills"
    manifest = check_source()["skills"]
    print("Checking", target)
    passed = 0
    for name, expected in manifest.items():
        try:
            files = inventory(target / name)
        except (OSError, ValueError) as error:
            print(name, error)
            continue
        if fingerprint(files) != expected["sha256"]:
            original = inventory(SOURCE / name)
            for path in sorted(original):
                if path not in files:
                    print(name, "missing", path)
                elif files[path] != original[path]:
                    print(name, "modified", path)
            for path in sorted(set(files) - set(original)):
                print(name, "extra", path)
        else:
            passed += 1
    print(f"{passed}/{len(manifest)} folders identical to the release.")
    return int(passed != len(manifest))


if __name__ == "__main__":
    sys.exit(main())
