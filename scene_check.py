"""Check whether dialogue assumes facts or outcomes a character cannot know yet."""
import json
import sys


def check(scene):
    facts = scene["facts"]
    findings = []
    for line in scene["lines"]:
        for key, asserted in line["uses"].items():
            fact = facts.get(key)
            reason = None
            if fact is None:
                reason = "No source establishes this fact"
            elif fact["at"] >= line["at"]:
                reason = "The source appears after or on this line"
            elif "*" not in fact["known_by"] and line["speaker"] not in fact["known_by"]:
                reason = "The speaker has not learned this"
            elif asserted == "confirmed" and fact["state"] != "confirmed":
                reason = f"Source records {fact['state']}, not confirmation"
            if reason:
                findings.append({
                    "line": line["id"], "fact": key, "reason": reason,
                    "source": fact["source"] if fact else None
                })
    return findings


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as file:
        print(json.dumps(check(json.load(file)), indent=2))

