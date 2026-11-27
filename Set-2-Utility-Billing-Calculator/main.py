"""Slab-based electricity bill practice calculator."""
from typing import Literal
Category=Literal["domestic","commercial","industrial"]
FIXED: dict[str,float]={"domestic":50.0,"commercial":150.0,"industrial":500.0}
def energy(units: float) -> float:
    if units<0: raise ValueError("Units cannot be negative.")
    if units<=100: return units*2.5
    elif units<=200: return 250+(units-100)*4.0
    elif units<=400: return 650+(units-200)*6.0
    else: return 1850+(units-400)*8.0
def bill(units: float,category: str,late: bool,online: bool)->tuple[float,float,float,float]:
    match category.lower():
        case "domestic": fixed: float=FIXED["domestic"]
        case "commercial": fixed=FIXED["commercial"]
        case "industrial": fixed=FIXED["industrial"]
        case _: raise ValueError("Unknown consumer category.")
    base: float=energy(units)+fixed
    surcharge: float=base*.05 if late else 0.0
    rebate: float=base*.02 if online else 0.0
    # Parentheses clarify: apply the surcharge before subtracting the rebate.
    total: float=(base+surcharge)-rebate
    return base,surcharge,rebate,total
def collect_readings()->None:
    while True:
        entry: str=input("Enter units (or q to quit): ").strip()
        if entry.lower()=="q": break
        try:
            units: float=float(entry)
            if units<0: print(f"Invalid reading: negative units."); continue
            print(f"Energy charge for {units:.2f} units: ₹{energy(units):.2f}")
        except ValueError: print(f"Invalid reading. Enter a number or q.")
def main()->None:
    readings: list[float]=[95,110,150,190,205,250,320,390,405,450,180,120]; category: str="domestic"
    print(f"{'Month':<10}{'Units':>8}{'Bill':>12}")
    for month,units in enumerate(readings,start=1):
        _,_,_,total=bill(units,category,False,True); print(f"{month:<10}{units:>8.0f}{total:>12.2f}")
    print(f"\nDetailed example - 401 units:")
    base,surcharge,rebate,total=bill(401,category,True,True)
    print(f"{'Energy + fixed:':<24} ₹{base:>10.2f}"); print(f"{'Late surcharge:':<24} ₹{surcharge:>10.2f}"); print(f"{'Online rebate:':<24} ₹{rebate:>10.2f}"); print(f"{'Total payable:':<24} ₹{total:>10.2f}")
if __name__=="__main__": main()
