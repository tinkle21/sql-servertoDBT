CREATE PROCEDURE GetEmployeeSales
    @StartDate DATE,
    @EndDate DATE
AS
BEGIN
    -- Temporary table to store sales per employee
    IF OBJECT_ID('tempdb..#EmployeeSales') IS NOT NULL
        DROP TABLE #EmployeeSales;

    CREATE TABLE #EmployeeSales (
        EmployeeID INT,
        EmployeeName NVARCHAR(100),
        TotalSales DECIMAL(18,2)
    );

    -- Insert total sales per employee
    INSERT INTO #EmployeeSales (EmployeeID, EmployeeName, TotalSales)
    SELECT 
        e.EmployeeID,
        e.FirstName + ' ' + e.LastName AS EmployeeName,
        SUM(s.Amount) AS TotalSales
    FROM Employees e
    JOIN Sales s ON e.EmployeeID = s.EmployeeID
    WHERE s.SaleDate BETWEEN @StartDate AND @EndDate
    GROUP BY e.EmployeeID, e.FirstName, e.LastName;

    -- Return the results
    SELECT * FROM #EmployeeSales;
END
