# Financial Document Analyzer

A comprehensive AI-powered financial document analysis system that processes corporate reports, financial statements, and investment documents using CrewAI agents. The system provides automated document verification, financial analysis, market insights, investment recommendations, and risk assessment.

## 🚀 Features

- **Document Verification** - Validates financial documents for completeness and quality
- **Financial Analysis** - Comprehensive analysis of financial statements, ratios, and metrics
- **Market Insights** - External market research and industry analysis
- **Investment Recommendations** - Data-driven investment advice with Buy/Sell/Hold recommendations
- **Risk Assessment** - Detailed risk identification and mitigation strategies
- **RESTful API** - Easy-to-use FastAPI endpoint for document analysis
- **Multi-Agent Architecture** - Specialized AI agents working in sequence for thorough analysis

## 🛠️ Technology Stack

- **Framework**: FastAPI (Web API), CrewAI (Agent Orchestration)
- **LLM**: Google Gemini (via LiteLLM)
- **PDF Processing**: LangChain Community (PyPDFLoader)
- **Search**: SerperDev (Market research)
- **Server**: Uvicorn (ASGI server)
- **Python**: 3.13+

## 📋 Bugs Found and Fixed

This project originally contained 27+ intentionally placed bugs that have all been identified and resolved. Below is a comprehensive list of all bugs found and how they were fixed:

### Critical Bugs

#### 1. agents.py Issues

**Bug #1: Undefined `llm` Variable (Line 11)**
- **Problem**: `llm = llm` - Variable was used before being defined, causing `NameError`
- **Fix**: Properly initialized LLM: `llm = LLM(model="gemini/gemini-2.5-flash-lite", temperature=0.3)`
- **Impact**: All agents now have valid LLM instances

**Bug #2: Incorrect Parameter Name (Line 25)**
- **Problem**: `tool=[...]` should be `tools=` (plural)
- **Fix**: Changed to `tools=[read_financial_document_tool, search_tool]`
- **Impact**: Agents can now properly access their assigned tools

**Bug #3: Rate Limiting Too Restrictive (Line 27)**
- **Problem**: `max_rpm=1` was too restrictive, causing API rate limit errors
- **Fix**: Increased to `max_rpm=15` for all agents
- **Impact**: System can handle multiple requests without hitting rate limits

**Bug #4-6: Undefined `llm` in Multiple Agents (Lines 50, 67, 84)**
- **Problem**: Same undefined `llm` variable referenced in verifier, investment_advisor, and risk_assessor agents
- **Fix**: All agents now properly reference the defined `llm` instance from line 11
- **Impact**: All agents can process tasks successfully

#### 2. tools.py Issues

**Bug #7: Incorrect Import Statement (Line 13)**
- **Problem**: `from crewai_tools import tools` - Generic import doesn't work
- **Fix**: Changed to `from crewai_tools import SerperDevTool`
- **Impact**: Search tool now properly imported and functional

**Bug #8: Missing Tool Structure (Line 18)**
- **Problem**: `class FinancialDocumentTool()` - Missing proper CrewAI tool decorator
- **Fix**: Implemented `@tool("read_financial_document")` decorator on function
- **Impact**: Tool is now properly recognized by CrewAI framework

**Bug #9: Async Function Issue (Line 19)**
- **Problem**: `async def read_data_tool(...)` - Should not be async, missing tool decorator
- **Fix**: Removed `async` keyword and added `@tool()` decorator: `def read_data_tool(path: str = 'data/sample.pdf') -> str:`
- **Impact**: Tool executes synchronously and integrates properly with CrewAI

**Bug #10: Missing PDF Library Import (Line 29)**
- **Problem**: `docs = Pdf(file_path=path).load()` - `Pdf` class not imported
- **Fix**: Imported `PyPDFLoader` from `langchain_community.document_loaders` and used: `loader = PyPDFLoader(path)`
- **Impact**: PDF files can now be properly read and processed

**Bug #11-14: Investment and Risk Tools Issues (Lines 44, 45, 56, 57)**
- **Problem**: Missing `@tool()` decorators, incorrect async patterns
- **Fix**: Added proper `@tool()` decorators to all tool functions, removed async keywords
- **Impact**: All tools are now properly structured and functional

#### 3. main.py Issues

**Bug #15: Function Name Conflict (Line 12)**
- **Problem**: Function name `analyze_financial_document` conflicted with endpoint name on line 23
- **Fix**: Renamed imported task: `from task import analyze_financial_document as analyze_financial_document_task`
- **Impact**: No more naming conflicts, code executes correctly

**Bug #16: Missing Context Parameter (Line 17)**
- **Problem**: `financial_crew.kickoff({'query': query})` - Missing `file_path` parameter
- **Fix**: Added `file_path` to context: `context = {'query': query, 'file_path': file_path}`
- **Impact**: Agents can now access the uploaded file path

**Bug #17: Task Not Imported (Line 23)**
- **Problem**: Endpoint function name conflicted with task import
- **Fix**: Already resolved by Bug #15 fix - task imported with alias
- **Impact**: Code structure is now clean and conflict-free

#### 4. task.py Issues

**Bug #18: Unprofessional Task Description (Line 8)**
- **Problem**: Inappropriate and unprofessional task descriptions
- **Fix**: Rewrote all task descriptions to be professional, concise, and specific with clear output formatting rules
- **Impact**: Agents produce high-quality, structured outputs

**Bug #19-21: Unused Tasks (Lines 26, 42, 58)**
- **Problem**: `investment_analysis`, `risk_assessment`, and `verification` tasks defined but never used
- **Fix**: Integrated all tasks into crew in `main.py`: `tasks=[verification, analyze_financial_document_task, market_insights, investment_analysis, risk_assessment]`
- **Impact**: All defined tasks now execute in the analysis pipeline

### Logic and Design Issues

**Bug #22-25: Inappropriate Agent Backstories (agents.py Lines 16-24, 33-42, 49-60, 67-78)**
- **Problem**: Unprofessional agent backstories and goals
- **Fix**: Rewrote all agent backstories to be concise, professional, and role-appropriate
- **Impact**: Agents have clear, professional identities that guide better outputs

**Bug #26-30: Poor Task Descriptions (task.py various lines)**
- **Problem**: Unprofessional task descriptions and unclear expected outputs
- **Fix**: Completely rewrote all task descriptions with strict formatting rules, clear sections, and explicit forbidden items
- **Impact**: Consistent, professional output format from all agents

### Missing Dependencies

**Bug #31: Missing PDF Library (tools.py)**
- **Problem**: No PDF processing library imported
- **Fix**: Added `from langchain_community.document_loaders import PyPDFLoader`
- **Impact**: System can now read and process PDF documents

**Bug #32: Missing LLM Configuration (agents.py)**
- **Problem**: No LLM import or configuration
- **Fix**: Added `from crewai import Agent, LLM` and proper LLM initialization
- **Impact**: Agents can now communicate with LLM service

**Bug #33: Missing Error Handling (All files)**
- **Problem**: No proper error handling or logging
- **Fix**: Added try-except blocks in tools.py and main.py with proper error messages
- **Impact**: System gracefully handles errors and provides useful error messages

### Structural Issues

**Bug #34: Improper Tool Structure**
- **Problem**: Tools not properly structured as CrewAI tools
- **Fix**: All tools now use `@tool()` decorator with proper function signatures
- **Impact**: Tools integrate seamlessly with CrewAI agents

**Bug #35: Unused Tasks**
- **Problem**: Multiple tasks defined but not used in crew
- **Fix**: All tasks integrated into crew workflow (see Bug #19-21)
- **Impact**: Complete analysis pipeline with all features active

**Bug #36: Async/Sync Inconsistencies**
- **Problem**: Mixed async and sync patterns causing execution issues
- **Fix**: Standardized to sync functions with proper CrewAI patterns
- **Impact**: Consistent execution flow without async/sync conflicts

**Bug #37: File Path Handling**
- **Problem**: Missing proper file path handling
- **Fix**: Implemented proper path handling in context passing and file operations
- **Impact**: Files are correctly located and processed

## 📦 Installation & Setup

### Prerequisites

- Python 3.13 or higher
- Google API Key (for Gemini LLM)
- Serper API Key (for market research)

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd financial-document-analyzer-debug
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Environment Configuration

Create a `.env` file in the project root with the following variables:

```env
GOOGLE_API_KEY=your_google_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

**Getting API Keys:**
- **Google API Key**: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
- **Serper API Key**: Get from [Serper.dev](https://serper.dev/)

### Step 4: Create Required Directories

The application will create these automatically, but you can create them manually:

```bash
mkdir data
mkdir outputs
```

### Step 5: Run the Application

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

## 📖 Usage Instructions

### Accessing the API

Once the server is running, you can access:

- **API Documentation (Swagger UI)**: `http://localhost:8000/docs`
- **Alternative API Docs (ReDoc)**: `http://localhost:8000/redoc`
- **Health Check**: `http://localhost:8000/`

### Testing with Swagger UI

1. Open `http://localhost:8000/docs` in your browser
2. Click on the `/analyze` endpoint
3. Click "Try it out"
4. Upload a PDF file
5. (Optional) Enter a custom query
6. Click "Execute"
7. View the response with analysis results and output file paths

### Using cURL

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@data/TSLA-Q2-2025-Update.pdf" \
  -F "query=Analyze this financial document for investment insights"
```

### Using Python Requests

```python
import requests

url = "http://localhost:8000/analyze"
files = {"file": open("data/TSLA-Q2-2025-Update.pdf", "rb")}
data = {"query": "Analyze this financial document for investment insights"}

response = requests.post(url, files=files, data=data)
result = response.json()

print(result)
```

### Sample Document

A sample Tesla Q2 2025 financial document is included in `data/TSLA-Q2-2025-Update.pdf`. You can use this for testing.

## 📡 API Documentation

### Base URL

```
http://localhost:8000
```

### Endpoints

#### 1. Health Check

**GET /** 

Check if the API is running.

**Response:**
```json
{
  "message": "Financial Document Analyzer API is running"
}
```

#### 2. Analyze Financial Document

**POST /analyze**

Upload a financial document (PDF) for comprehensive analysis.

**Request:**
- **Content-Type**: `multipart/form-data`
- **Parameters**:
  - `file` (required): PDF file to analyze
  - `query` (optional): Custom analysis query (default: "Analyze this financial document for investment insights")

**Response:**

Success (200 OK):
```json
{
  "status": "success",
  "query": "Analyze this financial document for investment insights",
  "analysis": "<combined analysis text>",
  "file_processed": "document.pdf",
  "output_files": {
    "complete_report": "complete_report.md",
    "individual_outputs": {
      "verification": "verification_output.md",
      "financial_analysis": "financial_analysis_output.md",
      "market_insights": "market_insights_output.md",
      "investment_recommendations": "investment_recommendations_output.md",
      "risk_assessment": "risk_assessment_output.md"
    }
  }
}
```

Error (500 Internal Server Error):
```json
{
  "detail": "Error processing financial document: <error message>\n<traceback>"
}
```

**Example Request (cURL):**
```bash
curl -X POST "http://localhost:8000/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@path/to/document.pdf" \
  -F "query=Provide investment recommendations"
```

**Example Request (Python):**
```python
import requests

with open("document.pdf", "rb") as f:
    files = {"file": f}
    data = {"query": "Analyze this financial document"}
    response = requests.post(
        "http://localhost:8000/analyze",
        files=files,
        data=data
    )
    print(response.json())
```

### Error Handling

The API returns appropriate HTTP status codes:

- **200 OK**: Successful analysis
- **500 Internal Server Error**: Server error during processing
- **422 Unprocessable Entity**: Invalid request format

Error responses include detailed error messages and stack traces for debugging.

## 📁 Project Structure

```
financial-document-analyzer-debug/
├── agents.py              # AI agent definitions (5 agents)
├── tools.py               # Custom tools (PDF reader, search)
├── task.py                # Task definitions for agents
├── main.py                # FastAPI application and endpoints
├── requirements.txt       # Python dependencies
├── README.md              # This file
├── bugs.md                # Original bug list (for reference)
├── .env                   # Environment variables (create this)
├── .gitignore            # Git ignore rules
├── data/                  # Uploaded PDF files (auto-created)
│   └── TSLA-Q2-2025-Update.pdf  # Sample document
└── outputs/              # Analysis output files (auto-created)
    ├── verification_output.md
    ├── financial_analysis_output.md
    ├── market_insights_output.md
    ├── investment_recommendations_output.md
    ├── risk_assessment_output.md
    └── complete_report.md
```

## 📄 Output Files

The system generates markdown files in the `outputs/` directory:

### Individual Agent Outputs

1. **verification_output.md** - Document verification report
   - Document type identification
   - Completeness check
   - Quality assessment

2. **financial_analysis_output.md** - Comprehensive financial analysis
   - Key financial metrics
   - Trend analysis
   - Strengths and concerns
   - Recommendations

3. **market_insights_output.md** - External market research
   - Industry trends
   - Competitor analysis
   - Economic indicators
   - Regulatory landscape

4. **investment_recommendations_output.md** - Investment analysis
   - Buy/Sell/Hold recommendations
   - Investment thesis
   - Risk factors
   - Valuation insights

5. **risk_assessment_output.md** - Risk analysis
   - Risk identification by category
   - Risk quantification
   - Mitigation strategies
   - Stress scenarios

### Complete Report

**complete_report.md** - Aggregated report containing all sections above in a single document.

## 🔧 Troubleshooting

### Common Issues

**Issue: ModuleNotFoundError when running**
- **Solution**: Ensure all dependencies are installed: `pip install -r requirements.txt`

**Issue: API key errors**
- **Solution**: Verify your `.env` file exists and contains valid `GOOGLE_API_KEY` and `SERPER_API_KEY`

**Issue: Rate limit errors from Gemini API**
- **Solution**: 
  - Check your Google API quota
  - The system uses `max_rpm=15` to prevent rate limiting
  - Consider upgrading your Google API tier if needed

**Issue: PDF reading errors**
- **Solution**: 
  - Ensure PDF is not corrupted
  - Check file permissions
  - Verify PDF is not password-protected

**Issue: Port already in use**
- **Solution**: Change the port in `main.py` or kill the process using port 8000

**Issue: Output files not generated**
- **Solution**: 
  - Check `outputs/` directory exists and is writable
  - Review error logs in the API response
  - Verify all agents completed successfully

### Getting Help

If you encounter issues:
1. Check the error message in the API response
2. Review the logs in the terminal where the server is running
3. Verify all prerequisites are met (API keys, dependencies)
4. Ensure Python version is 3.13+

## 🎯 Expected Features

✅ Upload financial documents (PDF format)  
✅ AI-powered financial analysis  
✅ Investment recommendations  
✅ Risk assessment  
✅ Market insights  
✅ Document verification  
✅ RESTful API with comprehensive documentation  

## 📝 Notes

- The system processes documents using multiple AI agents working in sequence
- Each analysis may take 1-3 minutes depending on document complexity
- Uploaded files are automatically cleaned up after processing
- All outputs are saved as markdown files for easy reading and sharing
- The system uses Google Gemini LLM via LiteLLM for AI processing

## 📄 License

This project is part of a debugging assignment and is provided for educational purposes.

---

**Built using CrewAI, FastAPI, and Google Gemini**
