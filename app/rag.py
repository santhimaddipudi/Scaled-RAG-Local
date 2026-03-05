import os
from httpcore import stream
import httpx
from app.chroma_store import get_collection

async def answer(question,lb):
    col=get_collection()
    results=col.query(query_texts=[question],n_results=3)
    docs=results['documents'][0]
    
    context="\n----\n".join(docs)
    
    prompt=f"""You are a helpful assistant. Use the following context to answer the question.\nContext:\n{context}\n\nQuestion: {question}"""
    backend=lb.next()
    model=os.getenv("MODEL_NAME")
    
    async with httpx.AsyncClient(timeout=180) as client:
        response=await client.post(f"{backend}/api/generate",json={"model":model,"prompt":prompt,"stream":False})
        return response.json()["response"],backend