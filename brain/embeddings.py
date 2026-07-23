from AiBrowserAgent.brain.dependencies import *
from AiBrowserAgent.brain.prompts import *

def load_json(filepath):
    loader = JSONLoader(
        file_path=filepath,
        jq_schema=".",
        text_content=False,
    )
    return loader.load()


def load_pdf(filepath):

    doc = fitz.open(filepath)

    text = ""

    for page in doc:
        text += page.get_text()

    return splitter.create_documents([text])

def generate_embeddings(documents, filepath, filename):

    chunks = splitter.split_documents(documents)

    texts = []
    metadatas = []
    ids = []

    for i, chunk in enumerate(chunks):

        chunk.metadata["source"] = filepath
        chunk.metadata["chunk"] = i

        texts.append(chunk.page_content)
        metadatas.append(chunk.metadata)
        ids.append(f"{filename}_{i}")

    vectors = embeddings.embed_documents(texts)

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=vectors,
        metadatas=metadatas,
    )


def delete_embeddings(filepath):

    collection.delete(where={"source": filepath})

def clean_json_response(raw_response: str):
    """
    Removes markdown code fences and converts
    the response into a Python dictionary.
    """

    # remove ```json
    cleaned = re.sub(r"^```(?:json)?\s*", "", raw_response.strip())

    # remove ending ```
    cleaned = re.sub(r"\s*```$", "", cleaned)

    cleaned = cleaned.strip()

    return json.loads(cleaned)

def update_jsonfile(filepath, newdata):

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(newdata, file, indent=4)


def update_file_embeddings(documents, filepath, filename):

    delete_embeddings(filepath)
    generate_embeddings(documents, filepath, filename)


def get_context(instruction, k=4):

    query_embedding = embeddings.embed_query(instruction)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k,
    )

    return "\n\n".join(results["documents"][0])


def send_llm_a_prompt(prompt_text):

    response = llm.invoke(prompt_text)

    return response.content

if __name__=="__main__":
    filepath="AiBrowserAgent/data/The Art of Retainning Attention in Digital Era.pdf"


