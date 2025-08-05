# Movie Recommendation App

Discover your next favorite film with this interactive movie recommendation system powered by Streamlit and LangChain!

![App Screenshot](images/screenshot.png)


## Features

- **Personalized Recommendations:** Get movie suggestions tailored to your age, gender, and favorite genre.
- **Natural Language Queries:** Ask questions like "What action movies do you suggest?" and receive curated answers.
- **Context-Aware Responses:** The app uses your preferences and context to provide relevant movie recommendations.

## How It Works

1. **User Input:** Enter your age, gender, and preferred genre in the sidebar.
2. **Query:** Type your movie-related question in the main input box.
3. **Recommendation:** The app filters movies and uses an AI-powered prompt to suggest movies matching your preferences.

## Setup

1. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
2. **Prepare Data:**
   - Ensure `movies.pkl` is present in the root directory.
   - The LanceDB database should be in `data/sample-lancedb`.

3. **Environment Variables:**
   - Add your OpenAI API key to a `.env` file:
     ```
     OPENAI_API_KEY=your-api-key
     ```

4. **Run the App:**
   ```sh
   streamlit run movie-recommendation.py
   ```

## File Structure

- `movie-recommendation.py` — Main Streamlit app.
- `movies.pkl` — Pickled DataFrame of movies.
- `data/sample-lancedb/` — LanceDB vector database.
- `.env` — Environment variables.

## Technologies Used

- [Streamlit](https://streamlit.io/)
- [LangChain](https://python.langchain.com/)
- [LanceDB](https://lancedb.com/)
- [OpenAI API](https://platform.openai.com/)

## Example Usage

1. Select your age, gender, and favorite genre.
2. Ask: `Suggest some animated action movies.`
3. Receive movie recommendations with descriptions.
