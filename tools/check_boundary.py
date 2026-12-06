"""Review-only source custody check; never grants SDK release authority."""
import argparse
import json
import re
import sys
from pathlib import Path

CONTRACTS = {
    "embedding": "nulang-embed/1",
    "document": "nulang-ui/1",
    "message": "nulang-ui-msg/1",
    "runtime_profile": "mobile-runtime",
}
REQUIRED_PRS = frozenset((
    201, 202, 203, 204, 205, 206, 208, 209, 210, 212, 213, 214,
    215, 216, 436, 445, 1485, 1487, 1489, 1490, 1494, 1496, 1701,
    1950, 1951, 1958, 1961, 2102, 2103, 2104, 2105, 2106, 2431,
    2433, 2437, 2622,
))
QUALIFICATION = frozenset((
    "embedding_authority", "interpreter_profile", "swift_conformance",
    "kotlin_conformance", "apple_xcframework", "android_aar",
    "native_reference_app", "independent_review",
))
SHA = re.compile(r"[0-9a-f]{40}")

def require(condition, message):
    if not condition:
        raise ValueError(message)

def is_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None

def validate(lock):
    require(isinstance(lock, dict), "lock must be an object")
    require(set(lock) == {"schema", "upstream", "core", "contracts", "status",
                          "pull_requests", "qualification"}, "unexpected lock fields")
    require(type(lock["schema"]) is int and lock["schema"] == 1, "unsupported lock schema")
    require(lock["upstream"] == "nulang-org/nulang", "wrong upstream")
    core = lock["core"]
    require(isinstance(core, dict) and set(core) == {"commit", "tree"}, "bad core identity")
    require(all(is_sha(x) for x in core.values()), "core must be pinned to commit and tree")
    require(lock["contracts"] == CONTRACTS, "unsupported or duplicate contract authority")
    require(lock["status"] == "review-only", "only review-only custody is implemented")
    prs = lock["pull_requests"]
    require(isinstance(prs, list), "pull_requests must be a list")
    seen = set()
    for pr in prs:
        require(isinstance(pr, dict) and set(pr) == {
            "number", "url", "head", "tree", "parents", "base", "base_ref", "state", "draft"
        }, "invalid PR record")
        n = pr["number"]
        require(type(n) is int and n > 0 and n not in seen, "invalid or duplicate PR number")
        seen.add(n)
        require(pr["url"] == f"https://github.com/nulang-org/nulang/pull/{n}", "wrong PR source")
        require(all(is_sha(pr[k]) for k in ("head", "tree", "base")), "invalid Git identity")
        require(isinstance(pr["parents"], list) and pr["parents"]
                and all(is_sha(x) for x in pr["parents"]), "invalid parent identity")
        require(isinstance(pr["base_ref"], str) and pr["base_ref"], "missing base ref")
        require(pr["state"] in {"open", "closed", "merged"} and type(pr["draft"]) is bool,
                "invalid PR state")
    require(REQUIRED_PRS <= seen, "missing required upstream lineage")
    q = lock["qualification"]
    require(isinstance(q, dict) and set(q) == QUALIFICATION, "missing qualification gate")
    require(all(v == "pending" for v in q.values()), "unverified qualification assertion")

def release_allowed(lock):
    # This initial custody repository has no artifact verification or signing
    # authority. Even a self-attested change to the JSON cannot grant release.
    try:
        validate(lock)
    except ValueError:
        return False
    return False

def no_duplicates(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, "duplicate JSON key: " + key)
        obj[key] = value
    return obj

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lock", type=Path, default=Path(__file__).resolve().parents[1] / "upstream-lock.json")
    parser.add_argument("--release", action="store_true")
    args = parser.parse_args()
    try:
        lock = json.loads(args.lock.read_text(), object_pairs_hook=no_duplicates)
        validate(lock)
        if args.release and not release_allowed(lock):
            raise ValueError("SDK publication blocked: native qualification and independent review pending")
    except (OSError, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1
    print(f"review-only custody: {len(lock['pull_requests'])} PR identities; release blocked")
    return 0

if __name__ == "__main__":
    sys.exit(main())
