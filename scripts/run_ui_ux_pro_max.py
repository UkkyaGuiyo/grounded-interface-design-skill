#!/usr/bin/env python3
"""ui-ux-pro-max 実行ラッパー（Grounded Interface Design 親スキル側の書き込み制御）

上流スクリプト（assets/ui-ux-pro-max/scripts/search.py）は、出力先の固定・
シンボリックリンク検査・--force の抑止を自前では保証しない。統合時の
審査条件Dに基づき、このラッパーが実行前に
次を強制する。ui-ux-pro-max を使うときは search.py を直接叩かず、
必ずこのラッパー経由で実行すること。

強制ルール:
- --force が渡されたら実行中止（使用禁止）。
- --preview が渡されたら実行中止（Muse 環境では無効）。
- --persist / --page を使う場合は --output-dir が必須。省略時は実行中止
  （上流は省略時にカレントディレクトリへ書くため）。
- --output-dir は固定の専用絶対パス（FIXED_OUTPUT_DIR）以外を拒否する。
- --output-dir のパス構成要素のいずれかがシンボリックリンクなら拒否する。
- --persist 実行時は、上流を起動する前に保存先ファイル（MASTER.md、
  tokens.json / tokens.css、pages/<page>.md）の存在を検査し、既に存在すれば
  実行を中止する（上書きの「防止」。審査時の D-2 指摘
  「検出と防止を同一視しない」への対応として 2026-12-05 に追加）。
- 防止をすり抜けた想定外の変更に備え、実行前後で出力先の既存ファイルの
  ハッシュを照合し、変更・消失を検出したら警告して異常終了する（検出は
  第二層として残す）。

読み取り専用の検索（--persist / --preview / --output-dir を伴わない実行）は
そのまま通す。
"""

import hashlib
import os
import re
import subprocess
import sys

SKILL_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET_ROOT = os.path.join(SKILL_ROOT, "assets", "ui-ux-pro-max")
SEARCH_PY = os.path.join(ASSET_ROOT, "scripts", "search.py")
FIXED_OUTPUT_DIR = os.path.join(SKILL_ROOT, "assets", "ui-ux-pro-max-output")


def fail(msg):
    print(f"[run_ui_ux_pro_max] 実行中止: {msg}", file=sys.stderr)
    return 2


def symlink_component(path):
    """path の構成要素のうちシンボリックリンクである最初のものを返す。無ければ None。"""
    path = os.path.abspath(path)
    parts = []
    cur = path
    while True:
        head, tail = os.path.split(cur)
        if tail:
            parts.append(cur)
            cur = head
        else:
            if head:
                parts.append(head)
            break
    for p in reversed(parts):
        if os.path.islink(p):
            return p
    return None


def validate_output_dir(value, fixed_dir=FIXED_OUTPUT_DIR):
    """--output-dir の検証。問題があれば理由文字列、無ければ None を返す。"""
    if value is None or value == "":
        return "--output-dir が空です"
    if not os.path.isabs(value):
        return f"--output-dir は絶対パスで指定してください（指定値: {value}）"
    if os.path.abspath(value) != os.path.abspath(fixed_dir):
        return (
            "--output-dir は固定の専用領域以外を指定できません"
            f"（固定先: {fixed_dir}／指定値: {value}）"
        )
    link = symlink_component(value)
    if link is not None:
        return f"--output-dir のパスにシンボリックリンクが含まれます: {link}"
    return None


# search.py の CLI で値を取るオプション（保存先ファイルの特定に使う）
VALUE_OPTIONS = {
    "--domain", "-d", "--stack", "-s", "--max-results", "-n",
    "--project-name", "-p", "--format", "-f", "--page",
    "--output-dir", "-o", "--lang", "--direction", "--ui-direction",
    "--tokens", "--variance", "--motion", "--density",
}
# --rtl は値が任意（nargs="?"）。取り得る値は core.py の RTL_LEVEL_CHOICES
RTL_VALUES = {"all", "full", "partial", "caveats"}


def safe_slug(name, fallback="default"):
    """上流 design_system.py の safe_slug と同一の規則。"""
    slug = re.sub(r"[^a-z0-9_-]+", "-", str(name).lower()).strip("-")
    return slug or fallback


def scan_args(args):
    """argv から query（位置引数）・--project-name・--page・--tokens を拾う。"""
    info = {"query": None, "project_name": None, "page": None, "tokens": None}
    i = 0
    while i < len(args):
        tok = args[i]
        if tok == "--":
            if info["query"] is None and i + 1 < len(args):
                info["query"] = args[i + 1]
            break
        if tok.startswith("--") and "=" in tok:
            opt, val = tok.split("=", 1)
            if opt == "--project-name":
                info["project_name"] = val
            elif opt == "--page":
                info["page"] = val
            elif opt == "--tokens":
                info["tokens"] = val
            i += 1
            continue
        if tok in VALUE_OPTIONS:
            val = args[i + 1] if i + 1 < len(args) else None
            if tok in ("--project-name", "-p"):
                info["project_name"] = val
            elif tok == "--page":
                info["page"] = val
            elif tok == "--tokens":
                info["tokens"] = val
            i += 2
            continue
        if tok == "--rtl":
            i += 2 if (i + 1 < len(args) and args[i + 1] in RTL_VALUES) else 1
            continue
        if tok.startswith("-") and tok != "-":
            i += 1
            continue
        if info["query"] is None:
            info["query"] = tok
        i += 1
    return info


def persist_target_files(args):
    """--persist が生成するファイルの絶対パス一覧。特定できなければ None。

    上流 persist_design_system の規則:
    - プロジェクト名は --project-name、無ければ query.upper()、slug 化される
    - <output-dir>/design-system/<slug>/MASTER.md
    - --tokens dtcg なら tokens.json、css なら tokens.json と tokens.css
    - --page があれば pages/<page-slug>.md
    """
    info = scan_args(args)
    basis = info["project_name"] or (info["query"].upper() if info["query"] else None)
    if basis is None:
        return None
    base = os.path.join(FIXED_OUTPUT_DIR, "design-system", safe_slug(basis))
    targets = [os.path.join(base, "MASTER.md")]
    if info["tokens"] in ("dtcg", "css"):
        targets.append(os.path.join(base, "tokens.json"))
        if info["tokens"] == "css":
            targets.append(os.path.join(base, "tokens.css"))
    if info["page"]:
        targets.append(
            os.path.join(base, "pages", safe_slug(info["page"], "page") + ".md")
        )
    return targets


def snapshot_hashes(root):
    result = {}
    if not os.path.isdir(root):
        return result
    for dirpath, _dirnames, filenames in os.walk(root):
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            h = hashlib.sha256()
            with open(full, "rb") as f:
                for chunk in iter(lambda: f.read(65536), b""):
                    h.update(chunk)
            result[os.path.relpath(full, root)] = h.hexdigest()
    return result


def main(argv):
    args = list(argv)

    if "--force" in args:
        return fail("--force は使用禁止です（本人の明示許可がある場合もこのラッパーでは実行しません）")
    if "--preview" in args:
        return fail("--preview は Muse 環境では無効です（生成 HTML が外部フォントを参照するため）")

    has_output_dir = "--output-dir" in args
    output_dir = None
    if has_output_dir:
        idx = args.index("--output-dir")
        if idx + 1 >= len(args):
            return fail("--output-dir の値がありません")
        output_dir = args[idx + 1]
        err = validate_output_dir(output_dir)
        if err:
            return fail(err)

    needs_output_dir = ("--persist" in args) or ("--page" in args)
    if needs_output_dir and not has_output_dir:
        return fail("--persist / --page を使う場合は --output-dir（固定の専用絶対パス）が必須です。省略時は実行を中止します")

    if "--persist" in args:
        # 上書きの防止: 保存先ファイルが既に存在すれば、上流を起動せずに中止する
        targets = persist_target_files(args)
        if targets is None:
            return fail("--persist の保存先ファイルを特定できません（クエリまたは --project-name が必要です）")
        existing = [p for p in targets if os.path.exists(p)]
        if existing:
            return fail(
                "保存先ファイルが既に存在するため実行を中止します（上書き防止）: "
                + ", ".join(os.path.relpath(p, FIXED_OUTPUT_DIR) for p in existing)
            )

    before = snapshot_hashes(FIXED_OUTPUT_DIR) if "--persist" in args else {}

    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    proc = subprocess.run(
        [sys.executable, SEARCH_PY] + args,
        cwd=ASSET_ROOT,
        env=env,
    )

    if "--persist" in args:
        after = snapshot_hashes(FIXED_OUTPUT_DIR)
        changed = [k for k in before if k in after and before[k] != after[k]]
        removed = [k for k in before if k not in after]
        if changed or removed:
            print(
                "[run_ui_ux_pro_max] 警告: 既存ファイルの変更/消失を検出しました: "
                + ", ".join(changed + removed),
                file=sys.stderr,
            )
            return 3
        existing = sorted(before.keys())
        if existing:
            print(
                "[run_ui_ux_pro_max] 既存ファイルは上書きされていません: "
                + ", ".join(existing),
                file=sys.stderr,
            )

    return proc.returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
