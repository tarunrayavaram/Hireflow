"""Transparent, post-retrieval candidate filters.

Search answers *who resembles the request*; filters answer *who satisfies a
declared constraint*. Keeping this logic explicit makes it easy to audit for
over-filtering and to discuss fairness with learners.
"""
from typing import Any


def _value(candidate: dict[str, Any], key: str, default: Any = None) -> Any:
    """Read a field from either a flat result or its metadata payload."""
    return candidate.get(key, candidate.get("metadata", {}).get(key, default))


def filter_by_skills(candidates: list[dict[str, Any]], required_skills: list[str]) -> list[dict[str, Any]]:
    """Keep candidates that contain every requested skill (case-insensitive)."""
    requested = {skill.casefold().strip() for skill in required_skills if skill.strip()}
    if not requested:
        return list(candidates)
    return [candidate for candidate in candidates if requested.issubset(
        {str(skill).casefold().strip() for skill in (_value(candidate, "skills", []) or [])}
    )]


def filter_by_location(candidates: list[dict[str, Any]], target_locations: list[str]) -> list[dict[str, Any]]:
    """Keep candidates whose stated location includes a target location."""
    targets = [location.casefold().strip() for location in target_locations if location.strip()]
    if not targets:
        return list(candidates)
    return [candidate for candidate in candidates if any(
        target in str(_value(candidate, "location", "")).casefold() for target in targets
    )]


def filter_by_experience(candidates: list[dict[str, Any]], min_experience: float) -> list[dict[str, Any]]:
    """Keep only candidates with known experience at or above the threshold."""
    result: list[dict[str, Any]] = []
    for candidate in candidates:
        try:
            if float(_value(candidate, "experience")) >= min_experience:
                result.append(candidate)
        except (TypeError, ValueError):
            continue
    return result


def apply_filters(
    candidates: list[dict[str, Any]],
    required_skills: list[str] | None = None,
    target_locations: list[str] | None = None,
    min_experience: float | None = None,
) -> list[dict[str, Any]]:
    """Apply strict skills, location, and experience constraints in order."""
    filtered = filter_by_skills(candidates, required_skills or [])
    filtered = filter_by_location(filtered, target_locations or [])
    return filter_by_experience(filtered, min_experience) if min_experience is not None else filtered
