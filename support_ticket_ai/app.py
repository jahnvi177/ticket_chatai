import streamlit as st

from services.extractor import TicketExtractor
from services.priority_engine import PriorityEngine
from services.handoff_generator import HandoffGenerator
from services.routing_engine import RoutingEngine
from services.sla_engine import SLAEngine

from model.ticket_classifier import predict as classify_ticket
from model.sentiment_model import predict as predict_sentiment
from model.severity_model import predict as predict_severity

st.set_page_config(
    page_title="Support Ticket AI"
)

st.title(
    "AI Support Ticket Agent"
)

conversation = st.text_area(
    "Enter Conversation"
)

if st.button(
    "Generate Ticket"
):

    extractor = TicketExtractor()

    ticket = extractor.extract(
        conversation
    )

    missing = extractor.check_missing(
        ticket
    )

    # AI Predictions

    category = classify_ticket(
        conversation
    )

    sentiment = predict_sentiment(
        conversation
    )

    severity = predict_severity(
        conversation
    )

    # Priority

    priority_engine = PriorityEngine()

    priority = priority_engine.calculate(
        severity=severity.lower(),
        sentiment=sentiment.lower(),
        waiting_hours=10,
        customer_impact=10
    )

    # Agent Routing

    router = RoutingEngine()

    assigned_to = router.get_agent(
        category
    )

    # SLA

    sla = SLAEngine()

    warning = sla.warning(
        6,
        8
    )

    breach = sla.breach(
        6,
        8
    )

    ticket["category"] = category
    ticket["sentiment"] = sentiment
    ticket["severity"] = severity
    ticket["priority"] = priority
    ticket["assigned_to"] = assigned_to

    st.subheader(
        "Structured Ticket"
    )

    st.json(ticket)

    st.subheader(
        "AI Predictions"
    )

    st.write(
        {
            "Category": category,
            "Sentiment": sentiment,
            "Severity": severity
        }
    )

    st.subheader(
        "Missing Fields"
    )

    st.write(missing)

    st.subheader(
        "SLA Status"
    )

    if warning:
        st.warning(
            "75% SLA Consumed"
        )

    if breach:
        st.error(
            "SLA Breached"
        )
    else:
        st.success(
            "SLA Within Limit"
        )

    handoff = HandoffGenerator()

    st.subheader(
        "Agent Handoff"
    )

    st.text(
        handoff.create(
            ticket
        )
    )