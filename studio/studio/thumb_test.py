"""サムネ設定の可否を、非公開のテスト動画で確認する(公開しない)。403なら『チャンネル未確認(電話認証)=人間の一回限りの手順』と判定。出力は結果のみ。"""
import json, subprocess, sys, tempfile, pathlib
from . import youtube

def main():
    vid = sys.argv[1]
    d = pathlib.Path(tempfile.mkdtemp()); png = d / "t.png"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=1280x720:rate=1:duration=1", "-frames:v", "1", str(png)], check=True)
    try:
        youtube.set_thumbnail(vid, str(png)); res = {"thumbnail_set": True}
    except youtube.YouTubeError as e:
        res = {"thumbnail_set": False, "error": str(e)[:200]}
    print(json.dumps(res)); sys.exit(0)

if __name__ == "__main__":
    main()
