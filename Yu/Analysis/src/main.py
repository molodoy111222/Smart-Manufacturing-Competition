"""
学术论文自动生成系统 - 主入口

用法：
  python -m src.main                    # 完整流程：复制论文 → 构建索引 → 生成论文
  python -m src.main --skip-copy        # 跳过复制，直接构建索引 → 生成论文
  python -m src.main --skip-index       # 跳过索引，直接生成论文（前提是索引已存在）
  python -m src.main --chapters 1,2,3   # 只生成大纲中第1、2、3章
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path
from typing import List, Dict
from tqdm import tqdm

from .settings import load_settings
from .ingest.load_texts import load_raw_texts
from .ingest.clean import basic_clean, truncate_references
from .ingest.chunk import make_chunks
from .rag.build_index import build_faiss_index
from .llm.generate_report import generate_full_report


# =========================
# 论文自动复制
# =========================

def _copy_papers_to_raw():
    """自动从 mineru_out 目录复制论文到 data/raw"""
    s = load_settings()
    source_base = s.root.parent / "DownloadPDF" / "Paper_test" / "mineru_out"

    if not source_base.exists():
        print(f"⚠️ 源目录不存在: {source_base}")
        return

    md_files = list(source_base.rglob("txt/*.md"))
    if not md_files:
        print(f"⚠️ 未找到任何论文文件")
        return

    s.raw_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n📥 发现 {len(md_files)} 篇论文，正在复制...")
    for src in tqdm(md_files, desc="复制论文", unit="篇"):
        filename = src.name
        dst = s.raw_dir / filename
        shutil.copy2(src, dst)

    print(f"✅ 已复制 {len(md_files)} 篇论文到 {s.raw_dir}")


# =========================
# 索引构建
# =========================

def _build_one_index(
    raw_dir: Path,
    cleaned_dir: Path,
    chunks_dir: Path,
    index_dir: Path,
    emb_api_key: str,
    emb_model: str,
    emb_dimensions: int,
    emb_batch_size: int,
    truncate_refs: bool = True,
    label: str = "evidence",
) -> None:
    """构建单个索引"""
    cleaned_dir.mkdir(parents=True, exist_ok=True)
    chunks_dir.mkdir(parents=True, exist_ok=True)
    index_dir.mkdir(parents=True, exist_ok=True)

    raw_items = load_raw_texts(raw_dir)
    if not raw_items:
        print(f"⚠️ {raw_dir} 为空，跳过 {label} 索引构建。")
        return

    all_chunks: List[Dict] = []

    # 步骤1: 清洗文本
    print(f"  🧹 清洗文本...")
    cleaned_items = []
    for path, text in tqdm(raw_items, desc=f"清洗{label}", unit="篇"):
        cleaned = basic_clean(text)
        if truncate_refs:
            cleaned = truncate_references(cleaned)
        cleaned_items.append((path, cleaned))

        rel = path.relative_to(raw_dir)
        out_clean = cleaned_dir / rel.with_suffix(".txt")
        out_clean.parent.mkdir(parents=True, exist_ok=True)
        out_clean.write_text(cleaned, encoding="utf-8")

    # 步骤2: 分块
    print(f"  ✂️  文本分块...")
    for path, cleaned in tqdm(cleaned_items, desc=f"分块{label}", unit="篇"):
        rel = path.relative_to(raw_dir)
        chunks = make_chunks(
            source=str(rel).replace("\\", "/"),
            text=cleaned,
            max_chars=load_settings().max_chars,
            overlap=load_settings().overlap_chars,
            min_chars=load_settings().min_chars,
            split_on_headings=load_settings().split_on_headings,
        )

        for c in chunks:
            (chunks_dir / f"{c.chunk_id}.txt").write_text(c.text, encoding="utf-8")
            all_chunks.append({
                "chunk_id": c.chunk_id,
                "source": c.source,
                "title": c.title,
                "start_char": c.start_char,
                "end_char": c.end_char,
                "text": c.text,
                "library": label,
            })

    if not all_chunks:
        print(f"⚠️ {label} 切块为空，跳过索引构建。")
        return

    print(f"  📊 共 {len(all_chunks)} 个文本块")

    # 步骤3: 生成向量
    print(f"  🔢 生成向量...")
    build_faiss_index(
        chunks=all_chunks,
        index_dir=index_dir,
        emb_api_key=emb_api_key,
        emb_model=emb_model,
        emb_dimensions=emb_dimensions,
        emb_batch_size=emb_batch_size,
    )
    print(f"  ✅ {label} 索引构建完成。")


def build_index_pipeline():
    """构建索引流程"""
    s = load_settings()

    print("\n📦 构建证据材料索引...")
    _build_one_index(
        raw_dir=s.raw_dir,
        cleaned_dir=s.cleaned_dir,
        chunks_dir=s.chunks_dir,
        index_dir=s.index_dir,
        emb_api_key=s.qwen_api_key,
        emb_model=s.emb_model,
        emb_dimensions=s.emb_dimensions,
        emb_batch_size=s.emb_batch_size,
        truncate_refs=True,
        label="evidence",
    )

    if s.example_dir.exists() and any(s.example_dir.rglob("*.md")):
        print("\n📦 构建风格参考索引...")
        _build_one_index(
            raw_dir=s.example_dir,
            cleaned_dir=s.example_cleaned_dir,
            chunks_dir=s.example_chunks_dir,
            index_dir=s.style_index_dir,
            emb_api_key=s.qwen_api_key,
            emb_model=s.emb_model,
            emb_dimensions=s.emb_dimensions,
            emb_batch_size=s.emb_batch_size,
            truncate_refs=False,
            label="style",
        )
    else:
        print("\n📦 跳过风格参考索引（目录为空）")


def generate_report_pipeline():
    """生成报告流程"""
    print("\n✍️  开始生成论文（Markdown 格式）...")
    s = load_settings()
    generate_full_report(s)


def main():
    """主入口"""
    parser = argparse.ArgumentParser(description="学术论文自动生成系统")
    parser.add_argument(
        "--skip-copy",
        action="store_true",
        help="跳过复制论文步骤（raw 目录已有论文时使用）",
    )
    parser.add_argument(
        "--skip-index",
        action="store_true",
        help="跳过构建索引步骤（索引已存在时使用）",
    )
    parser.add_argument(
        "--chapters",
        type=str,
        default="",
        help="指定要生成的章节编号，用逗号分隔，例如：1,2,3",
    )
    parser.add_argument(
        "--min-sections",
        type=int,
        default=0,
        help="大纲最小章节数（覆盖配置文件中的设置）",
    )
    args = parser.parse_args()

    print("=" * 60)
    print("📚 学术论文自动生成系统")
    print("=" * 60)

    # 处理命令行参数
    if args.chapters:
        import yaml
        cfg_path = Path(__file__).resolve().parents[1] / "configs" / "config.yaml"
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
        chapter_list = [int(x.strip()) for x in args.chapters.split(",") if x.strip()]
        cfg["paper"]["generate_chapters"] = chapter_list
        cfg_path.write_text(yaml.dump(cfg, allow_unicode=True, indent=2), encoding="utf-8")
        print(f"\n🎯 已设置仅生成章节：{chapter_list}")

    if args.min_sections > 0:
        import yaml
        cfg_path = Path(__file__).resolve().parents[1] / "configs" / "config.yaml"
        cfg = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
        cfg["paper"]["min_outline_sections"] = args.min_sections
        cfg_path.write_text(yaml.dump(cfg, allow_unicode=True, indent=2), encoding="utf-8")
        print(f"\n📋 已设置最小章节数：{args.min_sections}")

    # 步骤0: 复制论文（可选）
    if not args.skip_copy:
        print("\n📥 第一步：复制论文到 data/raw...")
        _copy_papers_to_raw()
    else:
        print("\n📥 跳过复制步骤（--skip-copy）")

    # 步骤1: 构建索引（可选）
    if not args.skip_index:
        print("\n📦 第二步：构建向量索引...")
        build_index_pipeline()
    else:
        print("\n📦 跳过索引构建步骤（--skip-index）")

    # 步骤2: 生成论文
    print("\n✍️  第三步：生成论文...")
    generate_report_pipeline()

    print("\n" + "=" * 60)
    print("✅ 完成！输出文件在 outputs/ 目录下")
    print("   - 章节骨架: outputs/skeleton_sections/")
    print("   - 各章节正文: outputs/markdown_sections/sections/")
    print("   - 完整论文: outputs/paper.md")
    print("=" * 60)


if __name__ == "__main__":
    main()
