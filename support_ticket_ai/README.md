# AI Support Ticket Automation System

## Features

- Conversation to Ticket Conversion
- Customer Extraction
- Order Extraction
- Product Extraction
- Missing Field Detection
- Sentiment Analysis
- Severity Detection
- Intelligent Priority Calculation
- SLA Monitoring
- Escalation Engine
- Agent Routing
- Duplicate Detection
- Related Ticket Grouping
- Masked Handoff Summary
- Streamlit Dashboard

## Installation

```bash
git clone <repo>
cd support_ticket_ai
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Train

```bash
cd models
python train.py
```

## Dataset

dataset/tickets.csv

## Architecture

Conversation
→ Extraction

→ Classification

→ Sentiment

→ Severity

→ Priority

→ SLA

→ Routing

→ Ticket Generated

## Future Improvements

- BERT Fine Tuning
- LangChain Integration
- RAG Knowledge Base
- Vector Database
- Multi-Agent System
- Azure OpenAI Integration
- Real-time Ticket Routing