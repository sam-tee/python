import numpy as np
from scipy.spatial.distance import cdist


def dice_coef(maskA: np.ndarray, maskB: np.ndarray) -> float:
    """
    Calculates the dice overlap coefficient between two binary masks
    """
    intersection = np.sum(np.logical_and(maskA, maskB))
    return 2 * intersection / (np.sum(maskA) + np.sum(maskB))


def hausdorff_distribution(
    maskA: np.ndarray, maskB: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """
    Calculates the distribution of distances for the Hausdorff distance calculation.

    For each point in maskA, it calculates the minimum distance to any point in maskB.
    It does the same for maskB to maskA.

    Args:
        maskA: First binary mask.
        maskB: Second binary mask.

    Returns:
        A tuple of two numpy arrays:
        - distances_A_to_B: an array of minimum distances from each point in maskA to maskB.
        - distances_B_to_A: an array of minimum distances from each point in maskB to maskA.
    """
    coordsA = np.argwhere(maskA)
    coordsB = np.argwhere(maskB)

    if len(coordsA) == 0 and len(coordsB) == 0:
        return np.array([]), np.array([])
    if len(coordsA) == 0:
        return np.array([]), np.full(len(coordsB), np.inf)
    if len(coordsB) == 0:
        return np.full(len(coordsA), np.inf), np.array([])

    dist_matrix = cdist(coordsA, coordsB)

    distances_A_to_B = np.min(dist_matrix, axis=1)
    distances_B_to_A = np.min(dist_matrix, axis=0)

    return distances_A_to_B, distances_B_to_A


def hausdorff_distance(maskA: np.ndarray, maskB: np.ndarray) -> float:
    """
    Calculates the Hausdorff distance between two binary masks.
    This is the maximum of the two directed Hausdorff distances.
    """
    dist_a_to_b, dist_b_to_a = hausdorff_distribution(maskA, maskB)

    if len(dist_a_to_b) == 0 and len(dist_b_to_a) == 0:
        return 0.0

    max_dist_a = np.max(dist_a_to_b) if len(dist_a_to_b) > 0 else 0.0
    max_dist_b = np.max(dist_b_to_a) if len(dist_b_to_a) > 0 else 0.0

    return max(max_dist_a, max_dist_b)


mask_a = np.array(
    [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]], dtype=np.int8
)

mask_b = np.array(
    [[1, 1, 1, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0]], dtype=np.int8
)

print(f"Dice coefficient: {dice_coef(mask_a, mask_b)}")
print(f"Hausdorff distance: {hausdorff_distance(mask_a, mask_b)}")
