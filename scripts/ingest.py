import glob
from app.chroma_store import get_collection

def chunk(text,size=500):
    return [text[i:i+size] for i in range(0, len(text), size)]

def main():
    col=get_collection()
    files=glob.glob("data/*.txt")
  
    ids,docs=[],[]
  
    for f in files:
      with open(f,"r",encoding="utf-8") as file:
        text=file.read()
      for i,ch in enumerate(chunk(text)):
        ids.append(f"{f}_{i}")
        docs.append(ch)
        
    col.upsert(ids=ids,documents=docs)
    print("Ingestion complete.")
if __name__=="__main__":    
    main()
   