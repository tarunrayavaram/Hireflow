"""Debugging lab: identify a vector-index dimension mismatch before upsert.

Run: ``python debugging/01_dimension_mismatch.py``. Replace the TODO with the
correct design; see ``debugging/solutions/01_dimension_mismatch_solution.py``
only after attempting it.
"""
INDEX_DIMENSION = 768
MODEL_DIMENSION = 3072


def validate_dimension(index_dimension: int, model_dimension: int) -> None:
    # TODO: fail early with a useful error that names both dimensions and the fix.
    # Current bug: the code proceeds to an opaque database failure later.
    pass


if __name__ == "__main__":
    validate_dimension(INDEX_DIMENSION, MODEL_DIMENSION)
    print("Bug still present: no validation was performed.")
