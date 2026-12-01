"""非公開(Private)アップロード試験(オーナー承認 2026-12-01: 公開は含まない)。
5秒の合成クリップ(ffmpeg testsrc)を private で上げ、YouTube が実際に private としたかを video_stats で確認する。
出力は video_id と privacyStatus のみ(秘密は出さない)。"""
import json, subprocess, sys, tempfile, pathlib
from . import youtube

def main():
    d = pathlib.Path(tempfile.mkdtemp())
    clip = d / "t.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=640x360:rate=24:duration=5",
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", "5", "-pix_fmt", "yuv420p",
                    "-shortest", str(clip)], check=True)
    vid = youtube.upload_video(str(clip), "【非公開テスト】アップロード動作確認(削除可)",
                               "接続試験用の合成クリップです。公開しません。", privacy="private")
    st = youtube.video_stats([vid]).get(vid, {})
    res = {"video_id": vid, "privacyStatus": st.get("privacyStatus"), "ok": st.get("privacyStatus") == "private"}
    print(json.dumps(res))
    pathlib.Path("upload_test_result.json").write_text(json.dumps(res))
    sys.exit(0 if res["ok"] else 1)

if __name__ == "__main__":
    main()
