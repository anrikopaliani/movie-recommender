from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import LanceDB
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI 
from langchain.prompts import PromptTemplate


from dotenv import load_dotenv
import streamlit as st 
import lancedb
import pandas as pd 
st.set_page_config(page_title="Movie recommendation")
st.header('Welcome to Movie Recommendation - Discover Your Next Favorite Film!')

load_dotenv()

embeddings = OpenAIEmbeddings()
uri = "data/sample-lancedb"
db = lancedb.connect(uri)


docsearch = LanceDB(connection=db,table_name="movies", embedding=embeddings)

md = pd.read_pickle("movies.pkl")


st.sidebar.title("Movie Recommendation System")
st.sidebar.markdown("Please enter your details and preferences below.")

age = st.sidebar.slider("What is your age?", 1, 100, 25)
gender = st.sidebar.radio("What is your gender?", ("Male", "Female", "Other"))
genre = st.sidebar.selectbox('What is your favourite movie genre?', md.explode('genres')['genres'].unique())

md_filtered = md[md['genres'].apply(lambda x: genre in x)]

template_prefix = """You are a movie recommender system that help users to find movies that match their preferences. 
Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.

{context}"""

user_info = """This is what we know about the user, and you can use this information to better tune your research:
Age: {age}
Gender: {gender}
genre: {genre}
"""

template_suffix= """Question: {question}
Your response:"""

user_info = user_info.format(age=age, gender=gender, genre=genre)

COMBINED_PROMPT = template_prefix +'\n'+ user_info +'\n'+ template_suffix
PROMPT = PromptTemplate(template=COMBINED_PROMPT, input_variables=["context", "question"])
chain_type_kwargs = {"prompt": PROMPT}


qa = RetrievalQA.from_chain_type(llm=OpenAI(), chain_type="stuff", retriever=docsearch.as_retriever(search_kwargs={'data': md_filtered}), return_source_documents=True, chain_type_kwargs=chain_type_kwargs)


query = st.text_input("Enter your question:", placeholder="What action movies do you suggest?")
if query:
    result = qa({"query": query})
    st.write(result['result'])