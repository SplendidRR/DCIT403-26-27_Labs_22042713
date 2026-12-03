import csv
from datetime import date, datetime
from pathlib import Path
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("pharmacy-stock")
DATA = Path(__file__).parent / "data" / "pharmacy_stock.csv"

def load():
    with open(DATA, newline="") as f:
        return list(csv.DictReader(f))

@mcp.tool()
def check_stock(item: str, strength: str = "") -> list[dict]:
    """Return stock rows whose item name contains item (and strength, if given)."""
    rows = [r for r in load() if item.lower() in r["item"].lower()]
    if strength:
        rows = [r for r in rows if strength.lower() in r["strength"].lower()]
    return rows

@mcp.tool()
def search_items(query: str) -> list[dict]:
    """Search items by name, form, or strength."""
    q = query.lower()
    return [r for r in load() if q in r["item"].lower() or q in r["form"].lower() or q in r["strength"].lower()]

@mcp.tool()
def list_expiring(days: int = 60) -> list[dict]:
    """Return items expiring within the next `days` days."""
    today = date.today()
    out = []
    for r in load():
        exp = datetime.strptime(r["expiry_date"], "%Y-%m-%d").date()
        delta = (exp - today).days
        if 0 <= delta <= days:
            r_copy = dict(r)
            r_copy["days_until_expiry"] = delta
            out.append(r_copy)
    return out

@mcp.tool()
def record_sale(item: str, strength: str, qty: int) -> str:
    """Record a sale and reduce the stock quantity. Refuses if qty is not positive or if there is not enough stock."""
    if qty <= 0:
        return "Error: Quantity must be positive."
        
    rows = load()
    updated = False
    current_qty = 0
    
    for r in rows:
        if item.lower() == r["item"].lower() and strength.lower() == r["strength"].lower():
            current_qty = int(r["quantity"])
            if current_qty < qty:
                return f"Error: Not enough stock. Only {current_qty} units available."
            
            r["quantity"] = str(current_qty - qty)
            updated = True
            break
            
    if not updated:
        return f"Error: Item '{item} {strength}' not found."
        
    # Save back to CSV
    with open(DATA, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "strength", "form", "quantity", "unit_price_ghs", "expiry_date"])
        writer.writeheader()
        writer.writerows(rows)
        
    return f"Successfully recorded sale of {qty} units of {item} {strength}. Remaining stock: {current_qty - qty}."

if __name__ == "__main__":
    mcp.run()
