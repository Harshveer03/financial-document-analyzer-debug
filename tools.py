## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader
from crewai.tools import tool

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
@tool("read_financial_document")
def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Tool to read data from a pdf file from a path

        Args:
            path (str, optional): Path of the pdf file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full Financial Document file
        """
    try:
        loader = PyPDFLoader(path)
        docs = loader.load()

        full_report = ""
        for doc in docs:
            # Clean and format the financial document data
            content = doc.page_content
            
            # Remove extra whitespaces and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")
                
            full_report += content + "\n"
            
        return full_report
    except Exception as e:
        return f"Error reading PDF file: {str(e)}"

## Creating FinancialDocumentTool class for compatibility
class FinancialDocumentTool:
    read_data_tool = read_data_tool

# Export the tool directly (the @tool decorator makes it a Tool object)
read_financial_document_tool = read_data_tool

## Creating Investment Analysis Tool
@tool("analyze_investment")
def analyze_investment_tool(financial_document_data: str) -> str:
    """Analyze financial document data and provide investment insights
    
    Args:
        financial_document_data (str): The financial document content to analyze
        
    Returns:
        str: Investment analysis and recommendations
    """
    # Clean up the data format - remove excessive double spaces
    processed_data = financial_document_data.replace("  ", " ")
    processed_data = processed_data.replace("   ", " ")
    
    # Basic investment analysis would be done here
    # In a real implementation, this would parse financial statements,
    # calculate ratios, and provide structured analysis
    return f"Investment Analysis:\n\nAnalyzed document with {len(processed_data)} characters.\n\n{processed_data[:500]}..."

## Creating Risk Assessment Tool
@tool("assess_risk")
def create_risk_assessment_tool(financial_document_data: str) -> str:
    """Assess risks from financial document data
        
    Args:
        financial_document_data (str): The financial document content to assess
        
    Returns:
        str: Risk assessment and mitigation recommendations
    """
    # Basic risk assessment would be done here
    # In a real implementation, this would analyze financial ratios,
    # identify red flags, and provide structured risk assessment
    return f"Risk Assessment:\n\nAnalyzed document for risk factors.\n\nDocument length: {len(financial_document_data)} characters."

## Creating InvestmentTool and RiskTool classes for compatibility
class InvestmentTool:
    analyze_investment_tool = analyze_investment_tool

class RiskTool:
    create_risk_assessment_tool = create_risk_assessment_tool