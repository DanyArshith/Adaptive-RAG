from pathlib import Path

from langchain_core.documents import Document
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

from src.embeddings import create_embedding_model
from src.vector_store import load_vector_store


ANSWER_PROMPT = PromptTemplate.from_template(
    """Answer the question using only the supplied context.
If the context does not contain enough information, say so instead of guessing.
Cite supporting sources using their [Source N] labels.

Context:
{context}

Question:
{question}

Answer:"""
)


class BasicRAGPipeline:
    """Dense retrieval followed by local, context-grounded generation."""

    def __init__(
        self,
        chroma_dir: str | Path,
        embedding_model: str,
        llm_model: str,
        top_k: int = 4,
    ) -> None:
        if top_k <= 0:
            raise ValueError("top_k must be greater than zero")

        embeddings = create_embedding_model(embedding_model)
        store = load_vector_store(embeddings, str(chroma_dir))
        self.retriever = store.as_retriever(search_kwargs={"k": top_k})
        self.llm = ChatOllama(model=llm_model, temperature=0)

    def answer(self, question: str) -> tuple[str, list[Document]]:
        """Return the generated answer and the documents used as context."""
        if not question.strip():
            raise ValueError("Question cannot be empty")

        documents = self.retriever.invoke(question)
        context_parts = []
        for number, document in enumerate(documents, start=1):
            source = Path(document.metadata.get("source", "unknown")).name
            page = document.metadata.get("page")
            page_label = str(page + 1) if isinstance(page, int) else "unknown"
            context_parts.append(
                f"[Source {number}: {source}, page {page_label}]\n"
                f"{document.page_content}"
            )

        prompt = ANSWER_PROMPT.format(
            question=question,
            context="\n\n".join(context_parts),
        )
        response = self.llm.invoke(prompt)
        return str(response.content), documents
