import os
from langchain_community.document_loaders import GitHubIssuesLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

class DataVault:
    def __init__(self):
        # We use OpenAI for embeddings, but this could be local (Llama)
        self.embeddings = OpenAIEmbeddings()
        self.vector_store = None
        self.db_path = "./chroma_db"

    def sync_github_repo(self, repo_owner: str, repo_name: str):
        """
        Logic: Load -> Chunk -> Index. 
        Why: AI context windows are limited. We 'chunk' to find only the relevant 
        pieces of a 200k+ email/issue archive.
        """
        loader = GitHubIssuesLoader(
            repo=f"{repo_owner}/{repo_name}",
            access_token=os.getenv("GITHUB_TOKEN"),
            state="all"
        )
        
        # Load unstructured data
        docs = loader.load()
        
        # JD Requirement: 'Chunking'. We use a 1000-char overlap to keep context.
        splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
        chunks = splitter.split_documents(docs)
        
        # Create/Update the 'Data Vault'
        self.vector_store = Chroma.from_documents(
            documents=chunks, 
            embedding=self.embeddings, 
            persist_directory=self.db_path
        )
        return f"Successfully indexed {len(chunks)} fragments from {repo_name}."

    def query_vault(self, query: str):
        """Search the vault for the most relevant data."""
        if not self.vector_store:
            self.vector_store = Chroma(persist_directory=self.db_path, embedding_function=self.embeddings)
        
        results = self.vector_store.similarity_search(query, k=3)
        return "\n".join([res.page_content for res in results])