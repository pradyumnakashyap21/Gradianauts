import httpx
import google.generativeai as genai
from googleapiclient.discovery import build
from app.config import settings
from typing import List, Dict, Any
from datetime import date
import json
import asyncio

# --- Real Gemini Service ---
class GeminiService:
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            generation_config={"response_mime_type": "application/json"}
        )

    async def generate_study_plan(
        self, subject: str, exam_date: str, daily_study_time: int, 
        session_length: int, topics: List[str], notes: str, internet_context: str
    ) -> List[Dict[str, Any]]:
        
        prompt = f"""
        You are an expert study planner. Create an efficient, day-by-day study plan for a student.

        **Student's Goal:**
        - Subject: {subject}
        - Exam Date: {exam_date}
        - Daily Study Time: {daily_study_time} minutes
        - Preferred Session Length: {session_length} minutes

        **Topics to Cover:**
        {', '.join(topics)}

        **Student's Personal Notes:**
        {notes or "No notes provided."}

        **Context from Internet Search on Topics:**
        {internet_context}

        **Your Task:**
        Generate a JSON list of daily study sessions from today ({date.today()}) until the exam date ({exam_date}). 
        Each session object in the list must have the following exact structure:
        {{
            "date": "YYYY-MM-DD",
            "topic_title": "Concise topic for the day",
            "topic_summary": "A 2-3 sentence summary of the key concepts to study for this topic.",
            "learning_objectives": ["A list", "of 3-5", "specific learning goals"]
        }}
        
        **Rules:**
        - Be efficient. Combine related subtopics.
        - Ensure all topics are covered.
        - Add review/buffer days.
        - Your entire output must be *only* the valid JSON list.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result = json.loads(response.text)
            
            if isinstance(result, list):
                return result
            elif isinstance(result, dict):
                for key, value in result.items():
                    if isinstance(value, list):
                        return value
            raise ValueError("No valid schedule list found")
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error parsing study plan: {e}")
            return []
        except Exception as e:
            print(f"Error calling Gemini API: {e}")
            return []

    async def generate_daily_quiz(self, topic: str, summary: str) -> List[Dict[str, Any]]:
        prompt = f"""
        Generate a 3-question multiple-choice quiz based on the topic and summary.
        
        Topic: {topic}
        Summary: {summary}
        
        Provide your response as a JSON list. Each object must have:
        - "question": The question text
        - "options": A list of 4 strings
        - "correct_answer": The full text of the correct option
        - "explanation": Brief explanation
        
        Output *only* the valid JSON list.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result = json.loads(response.text)
            
            if isinstance(result, list):
                return result
            elif isinstance(result, dict):
                for key, value in result.items():
                    if isinstance(value, list):
                        return value
            raise ValueError("No valid quiz found")
        except Exception as e:
            print(f"Error generating quiz: {e}")
            return []


# --- Real Google Search Service ---
class GoogleSearchService:
    def __init__(self):
        self.api_key = settings.GOOGLE_SEARCH_API_KEY
        self.cse_id = settings.GOOGLE_CSE_ID
        self.service = build("customsearch", "v1", developerKey=self.api_key)

    async def search_topics(self, topics: List[str]) -> str:
        """Search for multiple topics and return compiled snippets"""
        all_snippets = []
        for topic in topics:
            try:
                list_request = self.service.cse().list(
                    q=f"{topic} key concepts",
                    cx=self.cse_id,
                    num=2
                )
                res = await asyncio.to_thread(list_request.execute)
                
                if "items" in res:
                    for item in res["items"]:
                        snippet = item.get("snippet", "").replace("\n", " ")
                        all_snippets.append(f"Topic: {topic}\nContext: {snippet}\n")
            except Exception as e:
                print(f"Error searching for topic {topic}: {e}")
                all_snippets.append(f"Topic: {topic}\nContext: Search failed.\n")
        
        return "\n".join(all_snippets) if all_snippets else "No search results found"


# --- Real YouTube Service ---
class YouTubeService:
    def __init__(self):
        self.api_key = settings.YOUTUBE_API_KEY
        self.service = build("youtube", "v3", developerKey=self.api_key)

    async def search_videos(self, topic: str, subject: str) -> List[Dict[str, str]]:
        """Search YouTube for videos related to the topic"""
        query = f"{topic} {subject} tutorial"
        try:
            request = self.service.search().list(
                part="snippet",
                q=query,
                type="video",
                maxResults=3
            )
            response = await asyncio.to_thread(request.execute)
            
            videos = []
            if "items" in response:
                for item in response["items"]:
                    snippet = item["snippet"]
                    video_id = item["id"]["videoId"]
                    videos.append({
                        "title": snippet["title"],
                        "url": f"https://www.youtube.com/watch?v={video_id}",
                        "channel": snippet["channelTitle"]
                    })
            return videos
        except Exception as e:
            print(f"Error searching YouTube: {e}")
            return []

# --- Instantiate services ---
gemini_service = GeminiService()
google_search_service = GoogleSearchService()
youtube_service = YouTubeService()
