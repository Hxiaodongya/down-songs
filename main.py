import subprocess
import os

SONGS_FILE = "songs.txt"
OUTPUT_DIR = "downloads"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# 读取歌曲列表
with open(SONGS_FILE, "r", encoding="utf-8") as f:
    songs = [line.strip() for line in f if line.strip()]

print(f"🎵 共 {len(songs)} 首歌曲待下载")
print(f"📺 使用 Bilibili 作为下载源\n")

for song in songs:
    print(f"⬇️ 正在下载：{song}")
    try:
        # 使用 Bilibili 搜索（B站对爬虫更友好）
        subprocess.run([
            "yt-dlp",
            f"bilisearch:{song}",
            "--format", "bestaudio",
            "--extract-audio",
            "--audio-format", "mp3",
            "--output", os.path.join(OUTPUT_DIR, "%(title)s.%(ext)s"),
            "--no-playlist",
            "--no-warnings",
            "--playlist-end", "1"
        ], check=True, capture_output=True)
        print(f"✅ 下载完成：{song}\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ 下载失败：{song}")
        if e.stderr:
            err = e.stderr.decode()
            # 只显示关键错误信息
            if "not found" in err.lower():
                print(f"   未找到相关资源\n")
            elif "sign in" in err.lower() or "confirm" in err.lower():
                print(f"   需要登录验证\n")
            else:
                print(f"   {err.split(chr(10))[0][:100]}\n")
        else:
            print()

print("🎉 全部任务完成")
