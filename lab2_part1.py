# Name: Kriztophe Kian S. Balmes
# Section: CS 3A

from typing import Optional
from fastapi import FastAPI, Path, Query

app = FastAPI()

prices_db: list[float] = [15.50, 99.99, 45.00, 250.00, 12.00, 500.25, 75.10]

employee_db: dict[int, str] = {
    1001: "Alice Johnson",
    1002: "Bob Smith",
    1003: "Charlie Davis"
}

@app.get("/prices")
def get_filtered_prices(
    min_price: Optional[float] = Query(
        None,
        ge=0.0,
        title="Minimum Price",
        description="Filter prices greater than or equal to this value."
    ),
    max_price: Optional[float] = Query(
        None,
        le=1000.0,
        title="Maximum Price",
        description="Filter prices less than or equal to this value."
    )
):
    filtered = prices_db

    if min_price is not None:
        filtered = [price for price in filtered if price >= min_price]

    if max_price is not None:
        filtered = [price for price in filtered if price <= max_price]

    return {
        "filtered_prices": filtered,
        "count": len(filtered)
    }

@app.get("/employees/{emp_id}")
def get_employee(
    emp_id: int = Path(
        ...,
        ge=1000,
        lt=10000,
        title="Employee ID Key",
        description="4-digit internal employee code"
    )
):
    if emp_id in employee_db:
        return {
            "emp_id": emp_id,
            "name": employee_db[emp_id]
        }
    return {"error": "Employee record not found"}