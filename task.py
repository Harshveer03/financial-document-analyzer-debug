## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor, market_insights_agent
from tools import search_tool, read_financial_document_tool

## Creating a task to help solve user's query
verification = Task(
    description=(
        "You must produce ONLY the final report.\n"
        "No explanations. No reasoning. No meta text. No repetition.\n\n"

        "Verify the financial document at '{file_path}'. User query: {query}\n\n"

        "Use read_financial_document tool to check for: income statement, balance sheet, cash flow statement. "
        "Identify document type (10-K, 10-Q, earnings release, etc.), assess completeness, quality, and limitations.\n\n"

        "FORMAT RULES (STRICT):\n"
        "- The first line MUST be exactly: ## Document Verification Report\n"
        "- Use plain markdown only\n"
        "- No code blocks\n"
        "- No extra text before or after the report\n"
        "- Each section must appear exactly once\n\n"

        "Required sections (use these exact headings once):\n"
        "- Document Type\n"
        "- Verification Status\n"
        "- Key Sections Present\n"
        "- Quality Assessment\n"
        "- Limitations\n"
        "- Recommendation"
    ),
    expected_output=(
        "A single markdown report starting with ## Document Verification Report. "
        "No duplication. No meta text. No reasoning. No extra lines. No second copy."
    ),
    agent=verifier,
    tools=[read_financial_document_tool],
    async_execution=False
)


analyze_financial_document = Task(
    description=(
        "You must output ONLY the final report.\n"
        "No thinking. No analysis commentary. No plan. No duplicate sections. No meta text.\n\n"

        "Analyze the financial document at '{file_path}' to answer: {query}\n\n"

        "Extract and analyze:\n"
        "- Revenue (segments, growth rates)\n"
        "- Profitability (margins, net income)\n"
        "- Balance sheet (assets, liabilities, equity, cash)\n"
        "- Cash flows (operating, free cash flow, capex)\n"
        "- Financial ratios (P/E, ROE, ROA, debt-to-equity, current ratio)\n"
        "- Operational metrics\n\n"

        "Analyze trends: YoY/QoQ changes, trajectory, strengths and deterioration.\n"
        "All claims must reference concrete numbers from the document.\n\n"

        "STRICT FORMAT RULES:\n"
        "- The first line MUST be exactly: ## Financial Analysis Report\n"
        "- Output ONCE only\n"
        "- No preface\n"
        "- No closing commentary\n"
        "- No code blocks\n"
        "- Plain markdown only\n"
        "- Word count: 800–1000 words\n\n"

        "Required sections (exact order, appear once only):\n"
        "1. Executive Summary\n"
        "2. Key Financial Metrics\n"
        "3. Trend Analysis\n"
        "4. Key Findings\n"
        "5. Strengths\n"
        "6. Risks & Concerns\n"
        "7. Conclusions\n"
        "8. Recommendations"
    ),
    expected_output=(
        "A single markdown report starting with ## Financial Analysis Report. "
        "800–1000 words. Each section appears exactly once. "
        "No reasoning, no duplication, no meta text, no extra content."
    ),
    agent=financial_analyst,
    tools=[read_financial_document_tool, search_tool],
    async_execution=False,
)


## Creating a market insights task
market_insights = Task(
    description=(
        "You must output ONLY the final report.\n"
        "No reasoning. No planning. No meta commentary. No duplication.\n\n"

        "Research EXTERNAL market conditions for the company/industry. User query: {query}\n\n"

        "Use search_tool to research:\n"
        "- Industry trends and outlook\n"
        "- Competitor performance and positioning\n"
        "- Economic indicators affecting the sector\n"
        "- Recent market news and events\n"
        "- Industry benchmarks\n"
        "- Market sentiment and analyst opinions\n"
        "- Regulatory changes\n\n"

        "STRICT SCOPE:\n"
        "- External research only\n"
        "- Do NOT analyze the uploaded financial document\n"
        "- Do NOT include company financial metrics\n\n"

        "STRICT FORMAT RULES:\n"
        "- First line MUST be: ## Market Insights Report\n"
        "- Plain markdown only\n"
        "- No code blocks\n"
        "- No extra text before or after\n"
        "- No repetition\n\n"

        "Required sections (exact headings, once only):\n"
        "- Executive Summary\n"
        "- Industry Trends and Outlook\n"
        "- Competitor Analysis\n"
        "- Economic Indicators\n"
        "- Recent Market News\n"
        "- Industry Benchmarks\n"
        "- Market Sentiment\n"
        "- Regulatory Landscape"
    ),
    expected_output=(
        "Single markdown report starting with ## Market Insights Report. "
        "No reasoning, no duplicate content, no meta text."
    ),
    agent=market_insights_agent,
    tools=[search_tool],
    async_execution=False,
)


## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "You must output ONLY the final report.\n"
        "No reasoning. No hidden analysis. No duplication. No meta commentary.\n\n"

        "Provide investment recommendations based on:\n"
        "- Financial analysis output\n"
        "- Market insights output\n"
        "- Document at {file_path} if needed\n\n"

        "Synthesize into a clear investment view. "
        "Provide Buy/Sell/Hold recommendation with justification. "
        "Discuss opportunities, risks, valuation considerations, and horizon.\n\n"

        "STRICT FORMAT RULES:\n"
        "- First line MUST be: ## Investment Analysis Report\n"
        "- Plain markdown only\n"
        "- No code blocks\n"
        "- No text before or after report\n"
        "- No repetition\n\n"

        "Required sections (exact headings, once only):\n"
        "- Executive Summary\n"
        "- Financial Health Assessment\n"
        "- Market Context Integration\n"
        "- Investment Thesis\n"
        "- Recommendations\n"
        "- Risk Factors\n"
        "- Valuation Insights\n"
        "- Conclusion and Disclaimer"
    ),
    expected_output=(
        "Single markdown report starting with ## Investment Analysis Report. "
        "No reasoning, no duplication, no meta text."
    ),
    agent=investment_advisor,
    tools=[read_financial_document_tool, search_tool],
    async_execution=False,
)


## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "You must output ONLY the final report.\n"
        "No reasoning. No process explanation. No planning. No duplication.\n\n"

        "Conduct comprehensive risk assessment using:\n"
        "- Financial analysis output\n"
        "- Market insights output\n"
        "- Investment analysis output\n"
        "- Document at {file_path} if needed\n\n"

        "Identify and assess risks across:\n"
        "- Financial\n"
        "- Operational\n"
        "- Market\n"
        "- Strategic\n"
        "- Regulatory\n\n"

        "Quantify severity and probability where possible. "
        "Provide mitigation strategies and brief stress scenarios.\n\n"

        "STRICT FORMAT RULES:\n"
        "- First line MUST be: ## Risk Assessment Report\n"
        "- Plain markdown only\n"
        "- No code blocks\n"
        "- No extra text before or after report\n"
        "- No repetition\n\n"

        "Required sections (exact headings, once only):\n"
        "- Executive Summary\n"
        "- Risk Identification by Category\n"
        "- Risk Quantification\n"
        "- Mitigation Strategies\n"
        "- Stress Scenarios\n"
        "- Compliance Notes\n"
        "- Overall Risk Profile"
    ),
    expected_output=(
        "Single markdown report starting with ## Risk Assessment Report. "
        "No reasoning, no process, no duplication, no meta text."
    ),
    agent=risk_assessor,
    tools=[read_financial_document_tool, search_tool],
    async_execution=False,
)
