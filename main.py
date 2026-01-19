from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import warnings
from datetime import datetime

# Suppress deprecation warnings from dependencies (uvicorn/websockets)
warnings.filterwarnings("ignore", category=DeprecationWarning, module="websockets")
warnings.filterwarnings("ignore", category=DeprecationWarning, module="uvicorn")

from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor, market_insights_agent
from task import (
    verification, 
    analyze_financial_document as analyze_financial_document_task,
    market_insights,
    investment_analysis, 
    risk_assessment
)

app = FastAPI(title="Financial Document Analyzer")


def save_agent_output(output_text: str, agent_name: str, query: str, file_id: str, filename: str = None) -> dict:
    """Save individual agent output to file and return file info"""
    os.makedirs("outputs", exist_ok=True)
    
    # Create filename
    if filename is None:
        filename_map = {
            'verification': 'verification_output.md',
            'financial_analysis': 'financial_analysis_output.md',
            'market_insights': 'market_insights_output.md',
            'investment_recommendations': 'investment_recommendations_output.md',
            'risk_assessment': 'risk_assessment_output.md'
        }
        filename = filename_map.get(agent_name, f'{agent_name}_output.md')
    
    output_path = os.path.join("outputs", filename)
    
    # Save text file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(f"## {agent_name.upper().replace('_', ' ')} OUTPUT\n")
        
        #f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"## Query: {query}\n")
        #f.write(f"File ID: {file_id}\n")
        
        f.write(output_text)
    
    return {
        "text": filename,
        "output": output_text
    }

def run_crew(query: str, file_path: str="data/sample.pdf", file_id: str=None):
    """Run the crew with all agents and tasks, saving individual outputs"""
    
    context = {
        'query': query,
        'file_path': file_path
    }
    
    # Create crew with all agents and tasks
    financial_crew = Crew(
        agents=[verifier, financial_analyst, market_insights_agent, investment_advisor, risk_assessor],
        tasks=[verification, analyze_financial_document_task, market_insights, investment_analysis, risk_assessment],
        process=Process.sequential,
        verbose=True,
    )
    
    # Execute crew
    result = financial_crew.kickoff(context)
    
    # Extract final output
    if hasattr(result, 'raw'):
        final_output = result.raw
    elif hasattr(result, 'output'):
        final_output = result.output
    else:
        final_output = str(result)
    
    # Extract individual task outputs from result
    individual_outputs = {}
    saved_files = {}
    
    # Map task objects to output names
    task_list = [verification, analyze_financial_document_task, market_insights, investment_analysis, risk_assessment]
    task_names = ['verification', 'financial_analysis', 'market_insights', 'investment_recommendations', 'risk_assessment']
    
    # Try to get outputs from tasks_output (usually a list)
    try:
        for idx, output in enumerate(result.tasks_output):
            if idx < len(task_names):
                individual_outputs[task_names[idx]] = str(output) if output else ""
    except:
        # If tasks_output doesn't work, try tasks_executed
        try:
            for idx, task in enumerate(result.tasks_executed):
                if idx < len(task_names):
                    try:
                        output = task.output if task.output else task.raw
                        individual_outputs[task_names[idx]] = str(output) if output else ""
                    except:
                        pass
        except:
            # If we can't get individual outputs, use the final combined output
            individual_outputs['combined'] = final_output
    
    # Save individual outputs to files
    for output_name, output_text in individual_outputs.items():
        if output_text:
            saved_files[output_name] = save_agent_output(
                str(output_text),
                output_name,
                query,
                file_id
            )
    
    return {
        'result': result,
        'individual_outputs': individual_outputs,
        'saved_files': saved_files
    }

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """Analyze financial document and provide comprehensive investment recommendations"""
    
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if query=="" or query is None:
            query = "Analyze this financial document for investment insights"
        
        # Process the financial document with all analysts
        crew_result = run_crew(
            query=query.strip(), 
            file_path=file_path,
            file_id=file_id
        )
        
        # Extract final result
        result = crew_result['result']
        individual_outputs = crew_result.get('individual_outputs', {})
        saved_files = crew_result.get('saved_files', {})
        
        # Get final output
        if hasattr(result, 'raw'):
            final_output = result.raw
        elif hasattr(result, 'output'):
            final_output = result.output
        else:
            final_output = str(result)
        
        # If we don't have individual outputs, try to extract from final output
        # This is a fallback - ideally individual outputs are captured during execution
        if not individual_outputs:
            # Use final output as combined result
            individual_outputs['combined'] = final_output
        
        # Create aggregated output file
        os.makedirs("outputs", exist_ok=True)
        complete_report_filename = "complete_report.md"
        complete_report_path = os.path.join("outputs", complete_report_filename)
        
        with open(complete_report_path, "w", encoding="utf-8") as f:
            f.write("## COMPLETE FINANCIAL ANALYSIS REPORT\n")
            #f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            #f.write(f"Original File: {file.filename}\n")
            f.write(f"## Query: {query}\n")
            #f.write(f"File ID: {file_id}\n")
            
            # Add each section
            sections = {
                'verification': '1. DOCUMENT VERIFICATION',
                'financial_analysis': '2. FINANCIAL ANALYSIS',
                'market_insights': '3. MARKET INSIGHTS',
                'investment_recommendations': '4. INVESTMENT RECOMMENDATIONS',
                'risk_assessment': '5. RISK ASSESSMENT'
            }
            
            for key, section_title in sections.items():
                if key in individual_outputs:
                    f.write(f"{section_title}\n")
                    f.write(str(individual_outputs[key]))
                    f.write("\n\n")
            
            # If we only have combined output
            if 'combined' in individual_outputs and len(individual_outputs) == 1:
                f.write("## COMPLETE ANALYSIS\n")
                f.write(str(individual_outputs['combined']))
        
        # Prepare response with all file information
        response_data = {
            "status": "success",
            "query": query,
            "analysis": final_output,
            "file_processed": file.filename,
            "output_files": {
                "complete_report": complete_report_filename,
                "individual_outputs": {}
            }
        }
        
        # Add individual output file paths
        for agent_name, file_info in saved_files.items():
            response_data["output_files"]["individual_outputs"][agent_name] = file_info.get("text")
        
        return response_data
        
    except Exception as e:
        import traceback
        error_details = f"Error processing financial document: {str(e)}\n{traceback.format_exc()}"
        raise HTTPException(status_code=500, detail=error_details)
    
    finally:
        # Clean up uploaded file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass  # Ignore cleanup errors

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)