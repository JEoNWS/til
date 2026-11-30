"""README.md의 목차를 폴더/마크다운 파일 기준으로 다시 생성한다."""
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START, END = "<!-- TOC START -->", "<!-- TOC END -->"
EXCLUDE_DIRS = {"scripts", "node_modules"}


def title_of(md: Path) -> str:
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return md.stem


def build_toc() -> str:
    sections, total = [], 0
    for folder in sorted(p for p in ROOT.iterdir() if p.is_dir()):
        if folder.name.startswith(".") or folder.name in EXCLUDE_DIRS:
            continue
        files = sorted(folder.rglob("*.md"))
        if not files:
            continue
        total += len(files)
        lines = [f"### {folder.name} ({len(files)})", ""]
        for f in files:
            # 공백·+·한글 등이 있어도 링크가 깨지지 않도록 URL 인코딩
            rel = quote(f.relative_to(ROOT).as_posix())
            # 제목의 [ ] 가 링크 문법과 충돌하지 않도록 이스케이프
            title = title_of(f).replace("[", r"\[").replace("]", r"\]")
            lines.append(f"- [{title}]({rel})")
        sections.append("\n".join(lines))
    header = f"총 **{total}**개의 TIL\n"
    return "\n".join([header, *[s + "\n" for s in sections]]).rstrip()


def main() -> None:
    text = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        raise SystemExit("README.md에 TOC 마커가 없습니다.")
    new = pattern.sub(lambda _: f"{START}\n{build_toc()}\n{END}", text)
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md 목차를 갱신했습니다.")
    else:
        print("변경 사항 없음.")


if __name__ == "__main__":
    main()
