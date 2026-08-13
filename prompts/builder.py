"""Helpers for constructing VIABench task prompts."""

from collections.abc import Mapping
from typing import Any

from .constants import (
    INTERACTION_PROMPT,
    INTERACTION_TASKS,
    QUERY_PROMPT,
    QUERY_TASKS,
    TASK_PROMPT_TEMPLATES,
    VQA_TASKS,
)


def build_task_prompt(
    task: str,
    question: str | None = None,
    annotation: Mapping[str, Any] | None = None,
) -> str:
    """Build the inference prompt for a VIABench task.

    Args:
        task: Task abbreviation, such as ``OA``, ``VQA``, or ``ITA``.
        question: User question or request for VQA, query, and interaction tasks.
        annotation: Optional annotation record containing a ``question`` field.
            This is a convenience for callers that work directly with VIABench
            annotation files.

    Returns:
        A complete prompt ready to be paired with the task video.

    Raises:
        ValueError: If the task is unsupported or requires a missing question.
    """
    task = task.upper()

    if task in TASK_PROMPT_TEMPLATES:
        return TASK_PROMPT_TEMPLATES[task]

    user_text = question or _question_from_annotation(annotation)
    if task in QUERY_TASKS:
        return _append_user_text(QUERY_PROMPT, user_text, task)
    if task in VQA_TASKS or task in INTERACTION_TASKS:
        if user_text:
            return f"{INTERACTION_PROMPT} {user_text.strip()}"
        return INTERACTION_PROMPT

    supported_tasks = sorted(
        set(TASK_PROMPT_TEMPLATES) | QUERY_TASKS | VQA_TASKS | INTERACTION_TASKS
    )
    raise ValueError(
        f"Unsupported task '{task}'. Expected one of: {', '.join(supported_tasks)}"
    )


def _question_from_annotation(annotation: Mapping[str, Any] | None) -> str | None:
    if annotation is None:
        return None
    value = annotation.get("question")
    return value if isinstance(value, str) and value.strip() else None


def _append_user_text(prefix: str, user_text: str | None, task: str) -> str:
    if not user_text or not user_text.strip():
        raise ValueError(f"Task '{task}' requires a non-empty question or request.")
    return f"{prefix} {user_text.strip()}"
