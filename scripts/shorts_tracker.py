"""Record inspected evidence for one selected Short. Never grants approval."""
import argparse
import hashlib
import json
import re
from html import escape
from urllib.parse import quote
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = ("Story and plan", "Visual assets", "Sound", "Characters and emotion charts",
         "Assembly and edit", "Draft review", "Final render and verification")


def digest(name):
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file() or not path.stat().st_size:
        raise ValueError(f"Missing, empty or outside studio: {name}")
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_history(folder, ledger, lessons):
    """Rebuild the human-readable view. Only the stage ledger carries approvals."""
    history = folder / "process-history.md"
    if history.is_symlink() or (history.exists() and not history.read_text(encoding="utf-8").startswith("<!-- shorts_tracker -->")):
        raise ValueError("Refusing to replace an unrelated history file")
    lines = ["<!-- shorts_tracker -->", "# " + folder.name, "",
             "Generated from local records. Use the tracker for current approval and file checks.",
             "Earlier decisions apply only to their recorded version and scope.", ""]
    for title, path in (("Corrections and lessons", lessons), ("Stage history", ledger)):
        lines += ["## " + title, ""]
        if not path.exists():
            lines += ["No entries yet.", ""]
            continue
        for row in path.read_text(encoding="utf-8").splitlines():
            event = json.loads(row)
            n = event["step"]
            lines += [f"### {n}. {STEPS[n-1]} · {event.get('state','historical')} · {event.get('time','')[:10]}",
                      "", escape(event.get("note", "")), ""]
            if path == lessons:
                for name in event["files"]:
                    lines.append(f"- [{escape(Path(name).name)}](../../{quote(name)})")
                lines.append("")
            elif event["files"]:
                lines += [f"{len(event['files'])} file fingerprints in [the stage ledger](shorts-progress.jsonl).", ""]
    history.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", nargs="?")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--submit", type=int, choices=range(1, 8), help="Stage inspected files for review")
    action.add_argument("--approve", type=int, choices=range(1, 8), help="Record explicit user approval of the pending version")
    action.add_argument("--complete", type=int, choices=range(1, 8))
    action.add_argument("--block", type=int, choices=range(1, 8))
    action.add_argument("--lesson", type=int, choices=range(1, 8), help="Save feedback and evidence without changing approval")
    action.add_argument("--history", action="store_true", help="Regenerate the episode process history")
    parser.add_argument("--note", default="")
    parser.add_argument("--files", nargs="+")
    args = parser.parse_args()
    step = args.complete or args.block or args.submit or args.approve
    if not args.slug and not (step or args.lesson or args.history):
        for i, title in enumerate(STEPS, 1):
            print(i, title)
        return
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_-]*", args.slug or ""):
        parser.error("Use a selected episode slug")
    folder = (ROOT / "episodes" / args.slug).resolve()
    if folder.parent != ROOT / "episodes" or not folder.is_dir():
        parser.error("Selected episode folder required")
    ledger = folder / "shorts-progress.jsonl"
    lessons = folder / "process-lessons.jsonl"
    if ledger.is_symlink() or lessons.is_symlink():
        parser.error("Expected a local ledger")
    if args.lesson:
        if not args.note.strip():
            parser.error("Supply the feedback or lesson.")
        evidence = {}
        for name in args.files or []:
            path = (ROOT / name).resolve()
            if path in (ledger, lessons, folder / "process-history.md") or not path.is_relative_to(ROOT):
                parser.error("Use separate local evidence.")
            evidence[path.relative_to(ROOT).as_posix()] = digest(name)
        item = dict(step=args.lesson, state="lesson", note=args.note.strip(), files=evidence,
                    time=datetime.now(timezone.utc).isoformat())
        with lessons.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(item) + "\n")
    if args.history or args.lesson:
        write_history(folder, ledger, lessons)
        print(folder / "process-history.md")
        return
    active = []
    if ledger.exists():
        for line in ledger.read_text(encoding="utf-8").splitlines():
            event = json.loads(line)
            active[event["step"] - 1:] = [event]
    current = 1
    reason = "pending"
    pending = None
    for event in active:
        if event["step"] != current:
            parser.error("Invalid ledger order")
        if not event["files"]:
            reason = "blocked - " + event["note"]
            break
        try:
            changed = [name for name, old in event["files"].items() if digest(name) != old]
        except (ValueError, OSError) as exc:
            reason = str(exc)
            break
        if changed:
            reason = "recheck " + ", ".join(changed)
            break
        # Older ledgers recorded completed steps without approval fields.
        # Read those as historical work, never as new permission.
        if event.get("state") in ("submitted", "approved"):
            pending = event
            reason = ("awaiting user approval" if event["state"] == "submitted"
                      else "approved, finish internal checks")
            break
        current += 1
    if step:
        if step > current or not args.note.strip():
            parser.error("No skipping. Supply a note.")
        if bool(args.files) != bool(args.complete or args.submit):
            parser.error("Supply files only on submission or completion.")
        files = {}
        for name in args.files or []:
            path = (ROOT / name).resolve()
            if path in (ledger, lessons, folder / "process-history.md") or not path.is_relative_to(ROOT):
                parser.error("Use studio evidence other than the ledger")
            files[path.relative_to(ROOT).as_posix()] = digest(name)
        state = "submitted" if args.submit else "blocked"
        record = dict(step=step, note=args.note.strip(), files=files,
                      time=datetime.now(timezone.utc).isoformat())
        if args.approve or args.complete:
            expected = "submitted" if args.approve else "approved"
            if step != current or not pending or pending["state"] != expected:
                parser.error("Need current, unchanged " + expected + " evidence first.")
            if args.approve:
                state = "approved"
                record["submitted_at"] = pending["time"]
            else:
                state = "complete"
                record["approval_at"] = pending["time"]
                record["approval_note"] = pending["note"]
            files.update(pending["files"])
        record["state"] = state
        with ledger.open("a", encoding="utf-8") as out:
            out.write(json.dumps(record) + "\n")
        try:
            write_history(folder, ledger, lessons)
        except (OSError, ValueError) as exc:
            print(f"Stage saved. Rebuild history with --history after resolving {exc}")
        current = step + int(state == "complete")
        reason = {"submitted":"awaiting user approval", "approved":"approved, finish internal checks",
                  "complete":"pending", "blocked":"blocked - " + args.note}[state]
    print(f"{current - 1}/7 recorded")
    if current <= 7:
        print(f"{current}. {STEPS[current - 1]}: {reason}")
        if reason == "awaiting user approval":
            review = record if step else pending
            print(review["note"])
            for name in review["files"]:
                print(name)
if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
