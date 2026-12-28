from pathlib import Path
from typing import Dict, List
from src.config import POLICY_DIR, POLICY_METADATA_MAP


def load_policy_documents(policy_dir: Path = POLICY_DIR) -> List[Dict]:
    """Read all .txt policy files safely and attach basic metadata."""
    if not policy_dir.exists():
        raise FileNotFoundError(f"Policy directory missing: {policy_dir}")

    docs: List[Dict] = []
    for file_path in sorted(policy_dir.glob("*.txt")):
        try:
            raw_text = file_path.read_text(encoding="utf-8").strip()
            if not raw_text:
                continue
            meta = POLICY_METADATA_MAP.get(
                file_path.name, {"policy_type": "general", "country": "All"}
            )
            docs.append({
                "source": file_path.name,
                "content": raw_text,
                "char_count": len(raw_text),
                "metadata": {
                    "source": file_path.name,
                    "policy_type": meta["policy_type"],
                    "country": meta["country"],
                },
            })
        except OSError as err:
            print(f"Skipping {file_path.name}: {err}")
    return docs


if __name__ == "__main__":
    loaded = load_policy_documents()
    print(f"{'Document':<34} {'Characters':>10}")
    print("-" * 46)
    for item in loaded:
        print(f"{item['source']:<34} {item['char_count']:>10,}")
