from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.document_loaders import JSONLoader
from langchain_chroma import Chroma

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
 

import pickle
import faiss
import json
import fitz
import re
import chromadb
from pypdf import PdfReader

client = chromadb.PersistentClient(path="AiBrowserAgent/data/embeddings")
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)
load_dotenv()
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)
collection = client.get_or_create_collection(name="browser_memory")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)
