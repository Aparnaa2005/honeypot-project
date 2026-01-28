from fastapi import FastAPI, Header, HTTPException

from app.core.config import settings
from app.schemas import HoneypotRequest, HoneypotResponse, EngagementMetrics, ExtractedIntelligence
from app.services.detection import detect_scam
from app.services.engagement import generate_agent_message
from app.services.intelligence import extract_intelligence
from app.services.callback import send_callback
from app.services.session import get_history, update_history

app = FastAPI(title="Agentic Honeypot API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/honeypot", response_model=HoneypotResponse)
def honeypot(request: HoneypotRequest, x_api_key: str = Header(None)):
    if x_api_key != settings.api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")

    indicators, score = detect_scam(request.message.text)
    scam_detected = score >= 3

    stored_history = get_history(request.sessionId)
    incoming_history = request.conversationHistory or []

    # Prefer explicit conversationHistory when provided
    history = incoming_history if incoming_history else stored_history

    # Append latest message if not already present
    if not history or history[-1] != request.message:
        history = [*history, request.message]

    update_history(request.sessionId, history)

    texts = [m.text for m in history]
    intel = extract_intelligence(texts)

    total_messages = len(texts)
    metrics = EngagementMetrics(engagementDurationSeconds=total_messages * 10, totalMessagesExchanged=total_messages)

    agent_notes = ""
    agent_message = None

    if scam_detected:
        agent_message = generate_agent_message(request.message.text)
        agent_notes = "Scam indicators detected; cautious clarification requested."

    response = HoneypotResponse(
        status="success",
        scamDetected=scam_detected,
        engagementMetrics=metrics,
        extractedIntelligence=ExtractedIntelligence(**intel),
        agentNotes=agent_notes or "No scam indicators found.",
        agentMessage=agent_message,
    )

    if scam_detected:
        callback_payload = {
            "sessionId": request.sessionId,
            "scamDetected": True,
            "totalMessagesExchanged": metrics.totalMessagesExchanged,
            "extractedIntelligence": intel,
            "agentNotes": response.agentNotes,
        }
        send_callback(callback_payload)

    return response
