"""Validate FootballShortsStudio skills, workflows, rules, and doc links."""

from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / ".agents" / "skills"

EXPECTED_SKILLS = [
    "football-reference-intelligence",
    "football-character-personality",
    "football-character-library",
    "football-character-research",
    "football-meme-intelligence",
    "football-story-generator",
    "story-asset-collector",
    "football-news-researcher",
    "football-trend-analyst",
    "competitor-shorts-analyst",
    "viral-opportunity-strategist",
    "football-comedy-writer",
    "emotional-football-story-writer",
    "dramatic-football-story-writer",
    "reference-video-analyst",
    "storyboard-director",
    "football-character-generator",
    "football-character-designer",
    "character-consistency-manager",
    "image-prompt-engineer",
    "character-rigging-engineer",
    "football-animation-director",
    "camera-and-motion-designer",
    "football-audio-designer",
    "football-sound-finder",
    "short-form-video-editor",
    "video-rendering-engineer",
    "audience-retention-analyst",
    "youtube-shorts-seo-specialist",
    "cover-frame-designer",
    "football-fact-checker",
    "copyright-and-licence-reviewer",
    "video-quality-reviewer",
    "channel-performance-analyst",
    "football-production-orchestrator",
    "ai-credit-optimizer",
]

EXPECTED_WORKFLOWS = [
    "wf-football-news-research",
    "wf-competitor-analysis",
    "wf-story-generation",
    "wf-reference-video-analysis",
    "wf-character-creation",
    "wf-storyboard-generation",
    "wf-animation-production",
    "wf-audio-and-editing",
    "wf-video-rendering",
    "wf-youtube-seo",
    "wf-quality-review",
    "wf-post-production-learning",
]

REQUIRED_SECTIONS = [
    "Activation Conditions",
    "Required Inputs",
    "Expected Outputs",
    "Execution Procedure",
    "Relevant Tools",
    "Quality Checks",
    "Failure Handling",
    "Skill Dependencies",
    "Football Animation Example",
    "Output File Conventions",
    "Credit-Saving Instructions",
]

REQUIRED_DOCS = [
    "docs/AGENT_HANDOFF.md",
    "templates/stories/editorial.md",
    "templates/stories/collection.md",
    "scripts/story_assets.py",
    "templates/stories/report.md",
    "AGENTS.md",
    "docs/SKILLS_CATALOG.md",
    "docs/SKILL_ARCHITECTURE.md",
    "docs/WORKFLOW_GUIDE.md",
    "docs/PRODUCTION_WORKFLOW.md",
    "docs/PRODUCTION_STATE.md",
    "docs/CREDIT_OPTIMIZATION_GUIDE.md",
]


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not match:
        return {}
    block = match.group(1)
    name_m = re.search(r"^name:\s*(.+)$", block, re.MULTILINE)
    desc_m = re.search(r"^description:\s*(.+)", block, re.MULTILINE)
    return {
        "name": name_m.group(1).strip() if name_m else "",
        "description": desc_m.group(1).strip() if desc_m else "",
    }


def check_links(md_path: Path, errors: list[str]) -> int:
    text = md_path.read_text(encoding="utf-8")
    count = 0
    for target in re.findall(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (md_path.parent / target).resolve()
        count += 1
        if not resolved.exists():
            errors.append(f"Broken link in {md_path.relative_to(ROOT)}: {target}")
    return count


def main() -> int:
    errors: list[str] = []
    seen_names: set[str] = set()
    link_count = 0

    # 1. Check AGENTS.md rules compliance
    agents_md = ROOT / "AGENTS.md"
    if not agents_md.exists():
        errors.append("Missing AGENTS.md")
    else:
        agents_bytes = agents_md.read_bytes()
        if len(agents_bytes) > 24000:
            errors.append(f"AGENTS.md exceeds 24,000 byte cap ({len(agents_bytes)} bytes)")
        if agents_md.read_text(encoding="utf-8").lstrip().startswith("---"):
            errors.append("AGENTS.md must not contain YAML frontmatter")

    # 2. Check docs existence
    for rel in REQUIRED_DOCS:
        if not (ROOT / rel).exists():
            errors.append(f"Missing required doc: {rel}")

    # 3. Check specialized skills
    for skill in EXPECTED_SKILLS:
        path = SKILLS_DIR / skill / "SKILL.md"
        if not path.exists():
            errors.append(f"Missing skill: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm.get("name") or not fm.get("description"):
            errors.append(f"Invalid frontmatter in {skill}")
        elif fm["name"] != skill:
            errors.append(f"Frontmatter name '{fm['name']}' != folder '{skill}'")
        elif not re.match(r"^[a-z0-9-]+$", fm["name"]):
            errors.append(f"Invalid skill name format: {fm['name']}")
        if fm.get("name"):
            if fm["name"] in seen_names:
                errors.append(f"Duplicate skill name: {fm['name']}")
            seen_names.add(fm["name"])

        for sec in REQUIRED_SECTIONS:
            if f"## {sec}" not in text:
                errors.append(f"Skill '{skill}' missing section '## {sec}'")
        link_count += check_links(path, errors)

    for guide in (SKILLS_DIR / "football-character-generator" / "references").glob("*.md"):
        link_count += check_links(guide, errors)

    tracker = SKILLS_DIR/"youtube-analytics-tracker"/"SKILL.md"
    if not tracker.is_file() or parse_frontmatter(tracker.read_text(encoding="utf8")).get("name")!="youtube-analytics-tracker":
        errors.append("Missing analytics tracker")
    else:
        seen_names.add("youtube-analytics-tracker")
        link_count += check_links(tracker,errors)
    # 4. Check 12 workflow skills
    for wf in EXPECTED_WORKFLOWS:
        path = SKILLS_DIR / wf / "SKILL.md"
        if not path.exists():
            errors.append(f"Missing workflow skill: {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm.get("name") != wf or not fm.get("description"):
            errors.append(f"Invalid workflow frontmatter in {wf}")
        if wf in seen_names:
            errors.append(f"Duplicate name: {wf}")
        seen_names.add(wf)
        link_count += check_links(path, errors)

    # 5. Check no deprecated .agents/workflows/*.md
    legacy_wf_dir = ROOT / ".agents" / "workflows"
    if legacy_wf_dir.exists() and list(legacy_wf_dir.glob("*.md")):
        errors.append("Deprecated .agents/workflows/*.md files found")

    # 6. Intake is staging only. Verify registered assets against the library.
    library = ROOT / "assets" / "characters"
    for filename in ("CHARACTER_REGISTRY.md", "contact_sheet.png"):
        if not (library / filename).is_file():
            errors.append(f"Missing library file: {filename}")
    try:
        manifest = json.loads((library / "asset_manifest.json").read_text(encoding="utf-8"))
        registered = set()
        for entry in manifest["characters"]:
            char_id = entry["id"]
            if not re.fullmatch(r"[a-z0-9_]+", char_id) or char_id in registered:
                raise ValueError(f"Invalid or duplicate character ID: {char_id}")
            registered.add(char_id)
            folder = library / char_id
            for filename in ("identity.json", "expressions.json", "poses.json", "rig/rig.json"):
                record = json.loads((folder / filename).read_text(encoding="utf-8"))
                if filename == "identity.json" and record["character_id"] != char_id:
                    errors.append(f"Identity mismatch: {char_id}")
            for asset in entry["files"]:
                path = (ROOT / asset["path"]).resolve()
                if not path.is_relative_to(ROOT / "assets"):
                    raise ValueError(f"Invalid asset path: {path}")
                if hashlib.sha256(path.read_bytes()).hexdigest() != asset["sha256"]:
                    errors.append(f"Asset checksum mismatch: {path}")
        if manifest["demo"] not in registered:
            errors.append("Missing demo character")
        from character_vault import Store
        vault=Store()
        if not vault.path.exists() or vault.audit()['errors']:errors.append("Check permanent library hashes")
        for person in vault.people:
            registered.add(person["id"])
            for filename in ("character_profile.json","asset_manifest.json"):
                if not (library/person["id"]/filename).is_file():errors.append("Missing projection "+person["id"])
        for folder in library.iterdir():
            if folder.is_dir() and folder.name != "incoming" and folder.name not in registered:
                errors.append(f"Unregistered character: {folder.name}")
    except (OSError, KeyError, ValueError, TypeError) as exc:
        errors.append(f"Character library error: {exc}")

    ref_dir = ROOT / "research" / "reference-analysis"
    expected_ref_files = [
        "REFERENCE_01_ANALYSIS.md",
        "REFERENCE_02_ANALYSIS.md",
        "REFERENCE_COMPARISON.md",
        "CHARACTER_ANALYSIS.md",
        "ANIMATION_TECHNIQUES.md",
        "STORYTELLING_PATTERNS.md",
        "COMEDY_AND_EMOTION_ANALYSIS.md",
        "CAMERA_AND_EDITING_ANALYSIS.md",
        "AUDIO_ANALYSIS.md",
        "AUDIENCE_ENGAGEMENT_ANALYSIS.md",
        "TECHNICAL_PIPELINE_COMPARISON.md",
        "REFERENCE_ANALYSIS_SUMMARY.md",
        "ANALYSIS_MANIFEST.json",
        "reference-01/contact_sheet_1fps.png",
        "reference-01/contact_sheet_scenes.png",
        "reference-01/measured_metrics.json",
        "reference-02/contact_sheet_1fps.png",
        "reference-02/contact_sheet_scenes.png",
        "reference-02/measured_metrics.json",
    ]
    for rf in expected_ref_files:
        if not (ref_dir / rf).exists():
            errors.append(f"Missing reference analysis deliverable: research/reference-analysis/{rf}")

    # 7. Validate all 14 style-bibles files, links, and JSON syntax
    sb_dir = ROOT / "style-bibles"
    expected_sb_files = [
        "CREATIVE_DIRECTION_V3.md","CHARACTER_DESIGN_V3.md","REFERENCE_ANALYSIS_V3.md","CHARACTER_ACTING_V3.md",
        "ANIMATION_DIRECTION_V3.md","COMEDY_STORYTELLING_V3.md","SOUND_DIRECTION_V3.md","FOOTBALL_MEME_GUIDE.md",
        "STYLE_BIBLE.md",
        "CHARACTER_DESIGN_GUIDE.md",
        "FACIAL_EXPRESSION_GUIDE.md",
        "ANIMATION_STYLE_GUIDE.md",
        "BACKGROUND_DESIGN_GUIDE.md",
        "CAMERA_AND_COMPOSITION_GUIDE.md",
        "STORYTELLING_PLAYBOOK.md",
        "COMEDY_PLAYBOOK.md",
        "EMOTIONAL_STORYTELLING_PLAYBOOK.md",
        "AUDIO_AND_EDITING_GUIDE.md",
        "AUDIENCE_RETENTION_GUIDE.md",
        "TECHNICAL_PIPELINE.md",
        "PRODUCTION_QUALITY_CHECKLIST.md",
        "STYLE_CONFIG.json",
    ]
    for sf in expected_sb_files:
        sp = sb_dir / sf
        if not sp.exists():
            errors.append(f"Missing style bible file: style-bibles/{sf}")
        elif sp.suffix == ".md":
            link_count += check_links(sp, errors)

    for jp in [
        sb_dir / "STYLE_CONFIG.json",
        ref_dir / "ANALYSIS_MANIFEST.json",
        ref_dir / "reference-01" / "measured_metrics.json",
        ref_dir / "reference-02" / "measured_metrics.json",
    ]:
        if jp.exists():
            try:
                json.loads(jp.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"Invalid JSON in {jp.relative_to(ROOT)}: {exc}")

    # Validate the declared creative route, not informational backlinks.
    try:
        import ast
        from graphlib import TopologicalSorter
        graph = TopologicalSorter()
        for module in ("football_memes","performance_v3","story_batch","creative","story_assets","production","quality","learning","youtube_read","channel"):
            tree = ast.parse((ROOT/"scripts"/(module+".py")).read_text(encoding="utf8"))
            dependencies = [alias.name for node in ast.walk(tree) if isinstance(node,ast.Import)
                            for alias in node.names]
            dependencies.extend(node.module for node in ast.walk(tree) if isinstance(node,ast.ImportFrom))
            graph.add(module,*dependencies)
        tuple(graph.static_order())
        import football_memes
        if not football_memes.records(): errors.append("Missing meme evidence")
        import creative
        import story_batch
        catalog = (ROOT/"docs/SKILLS_CATALOG.md").read_text(encoding="utf8")
        architecture = (ROOT/"docs/SKILL_ARCHITECTURE.md").read_text(encoding="utf8")
        owners = re.findall(r"^\| ([a-z][a-z-]+) \| \[([a-z-]+)\]", catalog.split("## Phase A capability ownership")[-1], re.M)
        if len(owners)!=4 or len(dict(owners))!=4 or len({v for _,v in owners})!=4:
            errors.append("Missing or overlapping creative owners")
        for capability, owner in owners:
            if capability in seen_names or owner not in seen_names:
                errors.append("Duplicate capability or unknown owner: "+capability)
        route = re.search(r"`(competitor-shorts-analyst > [^\n`]+)`",architecture).group(1).split(" > ")
        if len(route)!=len(set(route)) or route[-1]!="story-asset-collector":
            errors.append("Repeated creative step or missing collector")
        expected = "football-meme-intelligence football-story-generator selection wf-story-generation audience-retention-analyst direction finalize wf-storyboard-generation".split()
        if sorted(expected,key=route.index)!=expected:
            errors.append("Invalid selection or creative order")
        for step in route:
            if step not in seen_names | {"selection","direction","finalize"}:
                errors.append("Unknown creative step "+step)
        for path in ("templates/stories/creative.md","style-bibles/CREATIVE_PATTERNS.md"):
            link_count += check_links(ROOT/path,errors)
        if sum(creative.CAPS.values())!=100:
            errors.append("Creative score caps must sum to 100")
        for cache in (ROOT/"research/competitors").glob("*-opportunities.json"):
            key = cache.name.removesuffix("-opportunities.json")
            record = story_batch.read(ROOT/"stories/batches"/(key+".json"))
            if record["status"] in ("pending","selected"):
                events = story_batch.read(ROOT/"research/football-events"/(key+".json"))["events"]
                story_batch.check_trends(events,story_batch.read(cache))
    except (OSError,ValueError,TypeError,AttributeError,KeyError,SystemExit) as exc:
        errors.append(f"Creative workflow error: {exc}")

    try:
        from direction import solve
        from phase_b_testshot import fixture, OUT
        from studio_mix import BUSES
        doc=ROOT/"docs/PHASE_B.md"
        link_count+=check_links(doc,errors)
        route=re.search(r"^Directed route: (.+)$",architecture,re.M).group(1).split(" > ")
        if len(set(route))!=len(route) or set(route)-seen_names or route[0]!="story-asset-collector":
            errors.append("Broken or circular Phase B route")
        owners=re.findall(r"^\| ([a-z][a-z-]+) \|",doc.read_text(encoding="utf8"),re.M)
        if len(owners)!=5 or len(set(owners))!=5 or set(owners)-seen_names:
            errors.append("Expected five distinct production owners")
        for name in set(owners+route):
            if "docs/PHASE_B.md" not in (SKILLS_DIR/name/"SKILL.md").read_text(encoding="utf8"):
                errors.append("Missing production route in "+name)
        plan=fixture()
        frames,report=solve(plan)
        if (plan!=json.loads((OUT/"animation_plan.json").read_text(encoding="utf8"))
                or not all(c["bus"] in BUSES for c in plan["audio"])
                or len(frames["head"])!=240 or len(report["cuts"])!=1):
            errors.append("Phase B review clock or cue mismatch")
        for path in ("scripts/production.py","tools/hyperframes/node_modules/.bin/hyperframes.cmd",
                     "templates/characters/animation.json","exports/bruno_direction_v3/bruno_direction_v3.mp4"):
            if not (ROOT/path).is_file():
                errors.append("Missing production component "+path)
        if "PHASE_B.md" not in (ROOT/"docs/AGENT_HANDOFF.md").read_text(encoding="utf8"):
            errors.append("Missing Phase B resume instructions")
    except (ImportError,OSError,ValueError,TypeError,AttributeError,KeyError) as exc:
        errors.append(f"Production workflow error: {exc}")

    try:
        import quality, youtube_read
        route=re.search(r"^Release route: (.+)$",architecture,re.M).group(1).split(" > ")
        owners=re.findall(r"^- ([a-z-]+) = ([a-z-]+)$",architecture.split("## Phase C capability owners")[-1],re.M)
        expected={"shorts-creative-critic","football-shorts-quality-controller","youtube-shorts-growth-strategist",
                  "youtube-performance-tracker","channel-performance-learning"}
        if len(owners)!=5 or set(dict(owners))!=expected or expected & seen_names:
            errors.append("Invalid Phase C ownership")
        if len(set(route))!=len(route) or set(route)-seen_names or set(dict(owners).values())-set(route):
            errors.append("Invalid release route")
        for name in route+["football-story-generator","football-production-orchestrator"]:
            if "docs/PHASE_C.md" not in (SKILLS_DIR/name/"SKILL.md").read_text(encoding="utf8"):
                errors.append("Missing Phase C routing in "+name)
        for doc in ("PHASE_C.md","PHASE_C_REPORT.md","AGENT_HANDOFF.md"):
            link_count+=check_links(ROOT/"docs"/doc,errors)
        if sum(quality.WEIGHTS.values())!=100 or len(set(quality.GATES))!=11 or set(quality.ROUTES.values())-seen_names:
            errors.append("Invalid quality controller")
        if youtube_read.TOKEN.resolve().is_relative_to(ROOT) or any(not scope.endswith(".readonly") for scope in youtube_read.SCOPES.split()):
            errors.append("Check OAuth storage and scopes")
        fixture_report=quality.read(ROOT/"reports/phase-c/package.json")
        if fixture_report["status"]!="BLOCKED" or fixture_report["sha256"]!=quality.digest(OUT/"bruno_direction_v3.mp4"):
            errors.append("Fixture escaped review boundary or stale")
        for module in ("story_batch","creative"):
            if "learning_input" not in (ROOT/"scripts"/(module+".py")).read_text(encoding="utf8"):
                errors.append("Missing learning integration in "+module)
    except (ImportError,OSError,ValueError,TypeError,AttributeError,KeyError) as exc:
        errors.append(f"Phase C workflow error: {exc}")

    print(f"Specialized skills verified: {len(EXPECTED_SKILLS)+1}")
    print(f"Workflow skills verified: {len(EXPECTED_WORKFLOWS)}")
    print(f"Unique names verified: {len(seen_names)}")
    print(f"Relative links verified: {link_count}")
    print(f"AGENTS.md size: {len(agents_md.read_bytes()) if agents_md.exists() else 0} bytes")

    if errors:
        print("VALIDATION ERRORS:")
        for err in errors:
            print(f" - {err}")
        return 1

    print("ALL VALIDATION CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

