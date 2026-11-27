# Test inputs and expected decisions
| Applicant | Age | Income | EMI | Score | Employment | Loans | Expected |
|---|---:|---:|---:|---:|---|---:|---|
| Asha | 29 | 60000 | 12000 | 780 | salaried | 1 | Eligible |
| Bala | 42 | 45000 | 21000 | 720 | salaried | 2 | Rejected: EMI ratio |
| Charan | 24 | 30000 | 6000 | 660 | self-employed | 0 | Review required |
| Divya | 19 | 40000 | 5000 | 800 | salaried | 0 | Age rejection |
| Eshan | 35 | 0 | 0 | 710 | salaried | 0 | Income rejection |
| Farah | 52 | 80000 | 15000 | 620 | salaried | 1 | Low-score rejection |
| Gokul | 61 | 70000 | 10000 | 760 | salaried | 0 | Age rejection |
| Hari | 31 | 50000 | 20000 | 810 | contract | 1 | Employment rejection |
| Isha | 28 | 70000 | 10000 | 850 | salaried | 4 | Existing-loan rejection |
| Jeeva | 39 | 55000 | 12000 | 740 | self-employed | 1 | Eligible |
Invalid negative values are skipped. Zero income, negative age, and score outside 300–900 are also handled.