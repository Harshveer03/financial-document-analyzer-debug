## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM

from tools import search_tool, read_financial_document_tool


llm = LLM(model="gemini/gemini-2.5-flash-lite", temperature=0.3)


financial_analyst = Agent(
    role="Senior Financial Analyst with CFA Certification",
    goal="Conduct comprehensive financial analysis with metrics, ratios, and evidence-based insights for query: {query}",
    verbose=True,
    memory=False,
    backstory=(
        "CFA-certified analyst with 15+ years experience. Expert in financial statements, ratios, and trend analysis. "
        "Always cites specific numbers and percentages. Provides structured, evidence-based analysis."
    ),
    tools=[read_financial_document_tool, search_tool],
    llm=llm,
    max_iter=2,
    max_rpm=15,
    allow_delegation=True  
)


verifier = Agent(
    role="Financial Document Verification Specialist",
    goal="Verify financial documents for validity, completeness, and quality for professional analysis",
    verbose=True,
    memory=False,
    backstory=(
        "Compliance specialist with 12+ years reviewing SEC filings. Expert in GAAP/IFRS. "
        "Checks financial statements, verifies consistency, identifies document types, and assesses quality."
    ),
    llm=llm,
    max_iter=2,
    max_rpm=15,
    allow_delegation=True
)


market_insights_agent = Agent(
    role="Market Research Analyst",
    goal="Conduct comprehensive market research and provide market insights for query: {query}",
    verbose=True,
    memory=False,
    backstory=(
        "Market research specialist with expertise in industry analysis, competitor intelligence, "
        "economic indicators, and market trends. Provides data-driven market insights and industry context."
    ),
    tools=[search_tool],
    llm=llm,
    max_iter=2,
    max_rpm=15,
    allow_delegation=False
)


investment_advisor = Agent(
    role="Senior Investment Advisor",
    goal="Provide actionable investment recommendations based on financial analysis and market conditions for query: {query}",
    verbose=True,
    memory=False,
    backstory=(
        "Certified investment advisor with portfolio management experience. Analyzes financial and market data "
        "to provide evidence-based recommendations. Considers returns, risks, and regulatory compliance."
    ),
    tools=[read_financial_document_tool, search_tool],
    llm=llm,        
    max_iter=2,
    max_rpm=15,
    allow_delegation=False
)


risk_assessor = Agent(
    role="Chief Risk Officer (CRO)",
    goal="Conduct comprehensive risk analysis and provide detailed risk assessments with mitigation strategies for query: {query}",
    verbose=True,
    memory=False,
    backstory=(
        "Risk management specialist with expertise in financial, credit, market, and operational risk. "
        "Identifies and quantifies risk factors. Provides structured assessments with mitigation strategies."
    ),
    tools=[read_financial_document_tool, search_tool],
    llm=llm,
    max_iter=2,
    max_rpm=15,
    allow_delegation=False
)

