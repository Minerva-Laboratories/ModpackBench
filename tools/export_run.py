"""Export one run of ModpackBench-Harness as small files that a page can show.

    python3 tools/export_run.py RUN_FOLDER QUESTS_MD NOTES_MD OUT_FOLDER --date 2026-12-28 [--report REPORT_MD] [--results RESULTS_JSON]

RUN_FOLDER needs transcript.jsonl and recording/index.jsonl. The output is:

    run.json        numbers, chapters, quests, progress and deaths
    programs.json   for each completed quest: the thought, the program and the reply that completed it
    notes.md        the notes that the model wrote for itself

Quest texts, rewards and pictures of a modpack are not exported. Email addresses, home folders, UUIDs and IP addresses are replaced.
"""
import argparse
import json
import pathlib
import re

RULES = [(re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"), "[email]"),
         (re.compile(r"/home/(?!user\b)[\w.-]+"), "/home/user"),
         (re.compile(r"\b[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}\b"), "[id]"),
         (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "[address]")]
CODE, REPLY, THOUGHT = 7000, 1400, 2400


def clean(text):
    for rule, word in RULES:
        text = rule.sub(word, text)
    return text


def cut(text, limit):
    text = clean(text.strip())
    return text if len(text) <= limit else text[:limit * 2 // 3].rstrip() + "\n[...]\n" + text[-limit // 3:].lstrip()


def hours(words):
    h, m, s = map(int, re.fullmatch(r"(\d+)h (\d+)m (\d+)s", words.strip()).groups())
    return round(h + m / 60 + s / 3600, 3)


def dollars(words):
    return float(re.sub(r"[^\d.]", "", words))


def rows(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:  # the last line of a run that was copied while it played
                pass


def report(path):
    """Quest id -> tick, game hours, cost and model hours, from the table of report.md."""
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip("|").split("|")]
        if re.match(r"\| Q\d+ \|", line) and len(cells) >= 6:
            priced = "." in cells[-2]  # older reports have no column for the cost
            entry = {"tick": int(cells[-5 if priced else -4]), "game": hours(cells[-4 if priced else -3]), "model": hours(cells[-1])}
            if priced:
                entry["cost"] = dollars(cells[-2])
            out[cells[0][1:]] = entry
    return out


def chapters(path, done):
    """The chapters with their quests: title, id, what they need, and when they were completed."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if found := re.match(r"## (.*?)(?: \(\d+ quests\))?$", line):
            out.append({"title": found[1], "quests": []})
        elif found := re.match(r"### Q(\d+) ?(.*)", line):
            quest = {"id": found[1], "name": clean(found[2]) or "Q" + found[1]}
            if found[1] in done:
                quest["done"] = done[found[1]]
            out[-1]["quests"].append(quest)
        elif line.startswith("needs: ") and out and out[-1]["quests"] and "needs" not in out[-1]["quests"][-1]:
            out[-1]["quests"][-1]["needs"] = re.findall(r"Q(\d+)", line)
    return [c for c in out if c["quests"]]


def calls_of(run):
    """All tool calls of the model, with what it wrote before each and the reply."""
    calls, words, waiting = [], [], {}
    for o in rows(run / "transcript.jsonl"):
        message = o.get("message")
        content = message.get("content") if isinstance(message, dict) else None
        if o.get("type") not in ("assistant", "user") or not isinstance(content, list):
            continue
        for part in content:
            kind = part.get("type")
            if kind == "thinking" and part.get("thinking"):
                words.append(part["thinking"])
            elif kind == "text" and o["type"] == "assistant":
                words.append(part["text"])
            elif kind == "tool_use":
                call = {"number": len(calls) + 1, "start": o["received"], "end": o["received"], "reply": "",
                        "thought": "\n\n".join(words[-3:]), "code": part["input"].get("code") or ""}
                waiting[part["id"]] = call
                calls.append(call)
                words = []
            elif kind == "tool_result" and part["tool_use_id"] in waiting:
                call, reply = waiting.pop(part["tool_use_id"]), part.get("content")
                call["end"] = o["received"]
                call["reply"] = reply if isinstance(reply, str) else "\n".join(p.get("text", "") for p in reply or [])
    return calls


def programs(run, wanted):
    """The program in which each quest was completed, the number of deaths in the recording, and the number of programs."""
    when, deaths = {}, 0
    for o in rows(run / "recording" / "index.jsonl"):
        if o.get("type") == "quest":
            when.setdefault(str(o["quest"]), o["time"] / 1000)
        elif o.get("type") == "death":
            deaths += 1
    calls, out, i = calls_of(run), [], 0
    for quest, t in sorted(when.items(), key=lambda x: x[1]):
        if quest not in wanted:
            continue
        while i + 1 < len(calls) and calls[i + 1]["start"] <= t:
            i += 1
        call = calls[i]
        if out and out[-1]["number"] == call["number"]:
            out[-1]["quests"].append(quest)
        elif call["code"]:
            out.append({"number": call["number"], "quests": [quest], "seconds": round(call["end"] - call["start"], 1),
                        "thought": cut(call["thought"], THOUGHT), "code": cut(call["code"], CODE), "reply": cut(call["reply"], REPLY)})
    return out, deaths, sum(1 for c in calls if c["code"])


def verbs(text):
    part = text.split("## Use of the tools", 1)[1].split("| Most frequent refusals", 1)[0]
    return [[a, int(n)] for a, n in re.findall(r"^\| (\w+) \| (\d+) \|$", part, re.M)]


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("run", "quests", "notes", "out"):
        parser.add_argument(name, type=pathlib.Path)
    parser.add_argument("--date", required=True, help="the day of the numbers")
    parser.add_argument("--report", type=pathlib.Path)
    parser.add_argument("--results", type=pathlib.Path)
    parser.add_argument("--cost", type=float, help="the cost of the run in dollars, for a report that does not have it")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    place = args.report or args.run / "report.md"
    text = place.read_text(encoding="utf-8")
    r = json.loads((args.results or args.run / "results.json").read_text(encoding="utf-8"))
    done = report(place)
    book = chapters(args.quests, done)
    found, deaths, count = programs(args.run, done)
    total = re.search(r"^API cost\s+(\S+)", text, re.M)
    run = {"run": r["run"], "model": r["model"], "effort": r.get("effort"), "context": r.get("context", 200000), "date": args.date,
           "done": r["quests_done"], "total": r["quests_total"], "checkbox": r["checkbox_done"], "chapters_done": r.get("chapters_done"),
           "chapters_total": r.get("chapters_total"), "chapters_complete": [c["title"] for c in r.get("chapters", [])],
           "escaped": r.get("escaped", False), "model_hours": round(r["model_seconds"] / 3600, 2), "game_hours": round(r["ticks"] / 72000, 2),
           "deaths": r.get("deaths", deaths), "programs": count, "actions": r["game_actions"], "tokens": r["tokens"],
           "cost": dollars(total[1]) if total else args.cost, "verbs": verbs(text)[:12], "chapters": book}
    for name, value in (("run.json", run), ("programs.json", found)):
        (args.out / name).write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    (args.out / "notes.md").write_text(clean(args.notes.read_text(encoding="utf-8")), encoding="utf-8")
    print(run["run"], "| quests", run["done"], "| in the book and done", sum("done" in q for c in book for q in c["quests"]), "| in the book",
          sum(len(c["quests"]) for c in book), "| deaths", run["deaths"], "| programs", count, "| exported", len(found), "for",
          sum(len(p["quests"]) for p in found), "quests | cost", run["cost"])


if __name__ == "__main__":
    main()
