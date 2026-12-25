"""Install the locked dependencies. Uses only the standard library, so it runs on a clean machine."""
import argparse
import json
import os
import sys

from .common import ROOT, Problem, run


def install(dry_run):
    if not (sys.platform.startswith("linux") or sys.platform=="win32"):
        raise Problem("Use Windows or Linux.")
    if not (3,10)<=sys.version_info[:2]<(3,15):
        raise Problem("Use Python 3.10-3.14.")
    venv=ROOT/".venv"
    python=venv/("Scripts/python.exe" if os.name=="nt" else "bin/python")
    if not dry_run:
        if not python.is_file():
            run([sys.executable,"-m","venv",str(venv)],timeout=300,capture=False)
        run([str(python),"-m","pip","--isolated","install","--require-hashes","--disable-pip-version-check",
             "--no-cache-dir","--index-url","https://pypi.org/simple","-r",str(ROOT/"requirements.txt")],timeout=600,capture=False)
    return {"interpreter":str(python),"dry_run":dry_run}


def main(arguments=None):
    parser=argparse.ArgumentParser(prog="python -m container_platform.installer",description=__doc__)
    parser.add_argument("--dry-run",action="store_true",help="Show the interpreter without installing.")
    args=parser.parse_args(arguments)
    try:
        print(json.dumps(install(args.dry_run),indent=2))
    except Problem as error:
        print(f"error: {error}",file=sys.stderr)
        return 1
    return 0


if __name__=="__main__":
    raise SystemExit(main())
