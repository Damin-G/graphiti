"""Response type definitions for Graphiti MCP Server."""

from typing import Any

from typing_extensions import TypedDict


class ErrorResponse(TypedDict):
    error: str


class SuccessResponse(TypedDict):
    message: str


class NodeResult(TypedDict):
    uuid: str
    name: str
    labels: list[str]
    created_at: str | None
    summary: str | None
    group_id: str
    attributes: dict[str, Any]


class NodeSearchResponse(TypedDict):
    message: str
    nodes: list[NodeResult]


class FactSearchResponse(TypedDict):
    message: str
    facts: list[dict[str, Any]]


class EpisodeSearchResponse(TypedDict):
    message: str
    episodes: list[dict[str, Any]]


class StatusResponse(TypedDict):
    status: str
    message: str


class EpisodeResult(TypedDict):
    uuid: str
    name: str
    source: str
    source_description: str | None
    created_at: str | None
    valid_at: str | None
    group_id: str
    content: str | None  # None unless include_episode_bodies=True or via get_episode


class CommunityResult(TypedDict):
    uuid: str
    name: str
    summary: str | None
    group_id: str


class HybridSearchResponse(TypedDict):
    message: str
    nodes: list[NodeResult]
    edges: list[dict[str, Any]]  # facts are dicts per format_fact_result
    episodes: list[EpisodeResult]
    communities: list[CommunityResult]
