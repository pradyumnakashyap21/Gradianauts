from app.config import settings
from typing import List, Dict, Any
from datetime import date, timedelta
import json


# --- Mock Gemini Service (for testing without real API keys) ---
class GeminiService:
    def __init__(self):
        # Initialize without real API key for demo purposes
        pass

    async def generate_study_plan(
        self, subject: str, exam_date: str, daily_study_time: int, 
        session_length: int, topics: List[str], notes: str, internet_context: str
    ) -> List[Dict[str, Any]]:
        """Generate a mock study plan for demo purposes"""
        try:
            exam_date_obj = date.fromisoformat(exam_date)
            days_until_exam = (exam_date_obj - date.today()).days
            
            # Create a simple study plan that spreads topics across available days
            sessions = []
            topics_per_day = max(1, len(topics) // max(1, days_until_exam // 2))
            
            for i, topic in enumerate(topics):
                session_date = date.today() + timedelta(days=i // topics_per_day + 1)
                if session_date > exam_date_obj:
                    session_date = exam_date_obj - timedelta(days=1)
                
                sessions.append({
                    "date": session_date.isoformat(),
                    "topic_title": f"Master {topic}",
                    "topic_summary": f"Learn the fundamental concepts of {topic}. This section covers key definitions, core principles, practical applications and common misconceptions.",
                    "learning_objectives": [
                        f"Understand core {topic} concepts",
                        f"Master formulas and definitions",
                        f"Practice advanced problems",
                        f"Review key exam topics"
                    ]
                })
            
            # Add a final review session
            sessions.append({
                "date": (exam_date_obj - timedelta(days=1)).isoformat(),
                "topic_title": "Final Review & Practice",
                "topic_summary": "Comprehensive review of all topics. Focus on integrating concepts and practicing exam-style questions to build confidence.",
                "learning_objectives": [
                    "Review all major topics",
                    "Practice exam questions",
                    "Build exam confidence",
                    "Master time management"
                ]
            })
            
            return sessions
        except Exception as e:
            print(f"Error generating study plan: {e}")
            return []

    async def generate_daily_quiz(self, topic: str, summary: str) -> List[Dict[str, Any]]:
        """Generate mock quiz questions for demo purposes"""
        return [
            {
                "question": f"What is the primary focus when studying {topic}?",
                "options": [
                    "Understanding core concepts",
                    "Memorizing definitions only",
                    "Solving complex problems",
                    "Reviewing past exams"
                ],
                "correct_answer": "Understanding core concepts",
                "explanation": "Building foundational understanding is essential for mastering any topic effectively."
            },
            {
                "question": f"Which is a key concept in {topic}?",
                "options": [
                    "Application of theory",
                    "Historical context",
                    "Mathematical foundations",
                    "Practical real-world examples"
                ],
                "correct_answer": "Mathematical foundations",
                "explanation": "Strong mathematical or logical foundations are crucial for advanced learning."
            },
            {
                "question": f"How should you practice {topic}?",
                "options": [
                    "Reading notes repeatedly",
                    "Working through practice problems",
                    "Watching videos only",
                    "Memorizing textbook definitions"
                ],
                "correct_answer": "Working through practice problems",
                "explanation": "Active problem-solving is proven to be the most effective learning method."
            }
        ]


# --- Mock Google Search Service ---
class GoogleSearchService:
    def __init__(self):
        # Initialize without real API key for demo purposes
        pass

    async def search_topics(self, topics: List[str]) -> str:
        """Return mock search results for demo purposes"""
        snippets = []
        for topic in topics:
            snippets.append(f"""
Topic: {topic}
Context: Mastering {topic} requires understanding fundamental principles and their applications. Key areas include:
- Core theoretical concepts and definitions
- Historical development and real-world applications
- Problem-solving techniques and best practices
- Common mistakes and how to avoid them
""")
        return "\n".join(snippets)


# --- Mock YouTube Service ---
class YouTubeService:
    def __init__(self):
        # Initialize without real API key for demo purposes
        pass

    async def search_videos(self, topic: str, subject: str) -> List[Dict[str, str]]:
        """Return mock YouTube videos for demo purposes"""
        return [
            {
                "title": f"{topic} - Complete Guide | {subject}",
                "url": f"https://www.youtube.com/results?search_query={topic}+{subject}+tutorial",
                "channel": f"Learn {subject}"
            },
            {
                "title": f"Master {topic} in {subject} - Full Tutorial",
                "url": f"https://www.youtube.com/results?search_query=master+{topic}+{subject}",
                "channel": f"{subject} Academy"
            },
            {
                "title": f"{topic} Explained Simply - Easy to Understand",
                "url": f"https://www.youtube.com/results?search_query={topic}+explained",
                "channel": "Educational Hub"
            }
        ]


# --- Instantiate services ---
gemini_service = GeminiService()
google_search_service = GoogleSearchService()
youtube_service = YouTubeService()
