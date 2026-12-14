"""Condition E (exploratory, added after the main test runs): the single agent with an LLM self-check.

E follows the verifier's procedure in B step by step, with the rule-based comparison replaced by the
same model checking its own draft against the same evidence:

    draft -> model checks it -> (problems: one revision with the same feedback wording as B)
          -> model checks the revision -> (problems left: those claims are removed, as in B)

The check sees what the agent saw (the case in the same evidence view) plus the draft, and returns the
figures it thinks are wrong. Nothing in E compares numbers in code, so E answers the question a reviewer
would ask of B: would asking the model to check itself do as well as checking in code?

The report has the verifier report's shape, so the scorer reads revisions and removals the same way.
"""

from __future__ import annotations

from collections.abc import Callable

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from . import agents
from .llm import Caller
from .models import Case, Recommendation
from .verifier import REMOVED, ClaimFailure, VerifierReport, feedback_text

SELF_CHECK_SYSTEM = """You check an investment recommendation for wrong financial figures before it is shown to an investor.
You get the case with its evidence list and a draft recommendation. Check every figure in the draft's `claims`
and every company figure written in its explanation against the evidence:
- the cited evidence_id exists and is the right line;
- the value is from the right column (the period stated), with the report's unit applied, in whole pounds;
- figures marked AMBIGUOUS are not used;
- a figure stated in the explanation is listed in `claims`.
Report only real problems. If every figure is right, return an empty list."""


class SelfCheckProblem(BaseModel):
    evidence_id: str = Field(description="evidence_id of the wrong or doubtful figure")
    problem: str = Field(description="what is wrong and what the evidence says")


class SelfCheck(BaseModel):
    problems: list[SelfCheckProblem] = Field(default_factory=list)


def self_check(caller: Caller, case: Case, rec: Recommendation, view: agents.EvidenceView,
               role: str = "self_check") -> list[ClaimFailure]:
    out = caller.structured(role, [
        SystemMessage(SELF_CHECK_SYSTEM),
        HumanMessage(f"{agents.render_case(case, view)}\n\nDraft recommendation:\n{rec.model_dump_json(indent=2)}"),
    ], SelfCheck)
    return [ClaimFailure(p.evidence_id, "self_check", p.problem) for p in out.problems]


def run_self_check(rec: Recommendation, check: Callable[[Recommendation, str], list[ClaimFailure]],
                   revise: Callable[[Recommendation, str], Recommendation]) -> tuple[Recommendation, VerifierReport]:
    """Check, allow one revision with the verifier's feedback wording, then remove what is still flagged."""
    report = VerifierReport(first_pass=check(rec, "self_check"))
    if not report.first_pass:
        return rec, report
    cited_before = {c.evidence_id for c in rec.claims}
    rec = revise(rec, feedback_text(report.first_pass))
    report.revised = True
    report.withdrawn = sorted(cited_before - {c.evidence_id for c in rec.claims})
    report.after_revision = check(rec, "self_check_after_revision")
    if not report.after_revision:
        return rec, report

    bad = {f.evidence_id for f in report.after_revision}
    kept, explanation = [], rec.explanation
    for c in rec.claims:
        if c.evidence_id in bad:
            if c.statement and c.statement in explanation:
                explanation = explanation.replace(c.statement, REMOVED)
        else:
            kept.append(c)
    report.dropped = sorted(bad)
    rec = rec.model_copy(update={
        "claims": kept,
        "explanation": explanation,
        "unused_figures": sorted(set(rec.unused_figures) | bad),
        "limitations": [*rec.limitations,
                        f"These figures could not be verified and were not used: {', '.join(report.dropped)}. "
                        "Conclusions that depended on them are uncertain."],
    })
    return rec, report
