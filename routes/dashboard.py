from fastapi import APIRouter, HTTPException
from database.metrics import get_metrics

router = APIRouter()

@router.get("/dashboard")
def dashboard(company: str, year: int):
    metrics = get_metrics(company, year)

    if metrics is None:
        raise HTTPException(
            status_code=404,
            detail="Financial metrics not found"
        )

    return metrics