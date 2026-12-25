from langchain_huggingface import HuggingFaceEmbeddings


def create_embedding_model(model_name: str) -> HuggingFaceEmbeddings:
    """Load a local Hugging Face sentence-transformer embedding model."""
    return HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )
