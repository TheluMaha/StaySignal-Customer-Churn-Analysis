CREATE DATABASE IF NOT EXISTS staysignal_db;
USE staysignal_db;


-- STEP 2: CREATE CUSTOMER TABLE

CREATE TABLE IF NOT EXISTS customers (
    CustomerID VARCHAR(10) PRIMARY KEY,
    Gender VARCHAR(10),
    Age INT,
    Tenure INT,
    MonthlyCharges DECIMAL(10,2),
    Contract VARCHAR(30),
    PaymentMethod VARCHAR(40),
    Churn VARCHAR(5)
);


-- STEP 3: INSERT CUSTOMER DATA

INSERT IGNORE INTO customers
(CustomerID, Gender, Age, Tenure, MonthlyCharges,
 Contract, PaymentMethod, Churn)
VALUES
('C001','Female',25,2,70,'Month-to-month','Electronic check','Yes'),
('C002','Male',32,24,55,'One year','Credit card','No'),
('C003','Female',45,5,85,'Month-to-month','Bank transfer','Yes'),
('C004','Male',28,36,45,'Two year','Credit card','No'),
('C005','Female',39,8,90,'Month-to-month','Electronic check','Yes'),
('C006','Male',52,48,60,'Two year','Bank transfer','No'),
('C007','Female',30,12,75,'One year','Credit card','No'),
('C008','Male',41,3,95,'Month-to-month','Electronic check','Yes'),
('C009','Female',35,30,50,'Two year','Bank transfer','No'),
('C010','Male',27,6,80,'Month-to-month','Electronic check','Yes');


-- STEP 4: VIEW ALL CUSTOMERS

SELECT * FROM customers;


-- STEP 5: TOTAL CUSTOMERS

SELECT COUNT(*) AS Total_Customers
FROM customers;


-- STEP 6: CHURNED CUSTOMERS

SELECT COUNT(*) AS Churned_Customers
FROM customers
WHERE Churn = 'Yes';


-- STEP 7: RETAINED CUSTOMERS

SELECT COUNT(*) AS Retained_Customers
FROM customers
WHERE Churn = 'No';


-- STEP 8: OVERALL CHURN AND RETENTION PERCENTAGE

SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END)
        AS Retained_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Percentage,
    ROUND(
        SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Retention_Percentage
FROM customers;


-- STEP 9: CHURN BY CONTRACT TYPE

SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*), 2
    ) AS Churn_Percentage
FROM customers
GROUP BY Contract
ORDER BY Churn_Percentage DESC;


-- STEP 10: CHURN BY GENDER

SELECT
    Gender,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers
FROM customers
GROUP BY Gender;


-- STEP 11: CHURN BY AGE GROUP

SELECT
    CASE
        WHEN Age <= 25 THEN '18-25'
        WHEN Age <= 35 THEN '26-35'
        WHEN Age <= 45 THEN '36-45'
        WHEN Age <= 55 THEN '46-55'
        ELSE '56+'
    END AS Age_Group,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers
FROM customers
GROUP BY Age_Group
ORDER BY Age_Group;


-- STEP 12: CHURN BY TENURE

SELECT
    CASE
        WHEN Tenure <= 6 THEN '0-6 Months'
        WHEN Tenure <= 12 THEN '7-12 Months'
        WHEN Tenure <= 24 THEN '13-24 Months'
        ELSE '25+ Months'
    END AS Tenure_Group,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END)
        AS Churned_Customers
FROM customers
GROUP BY Tenure_Group;


-- STEP 13: AVERAGE MONTHLY CHARGES

SELECT
    ROUND(AVG(MonthlyCharges), 2)
        AS Average_Monthly_Charges
FROM customers;


-- STEP 14: HIGH-RISK CUSTOMERS

SELECT *
FROM customers
WHERE Churn = 'Yes'
ORDER BY MonthlyCharges DESC;


-- STEP 15: CUSTOMER RETENTION SUMMARY

SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'No' THEN 1 ELSE 0 END)
        AS Retained_Customers
FROM customers
GROUP BY Contract;


