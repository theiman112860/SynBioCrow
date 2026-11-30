#!/usr/bin/env python3
"""Publish exact V2.2 artifacts from a local directory with authenticated GitHub CLI.

Requires gh (authenticated with repo permissions). Does not rebuild or mutate artifacts.
Usage:
  python scripts/publish_master_v2_2.py --assets-dir /path/to/three/files
"""
import argparse, hashlib, pathlib, subprocess, sys

REPO = "theiman112860/SynBioCrow"
TAG = "synbiocrow-master-v2.2-candidate.1"
TARGET = "386e66f2f7f3ec71e1e827ed2076b3a423b94a05"
ASSETS = {
 "SynBioCrow_AUTONOMOUS_MASTER_V2_2.ipynb": "f20889e9204c5d81dedae1a9e4eb62cfe0a8ac07c559371746b6a4819203c60e",
 "SynBioCrow_AUTONOMOUS_MASTER_V2_2_SOURCE.zip": "8c9961dca47d42549414313b8490417aafe1f350106c8f0fca8df89b4ae041fe",
 "SynBioCrow_MASTER_V2_2_ALL_OUTPUTS.zip": "0f9d3407b6a40000203b21c0586557522a51548d46a1c172a22b5880992d1c11",
}
def run(*args):
    return subprocess.run(args, check=True, text=True, capture_output=True).stdout.strip()
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--assets-dir", type=pathlib.Path, required=True)
    p.add_argument("--dry-run", action="store_true")
    a=p.parse_args()
    paths=[]
    for name,expected in ASSETS.items():
        path=a.assets_dir/name
        if not path.is_file(): raise SystemExit(f"MISSING: {path}")
        actual=sha(path)
        if actual != expected: raise SystemExit(f"HASH MISMATCH: {name} {actual}")
        paths.append(str(path))
        print(f"VERIFIED {name} {actual}")
    if a.dry_run:
        print("DRY_RUN_PASS: all three exact artifacts verified; no GitHub mutations")
        return
    run("gh","auth","status")
    # Never overwrite or mutate an existing release/tag.
    existing=subprocess.run(["gh","release","view",TAG,"--repo",REPO],capture_output=True,text=True)
    if existing.returncode == 0: raise SystemExit("RELEASE ALREADY EXISTS: refusing to overwrite; verify manually")
    notes=("Recommended *candidate* scientific-integration baseline, not certified. "
           "225 candidate edges (216 preserved + 9 newly admitted), 81 ChemEnzy routes, "
           "0 certified pathways. Operational engine controller remains separate. "
           "See CURRENT_RECOMMENDED_BASELINE.md and issue #12.")
    url=run("gh","release","create",TAG,*paths,"--repo",REPO,
            "--target",TARGET,"--title","SynBioCrow Master V2.2 — Recommended Candidate Integration Baseline",
            "--notes",notes,"--prerelease","--verify-tag")
    print("CREATED",url)
    # Download from GitHub to a new folder and independently verify readback.
    dest=a.assets_dir/"github_release_readback"
    dest.mkdir(exist_ok=True)
    run("gh","release","download",TAG,"--repo",REPO,"--dir",str(dest))
    for name,expected in ASSETS.items():
        if sha(dest/name)!=expected: raise SystemExit(f"READBACK HASH MISMATCH: {name}")
    print("RELEASE_READBACK_PASS",url)
if __name__=="__main__": main()
