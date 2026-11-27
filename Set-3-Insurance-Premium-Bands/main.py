"""Illustrative insurance premium classification exercise."""
from typing import TypedDict
class Applicant(TypedDict):
    name: str; age: int; height_m: float; weight_kg: float; smoker: bool; term_years: int
def assess(p: Applicant)->tuple[float,str,float,bool]:
    age: int=p["age"]; height: float=p["height_m"]; weight: float=p["weight_kg"]; smoker: bool=p["smoker"]; term: int=p["term_years"]
    if age<=0 or height<=0 or weight<=0: raise ValueError("Age, height and weight must be positive.")
    bmi: float=weight/(height*height)
    if bmi<18.5: band: str="Underweight"; loading: float=.05
    elif bmi<25: band="Normal"; loading=0.0
    elif bmi<30: band="Overweight"; loading=.10
    else: band="Obese"; loading=.20
    match age:
        case a if a<18: base: float=0.0
        case a if a<=30: base=800.0 if term<=10 else 1000.0
        case a if a<=45: base=1200.0 if term<=10 else 1500.0
        case a if a<=60: base=1800.0 if term<=10 else 2200.0
        case _: base=0.0
    eligible: bool=(18<=age<=60) and (5<=term<=30)
    premium: float=base*(1+loading)*(1+(.20 if smoker else 0.0)) if eligible else 0.0
    return bmi,band,premium,eligible
def main()->None:
    people: list[Applicant]=[
    {"name":"Anu","age":24,"height_m":1.62,"weight_kg":55,"smoker":False,"term_years":10},
    {"name":"Bharat","age":31,"height_m":1.75,"weight_kg":82,"smoker":True,"term_years":20},
    {"name":"Cathy","age":40,"height_m":1.60,"weight_kg":72,"smoker":False,"term_years":10},
    {"name":"Deepak","age":52,"height_m":1.70,"weight_kg":95,"smoker":True,"term_years":15},
    {"name":"Ezhil","age":29,"height_m":1.68,"weight_kg":60,"smoker":False,"term_years":5},
    {"name":"Fathima","age":63,"height_m":1.58,"weight_kg":70,"smoker":False,"term_years":10},
    {"name":"Giri","age":35,"height_m":1.80,"weight_kg":68,"smoker":False,"term_years":35},
    {"name":"Hema","age":45,"height_m":1.55,"weight_kg":88,"smoker":True,"term_years":20}]
    print(f"{'Name':<10}{'BMI':>8}{'BMI band':<15}{'Premium':>12}")
    for p in people:
        try: bmi,band,premium,eligible=assess(p)
        except ValueError as err: print(f"{p['name']:<10}Invalid: {err}"); break
        if not eligible: print(f"{p['name']:<10}{bmi:>8.2f}{band:<15}{'Ineligible':>12}"); break
        print(f"{p['name']:<10}{bmi:>8.2f}{band:<15}₹{premium:>10.2f}")
    else: print(f"Batch validation completed: all {len(people)} applicants processed.")
def conversion_demo()->None:
    samples: list[str]=["42","","abc"]
    for value in samples:
        try: number: int=int(value); print(f"Converted '{value}' to {number}.")
        except ValueError: print(f"ValueError: '{value}' cannot be converted to int.")
if __name__=="__main__": main(); conversion_demo()
