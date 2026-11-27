# Edge cases
Eight sample applicants are included in main.py; batch stops at the first ineligible record.
| Case | Handling |
|---|---|
| Age below 18 or above 60 | Ineligible |
| Term below 5 or above 30 | Ineligible |
| Height/weight nonpositive | ValueError |
| BMI below 18.5 | Underweight 5% loading |
| BMI 18.5–24.99 | Normal |
| BMI 25–29.99 | Overweight 10% |
| BMI 30+ | Obese 20% |
| Smoker | 20% surcharge (practice assumption) |
| int('42') | Successful |
| int('') or int('abc') | ValueError caught |