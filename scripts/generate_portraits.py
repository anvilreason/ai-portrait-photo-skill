#!/usr/bin/env python3
"""
Reusable batch portrait generator powered by the official `gemini-api` CLI (`gemini-nano-banana-3`).

Security:
- Zero hardcoded API keys or personal paths.
- Credentials are resolved solely by `gemini-api` CLI (OS keyring or GEMINI_API_KEY env var).
- All personal settings live in gitignored `config.local.json`.
"""

import argparse
import glob
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def upload_face_refs(cli_bin: str, refs_dir: str, cache_path: str) -> list[str]:
    if os.path.exists(cache_path):
        with open(cache_path, "r", encoding="utf-8") as f:
            cached = json.load(f)
        if cached:
            print(f"Loaded {len(cached)} cached reference URIs from {cache_path}")
            return list(cached.values())

    exts = ("*.jpg", "*.jpeg", "*.png", "*.webp")
    files = []
    for ext in exts:
        files.extend(glob.glob(os.path.join(refs_dir, ext)))
    files = sorted(files)
    if not files:
        raise FileNotFoundError(f"No reference images found in {refs_dir}")

    uri_map = {}
    for p in files:
        name = os.path.basename(p)
        res = subprocess.run(
            [cli_bin, "files", "upload", p, "--wait"],
            capture_output=True, text=True, check=True
        )
        uri = res.stdout.strip().splitlines()[-1].strip()
        uri_map[name] = uri
        print(f"Uploaded {name} -> {uri}")

    os.makedirs(os.path.dirname(os.path.abspath(cache_path)), exist_ok=True)
    with open(cache_path, "w", encoding="utf-8") as f:
        json.dump(uri_map, f, indent=2, ensure_ascii=False)
    return list(uri_map.values())


def build_base_identity_prompt(cfg: dict) -> str:
    sp = cfg["subject_profile"]
    glasses = f" Wearing {sp['glasses_note']}." if sp.get("glasses_note") else ""
    return (
        f"Photorealistic candid real-world photograph of the exact same {sp['age_vibe']} shown across all attached real reference photographs. "
        f"Preserve 100% authentic facial identity, bone structure, natural relaxed open eyes (strictly NO squinting and strictly NO unnaturally enlarged wide staring into the camera), "
        f"and {sp['hair_note']}.{glasses} "
        f"Skin quality: {sp['skin_note']}. "
        f"Body proportions: {sp['height_cm']}cm tall ({sp['head_to_body_ratio']} head-to-body ratio), {sp['shoulder_build']}, {sp['arm_build']}. "
        f"Candid photography rule: strictly ZERO stiff passport/ID-photo poses; use natural motion, off-axis angles, prop interaction, or relaxed gaze. "
        f"Optical realism: shot on {cfg['camera_profile']} with genuine continuous Z-axis progressive optical depth-of-field "
        f"(subtle soft foreground -> tack-sharp face focus -> gently soft readable midground -> deeply creamy far-background bokeh), "
        f"crisp individual hair strands, realistic fabric weave, zero artificial HDR, zero text or watermarks."
    )


def run_one_job(job: dict, cfg: dict, ref_uris: list[str], base_prompt: str, out_root: str):
    folder = job.get("folder", "Set01")
    filename = job["filename"]
    out_dir = os.path.join(out_root, folder)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, filename)

    if os.path.exists(out_path) and os.path.getsize(out_path) > 300_000:
        return f"{folder}/{filename}", "SKIPPED", os.path.getsize(out_path), ""

    full_prompt = f"{base_prompt} {job['prompt']}"
    cmd = [
        cfg.get("gemini_cli", "gemini-api"), "image",
        "-m", cfg.get("model", "gemini-nano-banana-3"),
        "--aspect-ratio", cfg.get("aspect_ratio", "3:4"),
        "--image-size", cfg.get("image_size", "4K"),
        "--thinking-level", cfg.get("thinking_level", "high"),
        "--input-resolution", cfg.get("input_resolution", "high"),
        "--output-mime-type", cfg.get("output_mime_type", "image/jpeg"),
    ]
    for u in ref_uris:
        cmd.extend(["-i", u])
    cmd.extend(["--out", out_path, full_prompt])

    last_err = ""
    for attempt in range(1, 4):
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 100_000:
            return f"{folder}/{filename}", "OK", os.path.getsize(out_path), ""
        last_err = (res.stderr or res.stdout or "").strip()
        if any(k in last_err.lower() for k in ("402", "payment required", "billing", "insufficient", "quota exceeded")):
            return f"{folder}/{filename}", "QUOTA_ERR", 0, last_err
        time.sleep(3 * attempt)
    return f"{folder}/{filename}", "FAIL", 0, last_err


def main():
    parser = argparse.ArgumentParser(description="Batch generate photorealistic portraits via gemini-api CLI.")
    parser.add_argument("--config", default="config.local.json", help="Path to local config JSON (see config.example.json)")
    parser.add_argument("--jobs", required=True, help="Path to jobs JSON array: [{folder, filename, prompt}, ...]")
    parser.add_argument("--refresh-refs", action="store_true", help="Re-upload face reference images instead of using cached URIs")
    args = parser.parse_args()

    if not os.path.exists(args.config):
        print(f"Config not found: {args.config}. Copy config.example.json to config.local.json first.", file=sys.stderr)
        sys.exit(2)

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    with open(args.jobs, "r", encoding="utf-8") as f:
        jobs = json.load(f)

    out_root = cfg.get("output_dir", "./output/portrait_shoot")
    os.makedirs(out_root, exist_ok=True)
    cache_path = os.path.join(out_root, "ref_file_uris.json")
    if args.refresh_refs and os.path.exists(cache_path):
        os.remove(cache_path)

    ref_uris = upload_face_refs(cfg.get("gemini_cli", "gemini-api"), cfg["face_refs_dir"], cache_path)
    base_prompt = build_base_identity_prompt(cfg)
    workers = int(cfg.get("concurrency", 6))

    print(f"Generating {len(jobs)} portraits with {len(ref_uris)} face refs (concurrency={workers})...")
    t0 = time.time()
    ok = 0
    fails = []

    with ThreadPoolExecutor(max_workers=workers) as pool:
        futs = {pool.submit(run_one_job, j, cfg, ref_uris, base_prompt, out_root): j for j in jobs}
        for fut in as_completed(futs):
            key, status, sz, err = fut.result()
            elapsed = int(time.time() - t0)
            if status in ("OK", "SKIPPED"):
                ok += 1
                print(f"[{ok}/{len(jobs)} | {elapsed}s] {status} {key} ({sz/1024/1024:.1f} MB)", flush=True)
            else:
                fails.append((key, status, err))
                print(f"[ERR | {elapsed}s] {status} {key}: {err[:300]}", flush=True)
                if status == "QUOTA_ERR":
                    print("Billing/quota error detected. Check https://aistudio.google.com/billing", file=sys.stderr)

    print(f"\nFinished in {int(time.time() - t0)}s: {ok}/{len(jobs)} succeeded, {len(fails)} failed.")


if __name__ == "__main__":
    main()
