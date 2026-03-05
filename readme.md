# Scaled RAG Mini project(Windows+CPU+VScode)
A local **RAG** mini project that:
- stores knwoledge in **ChromaDB** (Persitant local vectorDB)
- Retrives top-k chunks for a user question
- Builds a prompt with retrived text
- send prommpt to a local **Ollama** LLM (CPU frindly)
- Exposes a **Fast API** endpoint
- Incluides a **simple round robin load balancer** abstraction

Note : vLLM is GPU-Focused;This project used **Ollama** so it runs on **Windows without GPU**

**##Architecture**
![alt text](image-1.png)

**##Sample output:**
![alt text](image-2.png)
**##Next Improvements:**

- Health checks +retry per backend
- streaming response from Ollama
- chunking with overlap + metadata citations
- reranking top-k with cross-encoder
- caching embeddings and/or responses
- docker-compose for reproducible setup


