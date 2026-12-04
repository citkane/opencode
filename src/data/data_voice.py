# the data domain's model facing string contract: the registry's and the edge's messages

from voice import error, success


# the registry's messages

def node_absent(domain: str, uid: int) -> str:
    return f"uid {uid} has no node in {domain}'s database"


def node_stale(domain: str, uid: int) -> str:
    return f"uid {uid} is marked stale in {domain}"


# the edge's messages

def relation_invalid(relation: str) -> str:
    return error("link_decision", f"relation {relation} is not one of part-of, depends-on, derived-from")


def link_failed(parent_uid: int, child_uid: int) -> str:
    return error("link_decision", f"edge {parent_uid} -> {child_uid} is already linked or an endpoint has no registry node")


def edge_linked(parent_uid: int, child_uid: int, relation: str) -> str:
    return success(f"edge {parent_uid} -> {child_uid}", f"linked as {relation}")
