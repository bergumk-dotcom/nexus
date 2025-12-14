from fastapi import APIRouter, HTTPException, Query, Response
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import uuid
import random

router = APIRouter()

# --- Models ---

class ReportFilters(BaseModel):
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    partner_ids: Optional[List[str]] = None
    risk_categories: Optional[List[str]] = None
    investment_stages: Optional[List[str]] = None
    include_charts: Optional[bool] = None
    include_raw_data: Optional[bool] = None

class GenerateReportRequest(BaseModel):
    type: str
    format: str
    filters: Optional[ReportFilters] = None
    email_when_ready: Optional[bool] = False

class Report(BaseModel):
    id: str
    type: str
    format: str
    status: str
    title: str
    description: Optional[str] = None
    filters: Dict[str, Any] = {}
    file_url: Optional[str] = None
    file_size: Optional[int] = None
    created_by: str
    created_at: str
    completed_at: Optional[str] = None
    error_message: Optional[str] = None

class ReportListResponse(BaseModel):
    reports: List[Report]
    total: int
    page: int
    page_size: int

class GenerateReportResponse(BaseModel):
    report_id: str
    status: str
    message: str
    estimated_completion: Optional[str] = None

class ReportTemplate(BaseModel):
    type: str
    name: str
    description: str
    available_formats: List[str]
    available_filters: List[str]
    estimated_time: str

# --- Mock Data Store ---
# In a real app, this would be in the DB
mock_reports = []

def generate_mock_reports():
    if mock_reports:
        return
    
    types = ['risk_analysis', 'partner_performance', 'investment_opportunities', 'executive_summary']
    statuses = ['completed', 'processing', 'failed', 'pending']
    
    for i in range(15):
        r_type = random.choice(types)
        status = random.choice(statuses)
        created_at = datetime.utcnow() - timedelta(days=random.randint(0, 30))
        
        report = Report(
            id=str(uuid.uuid4()),
            type=r_type,
            format='pdf',
            status=status,
            title=f"{r_type.replace('_', ' ').title()} - {created_at.strftime('%Y-%m-%d')}",
            description=f"Automated {r_type.replace('_', ' ')} report generation",
            filters={},
            created_by="admin@example.com",
            created_at=created_at.isoformat(),
            completed_at=(created_at + timedelta(minutes=2)).isoformat() if status == 'completed' else None,
            file_size=1024 * random.randint(500, 5000) if status == 'completed' else None
        )
        mock_reports.append(report)

generate_mock_reports()

# --- Endpoints ---

@router.get("/reports", response_model=ReportListResponse)
async def get_reports(
    type: Optional[str] = None,
    status: Optional[str] = None,
    page: int = 1,
    page_size: int = 10
):
    """
    Get list of reports with filtering and pagination.
    """
    filtered = mock_reports
    
    if type:
        filtered = [r for r in filtered if r.type == type]
    if status:
        filtered = [r for r in filtered if r.status == status]
        
    # Sort by created_at desc
    filtered.sort(key=lambda x: x.created_at, reverse=True)
    
    total = len(filtered)
    start = (page - 1) * page_size
    end = start + page_size
    
    return ReportListResponse(
        reports=filtered[start:end],
        total=total,
        page=page,
        page_size=page_size
    )

@router.get("/reports/templates", response_model=List[ReportTemplate])
async def get_report_templates():
    """
    Get available report templates.
    """
    return [
        ReportTemplate(
            type="risk_analysis",
            name="Risk Analysis Report",
            description="Detailed breakdown of identified risks across all partners and categories.",
            available_formats=["pdf", "csv", "excel"],
            available_filters=["partner_ids", "risk_categories", "date_range"],
            estimated_time="2-5 minutes"
        ),
        ReportTemplate(
            type="partner_performance",
            name="Partner Performance Summary",
            description="Performance metrics, alignment scores, and sentiment analysis for partners.",
            available_formats=["pdf", "excel"],
            available_filters=["partner_ids", "date_range"],
            estimated_time="1-3 minutes"
        ),
        ReportTemplate(
            type="investment_opportunities",
            name="Investment Pipeline",
            description="Current investment opportunities, funnel status, and projected ROI.",
            available_formats=["pdf", "excel"],
            available_filters=["investment_stages", "min_roi"],
            estimated_time="1 minute"
        ),
        ReportTemplate(
            type="executive_summary",
            name="Executive Summary",
            description="High-level overview of all key metrics suitable for leadership review.",
            available_formats=["pdf"],
            available_filters=["date_range"],
            estimated_time="3-5 minutes"
        )
    ]

@router.post("/reports/generate", response_model=GenerateReportResponse)
async def generate_report(request: GenerateReportRequest):
    """
    Generate a new report.
    """
    report_id = str(uuid.uuid4())
    now = datetime.utcnow()
    
    new_report = Report(
        id=report_id,
        type=request.type,
        format=request.format,
        status="processing",
        title=f"{request.type.replace('_', ' ').title()} - {now.strftime('%Y-%m-%d')}",
        filters=request.filters.model_dump() if request.filters else {},
        created_by="admin@example.com", # In real app, get from auth context
        created_at=now.isoformat()
    )
    
    mock_reports.insert(0, new_report)
    
    return GenerateReportResponse(
        report_id=report_id,
        status="processing",
        message="Report generation started",
        estimated_completion="2 minutes"
    )

@router.get("/reports/{report_id}", response_model=Report)
async def get_report(report_id: str):
    """
    Get specific report by ID.
    """
    report = next((r for r in mock_reports if r.id == report_id), None)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
    return report

@router.get("/reports/{report_id}/status", response_model=Report)
async def check_report_status(report_id: str):
    """
    Check report status.
    """
    # For mock purposes, if it's 'processing', maybe flip it to 'completed' randomly
    report = next((r for r in mock_reports if r.id == report_id), None)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
        
    if report.status == 'processing':
        # 50% chance to complete
        if random.random() > 0.5:
            report.status = 'completed'
            report.completed_at = datetime.utcnow().isoformat()
            report.file_size = 1024 * 1024 # 1MB
            
    return report

@router.get("/reports/{report_id}/download")
async def download_report(report_id: str):
    """
    Download a completed report.
    """
    report = next((r for r in mock_reports if r.id == report_id), None)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
        
    if report.status != 'completed':
        raise HTTPException(status_code=400, detail="Report is not ready for download")
    
    # Return dummy content
    content = f"Mock Report Content for {report.title}\nID: {report.id}\nType: {report.type}\nGenerated: {report.completed_at}"
    
    headers = {
        'Content-Disposition': f'attachment; filename="report_{report_id}.{report.format}"'
    }
    
    media_type = "text/plain"
    if report.format == 'pdf':
        media_type = "application/pdf"
    elif report.format == 'csv':
        media_type = "text/csv"
        
    return Response(content=content, media_type=media_type, headers=headers)

@router.delete("/reports/{report_id}")
async def delete_report(report_id: str):
    """
    Delete a report.
    """
    global mock_reports
    report = next((r for r in mock_reports if r.id == report_id), None)
    if not report:
        raise HTTPException(status_code=404, detail="Report not found")
        
    mock_reports = [r for r in mock_reports if r.id != report_id]
    return {"status": "success", "message": "Report deleted"}
