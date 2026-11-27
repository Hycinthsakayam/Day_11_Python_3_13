"""Practice loan pre-screening engine using Python control statements."""
from typing import TypedDict
class Applicant(TypedDict):
    name: str
    age: int
    monthly_income: float
    emi: float
    credit_score: int
    employment: str
    existing_loans: int
def evaluate(a: Applicant) -> tuple[str, float, str]:
    age: int=a["age"]; income: float=a["monthly_income"]; emi: float=a["emi"]; score: int=a["credit_score"]; employment: str=a["employment"].lower(); loans: int=a["existing_loans"]
    if age < 21 or age > 60: return ("Rejected: age outside 21-60",0.0,"N/A")
    if income <= 0: return ("Rejected: income must be positive",0.0,"N/A")
    if score < 300 or score > 900: return ("Rejected: score out of range",0.0,"N/A")
    if loans > 3: return ("Rejected: too many existing loans",0.0,"N/A")
    if employment not in ("salaried","self-employed"): return ("Rejected: employment type invalid",0.0,"N/A")
    if emi/income > .45: return ("Rejected: EMI ratio above 45%",0.0,"N/A")
    if score >= 750: band: str="Excellent"
    elif score >= 700: band="Good"
    elif score >= 650: band="Fair"
    else: band="Low"
    match band:
        case "Excellent": rate: float=8.5; product: str="Preferred"
        case "Good": rate=9.5; product="Standard"
        case "Fair": rate=11.0; product="Standard"
        case _: rate=13.0; product="Limited"
    if band=="Low": decision: str="Rejected: low score"
    elif employment=="self-employed" and band=="Fair": decision="Review required"
    else: decision="Eligible"
    return decision,rate,product
def main() -> None:
    applicants: list[Applicant]=[
    {"name":"Asha","age":29,"monthly_income":60000.0,"emi":12000.0,"credit_score":780,"employment":"salaried","existing_loans":1},
    {"name":"Bala","age":42,"monthly_income":45000.0,"emi":21000.0,"credit_score":720,"employment":"salaried","existing_loans":2},
    {"name":"Charan","age":24,"monthly_income":30000.0,"emi":6000.0,"credit_score":660,"employment":"self-employed","existing_loans":0},
    {"name":"Divya","age":19,"monthly_income":40000.0,"emi":5000.0,"credit_score":800,"employment":"salaried","existing_loans":0},
    {"name":"Eshan","age":35,"monthly_income":0.0,"emi":0.0,"credit_score":710,"employment":"salaried","existing_loans":0},
    {"name":"Farah","age":52,"monthly_income":80000.0,"emi":15000.0,"credit_score":620,"employment":"salaried","existing_loans":1},
    {"name":"Gokul","age":61,"monthly_income":70000.0,"emi":10000.0,"credit_score":760,"employment":"salaried","existing_loans":0},
    {"name":"Hari","age":31,"monthly_income":50000.0,"emi":20000.0,"credit_score":810,"employment":"contract","existing_loans":1},
    {"name":"Isha","age":28,"monthly_income":70000.0,"emi":10000.0,"credit_score":850,"employment":"salaried","existing_loans":4},
    {"name":"Jeeva","age":39,"monthly_income":55000.0,"emi":12000.0,"credit_score":740,"employment":"self-employed","existing_loans":1}]
    approved: int=0; limit: int=3
    print(f"{'Applicant':<10} {'Decision':<34} {'Rate':>6} {'Product':<12}"); print(f"{'-'*68}")
    for a in applicants:
        if a["age"]<0 or a["monthly_income"]<0 or a["emi"]<0:
            print(f"{a['name']:<10} {'Invalid record - skipped':<34} {'--':>6} {'--':<12}"); continue
        decision,rate,product=evaluate(a); print(f"{a['name']:<10} {decision:<34} {rate:>5.1f}% {product:<12}")
        if decision=="Eligible":
            approved+=1
            if approved>=limit: print(f"Daily approval limit ({limit}) reached."); break
    else: print(f"Batch completed: {len(applicants)} records were processed.")
if __name__=="__main__": main()
