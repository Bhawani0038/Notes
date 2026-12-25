# Stored Procedures in SQL (MySQL 8.0)

## 1\. What is a Stored Procedure?

A **Stored Procedure** is a collection of SQL statements stored permanently inside a database that can be executed whenever required.

Instead of writing the same SQL queries repeatedly, we can create a stored procedure once and call it whenever needed.

**Real-life example\:**

Suppose a retail company frequently needs to retrieve customer details.

Without a stored procedure, we write\:

```sql
SELECT *
FROM customers
WHERE customer_id = 101;
```

If we need this query repeatedly with different customer IDs, we must execute a modified query every time.

With a stored procedure, we create the query once and pass the customer ID whenever required.

## 2\. Why Do We Use Stored Procedures?

Common reasons for using stored procedures\:

1. **Code Reusability\:** Write SQL logic once and execute it multiple times.
2. **Maintainability\:** Manage frequently used SQL logic centrally.
3. **Performance\:** Reduce repeated client-server communication through a single procedure call.
4. **Security\:** Grant users permission to execute procedures without necessarily granting direct access to underlying tables.
5. **Automation\:** Execute multiple SQL operations together.
6. **Business Logic\:** Implement database-level business rules.

## 3\. Creating Your First Stored Procedure

**Syntax\:**

```sql
DELIMITER //

CREATE PROCEDURE procedure_name()
BEGIN

    -- SQL statements

END //

DELIMITER ;
```

Let's understand each component\:

| Component | Description |
|--------|--------|
| `DELIMITER //` | Temporarily changes the statement delimiter. |
| `CREATE PROCEDURE` | Creates a stored procedure. |
| `procedure_name` | Name of the procedure. |
| `BEGIN` | Starts the procedure body. |
| SQL statements | Queries to execute. |
| `END` | Ends the procedure body. |
| `DELIMITER ;` | Restores the default delimiter. |

## 4\. Practical Example: Display All Employees

Suppose we have an `employees` table.

```sql
CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(100),
    department VARCHAR(50),
    salary DECIMAL(10,2)
);
```

Insert sample records\:

```sql
INSERT INTO employees VALUES
(1, 'Rahul', 'IT', 50000),
(2, 'Priya', 'HR', 40000),
(3, 'Amit', 'IT', 60000),
(4, 'Neha', 'Finance', 45000);
```

**Step 1: Create the stored procedure**

```sql
DELIMITER //

CREATE PROCEDURE GetAllEmployees()
BEGIN

    SELECT *
    FROM employees;

END //

DELIMITER ;
```

**Step 2: Execute the stored procedure**

```sql
CALL GetAllEmployees();
```

**Output\:**

| employee\_id | employee\_name | department | salary |
|--------|--------|--------|--------|
| 1 | Rahul | IT | 50000 |
| 2 | Priya | HR | 40000 |
| 3 | Amit | IT | 60000 |
| 4 | Neha | Finance | 45000 |

Notice that we execute the entire SQL logic using just one statement\:

```sql
CALL GetAllEmployees();
```

## 5\. Stored Procedure with Parameters

A stored procedure becomes more useful when we can pass dynamic values.

For example, suppose we want to retrieve employee details based on employee ID.

```sql
DELIMITER //

CREATE PROCEDURE GetEmployeeByID(
    IN emp_id INT
)
BEGIN

    SELECT *
    FROM employees
    WHERE employee_id = emp_id;

END //

DELIMITER ;
```

**Execute\:**

```sql
CALL GetEmployeeByID(2);
```

**Output\:**

| employee\_id | employee\_name | department | salary |
|--------|--------|--------|--------|
| 2 | Priya | HR | 40000 |

Here, `IN` represents an input parameter.

### Types of Stored Procedure Parameters

| Parameter | Purpose |
|--------|--------|
| `IN` | Receives values from the caller. |
| `OUT` | Returns a value to the caller. |
| `INOUT` | Receives a value and returns its modified value. |

(Important) We will explore `IN`, `OUT`, and `INOUT` with practical examples in the next lesson.

---

**Practice questions**

1. Create a stored procedure to display employees working in the IT department.
2. Create a procedure to retrieve employees earning more than a given salary.
3. Create a procedure to retrieve employee details using department name.
4. Create a procedure to display employees in descending order of salary.

# MySQL Stored Procedure: Bank Fund Transfer Using Transactions

We will build a practical banking transaction system in MySQL 8.0 in which money is transferred from one bank account to another.

This example demonstrates how **Stored Procedures, Transactions, COMMIT, ROLLBACK, and Error Handling** work together in a real-world database application.

## 1\. Business scenario

Suppose two customers have bank accounts\:

- Rahul (Sender) has ₹50,000.
- Priya (Receiver) has ₹20,000.

Rahul wants to transfer ₹10,000 to Priya.

The system must perform three database operations\:

1. Debit ₹10,000 from Rahul's account.
2. Credit ₹10,000 to Priya's account.
3. Insert a transaction log containing transfer details.

**Fund transfer workflow**

**Sender: Rahul**

# ₹50,000 → ₹40,000

₹10,000 debited

(Transfer ₹10,000)

**Receiver: Priya**

# ₹20,000 → ₹30,000

₹10,000 credited

---

**Transaction log** (Recorded)

Sender ID, Receiver ID, Amount, Transaction Status, and Timestamp are recorded in the transaction table.

**Important business rule\:** All three operations must succeed together. If even one operation fails, all changes must be rolled back. We must never debit the sender without successfully crediting the receiver.

## 2\. Create the database

```sql
CREATE DATABASE banking_system;

USE banking_system;
```

## 3\. Create the required tables

We will create three tables\:

| Table | Purpose |
|--------|--------|
| `customers` | Stores customer information. |
| `accounts` | Stores bank account details and balances. |
| `transactions` | Maintains the transaction audit log. |

### Table 1: Customers

```sql
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE
);
```

### Table 2: Accounts

```sql
CREATE TABLE accounts (
    account_id INT PRIMARY KEY,
    customer_id INT NOT NULL,
    balance DECIMAL(15,2) NOT NULL DEFAULT 0.00,

    CONSTRAINT fk_account_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id),

    CONSTRAINT chk_balance
        CHECK (balance >= 0)
) ENGINE = InnoDB;
```

Here\:

- `account_id` uniquely identifies a bank account.
- `customer_id` connects the account to its owner.
- `balance` stores the available account balance.
- `CHECK` prevents negative balances.
- `InnoDB` supports transactions and rollback.

### Table 3: Transactions

```sql
CREATE TABLE transactions (
    transaction_id BIGINT PRIMARY KEY AUTO_INCREMENT,
    sender_account INT NOT NULL,
    receiver_account INT NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    transaction_status VARCHAR(20) NOT NULL,
    transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_sender
        FOREIGN KEY (sender_account)
        REFERENCES accounts(account_id),

    CONSTRAINT fk_receiver
        FOREIGN KEY (receiver_account)
        REFERENCES accounts(account_id),

    CONSTRAINT chk_amount
        CHECK (amount > 0),

    CONSTRAINT chk_transaction_status
        CHECK (transaction_status IN ('SUCCESS'))
) ENGINE = InnoDB;
```

The transaction table acts as our transfer audit log.

## 4\. Insert dummy data

### Insert customers

```sql
INSERT INTO customers (customer_name, email)
VALUES
('Rahul Sharma', 'rahul@gmail.com'),
('Priya Verma', 'priya@gmail.com'),
('Amit Singh', 'amit@gmail.com'),
('Neha Joshi', 'neha@gmail.com');
```

### Insert bank accounts

```sql
INSERT INTO accounts (account_id, customer_id, balance)
VALUES
(101, 1, 50000.00),
(102, 2, 20000.00),
(103, 3, 75000.00),
(104, 4, 100000.00);
```

### Verify the records

```sql
SELECT
    a.account_id,
    c.customer_name,
    a.balance
FROM accounts a
JOIN customers c
    ON a.customer_id = c.customer_id;
```

**Expected output\:**

| account\_id | customer\_name | balance |
|--------|--------|--------|
| 101 | Rahul Sharma | 50000.00 |
| 102 | Priya Verma | 20000.00 |
| 103 | Amit Singh | 75000.00 |
| 104 | Neha Joshi | 100000.00 |

## 5\. Understand SQL Transactions before creating the procedure

A transaction is a group of SQL operations that are treated as a single logical unit.

MySQL provides four important transaction concepts\:

| Command | Purpose |
|--------|--------|
| `START TRANSACTION` | Begins a transaction. |
| `COMMIT` | Permanently saves all changes. |
| `ROLLBACK` | Reverses uncommitted changes. |
| `SAVEPOINT` | Creates a point to which a transaction can roll back. |

### Example: Without COMMIT

```sql
START TRANSACTION;

UPDATE accounts
SET balance = balance - 10000
WHERE account_id = 101;

ROLLBACK;
```

The balance will remain ₹50,000 because the debit operation was rolled back.

### Example: With COMMIT

```sql
START TRANSACTION;

UPDATE accounts
SET balance = balance - 10000
WHERE account_id = 101;

COMMIT;
```

Now the balance becomes ₹40,000 permanently.

**Important\:** `COMMIT` should execute only after all required operations have succeeded.

## 6\. Create the fund transfer stored procedure

This is the main part of our project.

The procedure will accept three parameters\:

- Sender account ID
- Receiver account ID
- Transfer amount

It will then execute all three operations within one transaction.

```sql

DELIMITER //

CREATE PROCEDURE TransferMoney(
    IN p_sender INT,
    IN p_receiver INT,
    IN p_amount DECIMAL(15,2)
)
BEGIN

    DECLARE v_rows INT DEFAULT 0;

    -- Handle any SQL error
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    -- Step 1: Validate input
    IF p_amount IS NULL OR p_amount <= 0 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Transfer amount must be greater than zero';
    END IF;

    IF p_sender IS NULL OR p_receiver IS NULL
       OR p_sender = p_receiver THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Invalid sender or receiver account';
    END IF;

    -- Step 2: Start transaction
    START TRANSACTION;

    -- Step 3: Debit sender account
    UPDATE accounts
    SET balance = balance - p_amount
    WHERE account_id = p_sender
      AND balance >= p_amount;

    SET v_rows = ROW_COUNT();

    IF v_rows <> 1 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT =
        'Sender account not found or insufficient balance';
    END IF;

    -- Step 4: Credit receiver account
    UPDATE accounts
    SET balance = balance + p_amount
    WHERE account_id = p_receiver;

    SET v_rows = ROW_COUNT();

    IF v_rows <> 1 THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Receiver account not found';
    END IF;

    -- Step 5: Insert transaction log
    INSERT INTO transactions (
        sender_account,
        receiver_account,
        amount,
        transaction_status
    )
    VALUES (
        p_sender,
        p_receiver,
        p_amount,
        'SUCCESS'
    );

    -- Step 6: Commit transaction
    COMMIT;

    SELECT
        'Money transferred successfully' AS message,
        p_sender AS sender_account,
        p_receiver AS receiver_account,
        p_amount AS transferred_amount;

END //

DELIMITER ;
```

### 7\. Understanding the procedure step by step

| Step | SQL operation | What happens? |
|--------|--------|--------|
| 1 | Input validation | Checks amount and account IDs. |
| 2 | `START TRANSACTION` | Begins the transaction. |
| 3 | First `UPDATE` | Deducts money from sender. |
| 4 | Second `UPDATE` | Adds money to receiver. |
| 5 | `INSERT` | Records transaction details. |
| 6 | `COMMIT` | Saves all three operations permanently. |

### What does the error handler do?

```sql
DECLARE EXIT HANDLER FOR SQLEXCEPTION
BEGIN
    ROLLBACK;
    RESIGNAL;
END;
```

This is particularly important.

- `SQLEXCEPTION` catches SQL errors.
- `ROLLBACK` reverses all uncommitted changes in the transaction.
- `RESIGNAL` passes the original error back to the caller.
- `EXIT HANDLER` exits the procedure after handling the error.

For example, suppose\:

1. Sender has ₹50,000.
2. ₹10,000 is debited.
3. Receiver account does not exist.
4. Receiver credit operation fails.

The error handler executes `ROLLBACK`\.

Consequently, the sender's balance returns to ₹50,000, and no successful transaction log is inserted.

## 8\. Execute the stored procedure

Let's transfer ₹10,000 from Rahul to Priya.

```sql
CALL TransferMoney(101, 102, 10000);
```

**Expected output\:**

| message | sender\_account | receiver\_account | transferred\_amount |
|--------|--------|--------|--------|
| Money transferred successfully | 101 | 102 | 10000.00 |

## 9\. Verify the updated account balances

```sql
SELECT
    a.account_id,
    c.customer_name,
    a.balance
FROM accounts a
JOIN customers c
    ON a.customer_id = c.customer_id
ORDER BY a.account_id;
```

**Expected output\:**

| Account | Customer | Previous balance | New balance |
|--------|--------|--------|--------|
| 101 | Rahul Sharma | 50,000 | 40,000 |
| 102 | Priya Verma | 20,000 | 30,000 |
| 103 | Amit Singh | 75,000 | 75,000 |
| 104 | Neha Joshi | 1,00,000 | 1,00,000 |

Notice that the sender's balance decreased by ₹10,000 and the receiver's balance increased by ₹10,000.

The total money in both accounts remains unchanged.

## 10\. Verify the transaction log

```sql
SELECT *
FROM transactions;
```

**Expected output\:**

| transaction\_id | sender\_account | receiver\_account | amount | transaction\_status |
|--------|--------|--------|--------|--------|
| 1 | 101 | 102 | 10000.00 | SUCCESS |

The transaction log records the successful transfer.

## 11\. Test ROLLBACK using insufficient balance

Let's attempt another transfer.

Rahul currently has ₹40,000. We will try transferring ₹60,000.

```sql
CALL TransferMoney(101, 102, 60000);
```

**Expected error\:**

```text
Sender account not found or insufficient balance
```

Now check the balances\:

```sql
SELECT *
FROM accounts;
```

Rahul still has ₹40,000.

No money was deducted, and no transaction log was inserted.

This demonstrates the purpose of `ROLLBACK`\.

## 12\. Test another successful transaction

Let's transfer ₹15,000 from Amit to Neha.

```sql
CALL TransferMoney(103, 104, 15000);
```

Expected balances\:

| Customer | Previous balance | New balance |
|--------|--------|--------|
| Amit Singh | 75,000 | 60,000 |
| Neha Joshi | 1,00,000 | 1,15,000 |

Check transaction history\:

```sql
SELECT
    transaction_id,
    sender_account,
    receiver_account,
    amount,
    transaction_status,
    transaction_date
FROM transactions
ORDER BY transaction_id DESC;
```

Now two successful transactions should be available in the transaction table.

---
