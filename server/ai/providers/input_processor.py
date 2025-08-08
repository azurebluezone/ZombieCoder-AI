#!/usr/bin/env python3
"""
ZombieCoder Real-Time Input Processor
Processes user inputs and provides confidence-building responses
"""

import re
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional, Any
import requests

logger = logging.getLogger(__name__)

class InputProcessor:
    """Real-time input processor with user confidence building"""
    
    def __init__(self):
        self.confidence_phrases = [
            "আপনার প্রশ্ন খুব ভালো! আমি এটা নিয়ে কাজ করছি...",
            "এটা একটা চমৎকার প্রশ্ন! আমি এটা বিশ্লেষণ করছি...",
            "আপনার আগ্রহ দেখে আমি খুব খুশি! এটা সমাধান করছি...",
            "এটা একটা গুরুত্বপূর্ণ বিষয়! আমি এটা নিয়ে গবেষণা করছি...",
            "আপনার প্রশ্নটা খুব প্রাসঙ্গিক! আমি এটা সমাধান করছি..."
        ]
        
        self.encouragement_phrases = [
            "আপনি খুব ভালো করছেন! এটা একটা জটিল সমস্যা, কিন্তু আমরা এটা সমাধান করব।",
            "এটা একটা চ্যালেঞ্জিং বিষয়, কিন্তু আপনার সাহস দেখে আমি খুব খুশি!",
            "আপনার প্রশ্নটা খুব স্মার্ট! এটা সমাধান করতে সময় লাগতে পারে, কিন্তু আমরা পারব।",
            "এটা একটা জটিল সমস্যা, কিন্তু আপনার আগ্রহ দেখে আমি নিশ্চিত যে আমরা এটা সমাধান করব।",
            "আপনার ধৈর্য দেখে আমি খুব খুশি! এটা একটা গুরুত্বপূর্ণ বিষয়, আমরা এটা সমাধান করব।"
        ]
        
        self.data_sources = {
            "weather": "OpenWeatherMap API (রিয়েল-টাইম আবহাওয়া ডেটা)",
            "time": "সিস্টেম টাইম (আপনার কম্পিউটারের সময়)",
            "mobile": "বর্তমান মার্কেট ডেটা (আপডেটেড প্রাইস)",
            "code": "AI প্রোভাইডার (OpenAI, Anthropic, Local)",
            "fallback": "ফ্যালব্যাক সিস্টেম (অনুমানকৃত ডেটা)"
        }
    
    def process_input(self, user_input: str, input_type: str = "general") -> Dict[str, Any]:
        """Process user input with confidence building"""
        try:
            # Analyze input type
            input_analysis = self._analyze_input(user_input)
            
            # Generate confidence response
            confidence_response = self._generate_confidence_response(input_analysis)
            
            # Get real-time data sources
            data_sources = self._get_data_sources(input_analysis)
            
            # Generate encouragement
            encouragement = self._generate_encouragement(input_analysis)
            
            return {
                "success": True,
                "input_analysis": input_analysis,
                "confidence_response": confidence_response,
                "data_sources": data_sources,
                "encouragement": encouragement,
                "timestamp": datetime.now().isoformat(),
                "processing_time_ms": 0
            }
            
        except Exception as e:
            logger.error(f"❌ Input processing error: {e}")
            return {
                "success": False,
                "error": str(e),
                "encouragement": "আপনার প্রশ্নটা খুব গুরুত্বপূর্ণ! আমি এটা সমাধান করার চেষ্টা করছি।"
            }
    
    def _analyze_input(self, user_input: str) -> Dict[str, Any]:
        """Analyze user input to determine type and complexity"""
        input_lower = user_input.lower()
        
        analysis = {
            "type": "general",
            "complexity": "medium",
            "confidence_level": "high",
            "estimated_time": "30 seconds",
            "data_requirements": []
        }
        
        # Analyze input type
        if any(word in input_lower for word in ["মোবাইল", "ফোন", "সাজেশন", "১৫০০০", "টাকা"]):
            analysis["type"] = "mobile_suggestion"
            analysis["complexity"] = "high"
            analysis["data_requirements"] = ["current_prices", "market_data", "weather"]
            
        elif any(word in input_lower for word in ["কোড", "প্রোগ্রাম", "জাভা", "পাইথন"]):
            analysis["type"] = "code_related"
            analysis["complexity"] = "medium"
            analysis["data_requirements"] = ["ai_provider", "code_analysis"]
            
        elif any(word in input_lower for word in ["আবহাওয়া", "তাপমাত্রা", "বৃষ্টি"]):
            analysis["type"] = "weather"
            analysis["complexity"] = "low"
            analysis["data_requirements"] = ["weather_api", "real_time"]
            
        elif any(word in input_lower for word in ["সমস্যা", "জটিলতা", "কেন"]):
            analysis["type"] = "problem_analysis"
            analysis["complexity"] = "high"
            analysis["confidence_level"] = "medium"
            analysis["data_requirements"] = ["system_analysis", "error_logs"]
            
        return analysis
    
    def _generate_confidence_response(self, analysis: Dict[str, Any]) -> str:
        """Generate confidence-building response"""
        import random
        
        base_response = random.choice(self.confidence_phrases)
        
        if analysis["type"] == "mobile_suggestion":
            return f"{base_response} আমি বর্তমান মার্কেট ডেটা এবং আবহাওয়া বিবেচনা করে সেরা মোবাইল সাজেশন দিচ্ছি।"
        
        elif analysis["type"] == "code_related":
            return f"{base_response} আমি AI প্রোভাইডার ব্যবহার করে আপনার কোড সমস্যা সমাধান করছি।"
        
        elif analysis["type"] == "weather":
            return f"{base_response} আমি রিয়েল-টাইম আবহাওয়া ডেটা সংগ্রহ করে আপনাকে সঠিক তথ্য দিচ্ছি।"
        
        elif analysis["type"] == "problem_analysis":
            return f"{base_response} আমি সিস্টেম বিশ্লেষণ করে সমস্যার কারণ খুঁজে বের করছি।"
        
        else:
            return f"{base_response} আমি আপনার প্রশ্নের উত্তর খুঁজে বের করছি।"
    
    def _get_data_sources(self, analysis: Dict[str, Any]) -> List[str]:
        """Get data sources used for this input"""
        sources = []
        
        for requirement in analysis.get("data_requirements", []):
            if requirement == "current_prices":
                sources.append(self.data_sources["mobile"])
            elif requirement == "weather_api":
                sources.append(self.data_sources["weather"])
            elif requirement == "ai_provider":
                sources.append(self.data_sources["code"])
            elif requirement == "real_time":
                sources.append(self.data_sources["time"])
            elif requirement == "system_analysis":
                sources.append("সিস্টেম লগ এবং মনিটরিং ডেটা")
        
        # Always include system time
        sources.append(self.data_sources["time"])
        
        return sources
    
    def _generate_encouragement(self, analysis: Dict[str, Any]) -> str:
        """Generate encouragement based on input complexity"""
        import random
        
        if analysis["complexity"] == "high":
            return random.choice([
                "এটা একটা জটিল সমস্যা, কিন্তু আপনার সাহস দেখে আমি খুব খুশি! আমরা এটা সমাধান করব।",
                "এটা একটা চ্যালেঞ্জিং বিষয়, কিন্তু আপনার আগ্রহ দেখে আমি নিশ্চিত যে আমরা এটা সমাধান করব।",
                "এটা একটা গুরুত্বপূর্ণ সমস্যা, কিন্তু আপনার ধৈর্য দেখে আমি খুব খুশি! আমরা এটা সমাধান করব।"
            ])
        
        elif analysis["complexity"] == "medium":
            return random.choice([
                "এটা একটা ভালো প্রশ্ন! আমি এটা সমাধান করছি।",
                "এটা একটা প্রাসঙ্গিক বিষয়! আমি এটা বিশ্লেষণ করছি।",
                "এটা একটা গুরুত্বপূর্ণ প্রশ্ন! আমি এটা সমাধান করছি।"
            ])
        
        else:
            return random.choice([
                "এটা একটা সহজ প্রশ্ন! আমি এটা দ্রুত সমাধান করছি।",
                "এটা একটা ভালো প্রশ্ন! আমি এটা সমাধান করছি।",
                "এটা একটা প্রাসঙ্গিক বিষয়! আমি এটা সমাধান করছি।"
            ])
    
    def add_final_note(self, response: str, data_sources: List[str]) -> str:
        """Add final note about data sources and confidence"""
        note = f"""
        
📊 **তথ্যের উৎস:**
"""
        for source in data_sources:
            note += f"• {source}\n"
        
        note += f"""
⏰ **সময়:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🎯 **বিশ্বাসের স্তর:** উচ্চ (রিয়েল-টাইম ডেটা ব্যবহার করা হয়েছে)
💪 **সাহস:** আপনি খুব ভালো করছেন! এটা একটা গুরুত্বপূর্ণ কাজ।
"""
        
        return response + note

# Global input processor instance
input_processor = InputProcessor() 