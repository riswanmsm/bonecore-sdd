#!/usr/bin/env python3
"""
Kiroween Video & Submission Metadata Validator
==============================================
Validates video duration bounds (strictly <= 180 seconds / 3:00)
and audits required Devpost fields (taglines, GitHub links, description).

Usage:
  python3 verify_video_and_metadata.py --video demo.mp4
  python3 verify_video_and_metadata.py --url https://youtu.be/xyz --repo https://github.com/user/project
"""

import sys
import subprocess
import argparse
import re
from pathlib import Path

MAX_VIDEO_SECONDS = 180.0
MIN_VIDEO_SECONDS = 30.0

def verify_local_video(video_path: Path):
    if not video_path.exists():
        print(f"❌ Video file not found: {video_path}")
        return False

    try:
        cmd = [
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration", "-of", "default=noprint_wrappers=1:nokey=1",
            str(video_path)
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=True)
        duration = float(res.stdout.strip())
        print(f"🎬 Video Duration: {duration:.2f} seconds ({int(duration // 60)}m {int(duration % 60)}s)")

        if duration > MAX_VIDEO_SECONDS:
            print(f"🚨 CRITICAL DISQUALIFICATION RISK: Video duration exceeds {MAX_VIDEO_SECONDS}s (3:00 max limit)!")
            print(f"   Judges stop watching at 3:00 and some hackathon scoring scripts auto-penalize.")
            return False
        elif duration < MIN_VIDEO_SECONDS:
            print(f"⚠️ Warning: Video is under {MIN_VIDEO_SECONDS}s. Ensure full system and .kiro tour are shown.")
            return True
        else:
            print(f"✅ Video duration is within compliant bounds ({MIN_VIDEO_SECONDS}s - {MAX_VIDEO_SECONDS}s).")
            return True
    except FileNotFoundError:
        print("⚠️ ffprobe not installed. Skipping automated duration extraction.")
        return True
    except Exception as e:
        print(f"⚠️ Error checking video duration: {e}")
        return True

def verify_submission_metadata(url: str, repo: str, title: str, tagline: str):
    issues = []
    print("=" * 60)
    print("  🎃 KIROWEEN SUBMISSION METADATA AUDIT")
    print("=" * 60)

    if url:
        youtube_pattern = r"^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$"
        if not re.match(youtube_pattern, url):
            issues.append(f"Video URL should preferably be a public YouTube link: {url}")
        else:
            print(f"✅ Public Video Link valid: {url}")
    else:
        issues.append("Missing demo video URL")

    if repo:
        github_pattern = r"^https?:\/\/(www\.)?github\.com\/[^\/]+\/[^\/]+.*$"
        if not re.match(github_pattern, repo):
            issues.append(f"Repository URL should be a valid GitHub URL: {repo}")
        else:
            print(f"✅ GitHub Repository URL valid: {repo}")
    else:
        issues.append("Missing GitHub repository URL")

    if title:
        if len(title) > 60:
            issues.append(f"Title is {len(title)} chars (recommended <= 60 for mobile Devpost display)")
        else:
            print(f"✅ Title length: {len(title)} chars ('{title}')")

    if tagline:
        if len(tagline) > 200:
            issues.append(f"Tagline is {len(tagline)} chars (Devpost limit is 200)")
        else:
            print(f"✅ Tagline length: {len(tagline)} chars ('{tagline}')")

    if issues:
        print("\n⚠️ SUBMISSION ISSUES DETECTED:")
        for iss in issues:
            print(f"  • {iss}")
        return False

    print("\n✅ All submission metadata passed preliminary verification!")
    return True

def main():
    parser = argparse.ArgumentParser(description="Verify Kiroween Demo Video & Devpost Metadata")
    parser.add_argument("--video", help="Path to local demo video file (.mp4, .mov)")
    parser.add_argument("--url", help="Public YouTube demo URL")
    parser.add_argument("--repo", help="Public GitHub repository URL")
    parser.add_argument("--title", help="Devpost project title")
    parser.add_argument("--tagline", help="Devpost project tagline (<200 chars)")
    args = parser.parse_args()

    success = True
    if args.video:
        success = verify_local_video(Path(args.video).resolve()) and success

    if args.url or args.repo or args.title or args.tagline:
        success = verify_submission_metadata(args.url, args.repo, args.title, args.tagline) and success

    if not success:
        sys.exit(1)

if __name__ == "__main__":
    main()
