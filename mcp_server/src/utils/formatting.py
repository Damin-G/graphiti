"""Formatting utilities for Graphiti MCP Server."""

from typing import Any

from graphiti_core.edges import EntityEdge
from graphiti_core.nodes import EntityNode


def format_node_result(node: EntityNode) -> dict[str, Any]:
    """Format an entity node into a readable result.

    Since EntityNode is a Pydantic BaseModel, we can use its built-in serialization capabilities.
    Excludes embedding vectors to reduce payload size and avoid exposing internal representations.

    Args:
        node: The EntityNode to format

    Returns:
        A dictionary representation of the node with serialized dates and excluded embeddings
    """
    result = node.model_dump(
        mode='json',
        exclude={
            'name_embedding',
        },
    )
    # Remove any embedding that might be in attributes
    result.get('attributes', {}).pop('name_embedding', None)
    return result


def format_fact_result(edge: EntityEdge) -> dict[str, Any]:
    """Format an entity edge into a readable result.

    Since EntityEdge is a Pydantic BaseModel, we can use its built-in serialization capabilities.

    Args:
        edge: The EntityEdge to format

    Returns:
        A dictionary representation of the edge with serialized dates and excluded embeddings
    """
    result = edge.model_dump(
        mode='json',
        exclude={
            'fact_embedding',
        },
    )
    result.get('attributes', {}).pop('fact_embedding', None)
    return result


def format_episode_result(episode, include_body: bool = False) -> dict[str, Any]:
    """Format an episodic node into a readable result.

    Args:
        episode: The EpisodicNode to format
        include_body: If True, include the full `content` field. If False,
            `content` is set to None (payload-size control for hybrid search).

    Returns:
        A dictionary representation of the episode matching EpisodeResult shape.
    """
    return {
        'uuid': episode.uuid,
        'name': episode.name,
        'source': episode.source.value
        if hasattr(episode.source, 'value')
        else str(episode.source),
        'source_description': episode.source_description,
        'created_at': episode.created_at.isoformat() if episode.created_at else None,
        'valid_at': episode.valid_at.isoformat() if getattr(episode, 'valid_at', None) else None,
        'group_id': episode.group_id,
        'content': episode.content if include_body else None,
    }


def format_community_result(community) -> dict[str, Any]:
    """Format a community node into a readable result."""
    return {
        'uuid': community.uuid,
        'name': community.name,
        'summary': getattr(community, 'summary', None),
        'group_id': community.group_id,
    }
