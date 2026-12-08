"""PeerParley Demo: the fictional class this app is pre-loaded with.

Creates two evaluations of DEMO 301 (4 teams, 16 fictional students) in this
app's own storage, exactly as if the students had used their personal links:

  DEMO 301 · Eval 1  (midterm)  CLOSED  15 of 16 submitted (Emerson Templeton never did)
  DEMO 301 · Eval 2  (final)    OPEN    15 of 16 submitted (Morgan Demoski's form is left
                                         empty so it can be filled in live)

Eval 2 carries its own grading rules (bonuses allowed up to +10%).

The app calls `ensure_seeded` after sign-in, so a brand-new deployment, or a
Streamlit Cloud restart that wiped local storage, comes back with the class in
place. `reset` puts both evaluations back to their starting state.
"""
from __future__ import annotations

import copy
import dataclasses
import json
import os
from datetime import datetime, timedelta
from typing import List

import pandas as pd

from . import survey
from .grading import GradeSettings

_HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_HERE, "demo_data.json"), encoding="utf-8") as _fh:
    DATA = json.load(_fh)

COURSE = DATA["course"]
SLUGS = [survey.slugify(COURSE, ev["eval_no"]) for ev in DATA["evals"]]
DEFAULT_OWNER = "admin"


def contact_frame() -> pd.DataFrame:
    return pd.DataFrame(DATA["contacts"])


def is_seeded(vault) -> bool:
    return all(survey.load_roster_snapshot(vault, s) is not None for s in SLUGS)


def _delete_all(vault) -> None:
    for slug in SLUGS:
        if survey.load_roster_snapshot(vault, slug) is not None:
            survey.delete_survey(vault, slug)
    try:
        vault.refresh()
    except Exception:  # noqa: BLE001
        pass


def seed(vault, owner: str = DEFAULT_OWNER) -> List[str]:
    """Write both evaluations. Existing DEMO 301 evaluations are replaced."""
    _delete_all(vault)
    now = datetime.now().replace(second=0, microsecond=0)
    report = []
    for ev in DATA["evals"]:
        eval_no = ev["eval_no"]
        slug = survey.slugify(COURSE, eval_no)
        cfg = copy.deepcopy(survey.DEFAULT_SURVEY)
        cfg["title"] = ev["title"]
        cfg["is_open"] = True
        cfg[survey.CLOCK_KEY] = 0
        cfg["opens_at"] = (now + timedelta(days=ev["opens_days"])).isoformat()
        cfg["closes_at"] = (now + timedelta(days=ev["closes_days"])).isoformat()
        survey.save_setup(COURSE, eval_no, contact_frame(), cfg, vault=vault, owner=owner)

        snap = survey.load_roster_snapshot(vault, slug)
        ids = {m["name"]: str(m["id"]) for _t, mem in snap["teams"].items() for m in mem}
        team_of = {m["name"]: t for t, mem in snap["teams"].items() for m in mem}
        pos_of = {m["name"]: i for _t, mem in snap["teams"].items()
                  for i, m in enumerate(mem)}
        cats = cfg["ranking_categories"]
        t0 = now + timedelta(days=ev["opens_days"])
        saved, skipped = 0, []
        for team in ev["teams"]:
            for who in team["names"]:
                ans = team["answers"].get(who)
                if ans is None or who in ev.get("leave_empty", []):
                    skipped.append(who)
                    continue
                members = {}
                for mate in team["names"]:
                    a = ans[mate]
                    entry = {"ratings": list(a["r"]), "rank": cats[a["rank"] - 1],
                             "alloc": int(a["usd"])}
                    if mate != who:
                        entry["improve"] = a["improve"]
                        entry["contribution"] = a["contrib"]
                    members[ids[mate]] = entry
                saved += 1
                survey.save_response_by_id(vault, slug, ids[who], {
                    "slug": slug, "team": team_of[who], "pos": pos_of[who],
                    "member_id": ids[who], "evaluator": who,
                    "evaluator_key": survey.name_key(who),
                    "submitted": (t0 + timedelta(hours=5 + saved * 7)).isoformat(
                        timespec="seconds"),
                    "members": members,
                    "self_contribution": ans["self"],
                    "confidential": ans["conf"],
                })
        if ev.get("grading"):
            survey.save_grading(vault, slug,
                                dataclasses.asdict(GradeSettings(**ev["grading"])), {})
        report.append(f"{COURSE} · Eval {eval_no}: {saved} responses, "
                      f"{survey.window_state(cfg)}; not submitted: "
                      f"{', '.join(skipped) or 'none'}")
    try:
        vault.refresh()
    except Exception:  # noqa: BLE001
        pass
    return report


def ensure_seeded(vault, owner: str = DEFAULT_OWNER) -> bool:
    """Seed if either evaluation is missing. True when it seeded."""
    if is_seeded(vault):
        return False
    seed(vault, owner)
    return True
