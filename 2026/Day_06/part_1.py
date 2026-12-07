from pathlib import Path
from typing import Dict, Set
from collections import deque
from statistics import mean

from Day_06.const import DAY, EXAMPLE_INPUT_FILE_NAME, INPUT_FILE_NAME
from Day_06.load_input import load_input
from utils.solve import test, solve

def compute_adjacency_list(instruction_manual: Dict[int, Set[int]]) -> Dict[int, Set[int]]:
    adj: Dict[int, Set[int]] = {}
    for light, connected_list in instruction_manual.items():
        if light not in adj:
            adj[light] = set()
        adj[light].update(connected_list)
        
        for neighbor in connected_list:
            if neighbor not in adj:
                adj[neighbor] = set()
            adj[neighbor].add(light)
    return adj

def get_all_degrees(adj: Dict[int, Set[int]]) -> Dict[int, int]:
    """
    Graph is undirected, so degree = out-degree = in-degree
    """
    return {light: len(neighbors) for light, neighbors in adj.items()}


def bfs(adj: Dict[int, Set[int]], start: int) -> Dict[int, int | None]:
    dist = {light: None for light in adj.keys()}
    dist[start] = 0

    queue = deque()
    queue.append(start)

    while queue:
        light = queue.popleft()
        
        for neighbor in adj[light]:
            if dist[neighbor] is None:
                dist[neighbor] = dist[light]+1
                queue.append(neighbor)

    return dist

def average_of_edges_solution(instruction_manual: Dict[int, Set[int]]) -> int:
    """
    The center is the cell with the minimum average distance to the edges
    """
    adj = compute_adjacency_list(instruction_manual)
    degrees = get_all_degrees(adj)
    
    edges = set([light for light, degree in degrees.items() if degree == 3])
    from_edges_sssp = {light: bfs(adj, light) for light in edges}

    # invert the sssp dictionary to make calculating averages easier
    to_edges_sssp = {light: {} for light in adj.keys()}
    for edge_light, dist in from_edges_sssp.items():
        for light, distance in dist.items():
            to_edges_sssp[light][edge_light] = distance
    
    average_distances = {light: mean(dist.values()) for light, dist in to_edges_sssp.items()}
    min_distance_light, min_distance = min(average_distances.items(), key=lambda t: t[1])
    return min_distance_light

def bfs_from_corners_solution(instruction_manual: Dict[int, Set[int]]) -> int:
    """
    By adding a pseudo-source to connected to the corners, the center will be the last cell explored
    """
    adj = compute_adjacency_list(instruction_manual)
    degrees = get_all_degrees(adj)
    corners = set([light for light, degree in degrees.items() if degree == 2])

    # add a pseudo-source
    pseudo_source_light = 0
    adj[pseudo_source_light] = set(corners)
    for corner in corners:
        adj[corner].add(pseudo_source_light)

    dist = bfs(adj, pseudo_source_light)
    center_light, center_light_distance = max(dist.items(), key=lambda t: t[1])
    return center_light

def solution(instruction_manual: Dict[int, Set[int]]) -> int:
    # return average_of_edges_solution(instruction_manual)
    return bfs_from_corners_solution(instruction_manual)

def main():
    example_instruction_manual = load_input(Path(f"Day_{DAY:02d}/{EXAMPLE_INPUT_FILE_NAME}"))
    expected_answer = 6
    test(expected_answer, solution, example_instruction_manual)

    instruction_manual = load_input(Path(f"Day_{DAY:02d}/{INPUT_FILE_NAME}"))
    solve(solution, instruction_manual)

if __name__ == "__main__":
    main()