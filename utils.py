import os
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables (e.g., GEMINI_API_KEY)
load_dotenv()

def get_system_decision(temperature, occupancy):
    """
    Core rule-based logic for HVAC/system control.
    """
    decision = "OFF"
    reason = "System is OFF."
    
    if occupancy == 0:
        decision = "OFF"
        reason = "Room is empty. Turning off system to save energy."
    else:
        if temperature > 26:
            decision = "COOLING ON"
            reason = "High temperature detected with occupancy. Cooling recommended."
        elif temperature < 18:
            decision = "HEATING ON"
            reason = "Low temperature detected. Heating recommended."
        else:
            decision = "FAN ONLY"
            reason = "Temperature is optimal. Circulating air to maintain comfort."
            
    return decision, reason

def get_ai_insight(temperature, occupancy, decision, reason):
    """
    Uses Gemini API to generate a user-friendly explanation of the system's decision.
    Includes a fallback "Mock AI" mode if no API key is provided.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    
    # Mock AI Responses for Hackathon evaluation without an API key
    if not api_key or api_key == "your_actual_api_key_here":
        if decision == "OFF":
            return "(Mock AI) I noticed the room is empty, so I've turned off the system to save energy. It's the smart thing to do!"
        elif decision == "COOLING ON":
            return f"(Mock AI) It's getting pretty warm at {temperature}°C and people are present! I've turned on the cooling to keep everyone comfortable."
        elif decision == "HEATING ON":
            return f"(Mock AI) Brrr, {temperature}°C is quite cold! I've activated the heating to ensure a cozy environment for the occupants."
        else:
            return "(Mock AI) The temperature is perfect right now. I'm just circulating the air to keep it fresh without using too much power."
        
    try:
        genai.configure(api_key=api_key)
        # Using the latest available flash model
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        prompt = f"""
        You are a smart IoT assistant helping an engineering student explain their HVAC system.
        Current status:
        - Temperature: {temperature}°C
        - Occupancy: {occupancy} people
        - System Decision: {decision}
        - Basic Reason: {reason}
        
        Provide a short (1-2 sentences), friendly, and easy-to-understand explanation of why this decision was made and how it optimizes energy or comfort. Don't be overly corporate, talk like a helpful smart home assistant.
        """
        
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"AI Insight generation failed: Make sure your API key is valid. Error: {str(e)}"
