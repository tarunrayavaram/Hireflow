"""One possible solution for the vector dimension debugging lab."""
INDEX_DIMENSION = 768
MODEL_DIMENSION = 3072


def validate_dimension(index_dimension: int, model_dimension: int) -> None:
    if index_dimension != model_dimension:
        raise ValueError(
            f"Embedding model produces {model_dimension} dimensions, but the index expects "
            f"{index_dimension}. Recreate/configure the index to match the embedding model."
        )


if __name__ == "__main__":
    validate_dimension(INDEX_DIMENSION, MODEL_DIMENSION)
