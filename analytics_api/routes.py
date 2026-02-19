from fastapi import APIRouter, Body
from dal import *





router = APIRouter()

@router.get("/analytics/alerts-by-border-and-priority")
def alerts_by_border():
    