```sql
WITH EmployeeSales AS (
    SELECT 
        e.EmployeeID,
        e.FirstName || ' ' || e.LastName AS EmployeeName,
        SUM(s.Amount) AS TotalSales
    FROM {{ ref('Employees') }} e
    JOIN {{ ref('Sales') }} s ON e.EmployeeID = s.EmployeeID
    WHERE s.SaleDate BETWEEN {{ var('start_date') }} AND {{ var('end_date') }}
    GROUP BY e.EmployeeID, e.FirstName, e.LastName
)

SELECT * FROM EmployeeSales;
```