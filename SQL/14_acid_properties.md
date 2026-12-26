# ACID Properties in DBMS

**ACID** is a set of four properties that ensures database transactions are processed reliably, accurately, and securely.

ACID stands for\:

- **A** - Atomicity
- **C** - Consistency
- **I** - Isolation
- **D** - Durability

These properties are particularly important when performing operations such as bank transfers, online payments, order processing, and inventory management.

## 1\. Atomicity

**Definition\:** A transaction must be completed entirely or not executed at all.

In simple words: **All operations succeed, or none of them succeed.**

**Real-life example: Bank Fund Transfer**

Suppose Rahul transfers ₹5,000 to Amit.

Two operations are required\:

1. Deduct ₹5,000 from Rahul's account.
2. Add ₹5,000 to Amit's account.

What if ₹5,000 is deducted from Rahul's account, but the system crashes before adding it to Amit's account?

Atomicity ensures that the entire transaction is rolled back.

```sql
START TRANSACTION;

UPDATE accounts
SET balance = balance - 5000
WHERE account_id = 101;

UPDATE accounts
SET balance = balance + 5000
WHERE account_id = 102;

COMMIT;
```

If an error occurs, execute\:

```sql
ROLLBACK;
```

**Key point\:** No partial transaction is allowed.

## 2\. Consistency

**Definition\:** A transaction must move the database from one valid state to another valid state while maintaining all defined constraints and business rules.

**Real-life example: Bank Account**

Suppose\:

- Rahul's balance = ₹10,000
- Amit's balance = ₹5,000

Rahul transfers ₹2,000 to Amit.

After the transaction\:

| Account | Before | After |
|--------|--------|--------|
| Rahul | ₹10,000 | ₹8,000 |
| Amit | ₹5,000 | ₹7,000 |
| Total | ₹15,000 | ₹15,000 |

The total money remains unchanged.

Consistency ensures that database constraints, such as `PRIMARY KEY`, `FOREIGN KEY`, `NOT NULL`, and `CHECK`, remain satisfied.

**Key point\:** Database rules must never be violated by a successful transaction.

## 3\. Isolation

**Definition\:** Multiple transactions executing simultaneously should not interfere with each other in a way that produces incorrect results.

**Real-life example: Movie Ticket Booking**

Suppose only one seat is available.

Two customers try to book the same seat simultaneously.

Without proper isolation\:

- Customer A sees the seat as available.
- Customer B also sees the seat as available.
- Both transactions attempt to book it.

This could result in double booking.

Isolation ensures that concurrent transactions behave correctly, using mechanisms such as locks and transaction isolation levels.

Common SQL isolation levels\:

1. READ UNCOMMITTED
2. READ COMMITTED
3. REPEATABLE READ
4. SERIALIZABLE

**Key point\:** Concurrent transactions should not produce inconsistent results.

## 4\. Durability

**Definition\:** Once a transaction is successfully committed, its changes must remain permanently stored, even if the system crashes or loses power.

**Real-life example: Online Payment**

Suppose you pay ₹2,000 for an online order.

The payment transaction is successfully committed.

Immediately afterward, the database server crashes.

When the server restarts, the payment record must still exist.

Databases use mechanisms such as transaction logs and recovery processes to provide durability.

**Key point\:** Committed data must not be lost.

---

## ACID Properties - Quick Comparison

| Property | Meaning | Real-life example |
|--------|--------|--------|
| Atomicity | All or nothing | Complete bank transfer |
| Consistency | Maintain database rules | Balance remains valid |
| Isolation | Transactions don't interfere incorrectly | No double booking |
| Durability | Committed data persists | Payment record survives crash |

## SQL Example: Implementing ACID Together

```sql
START TRANSACTION;

-- Deduct money from sender
UPDATE accounts
SET balance = balance - 2000
WHERE account_id = 101;

-- Add money to receiver
UPDATE accounts
SET balance = balance + 2000
WHERE account_id = 102;

-- Save transaction permanently
COMMIT;
```

In production applications, additional validation is necessary, such as checking account existence, sufficient balance, and affected row counts before committing.

**Important\:** ACID properties are provided by transactional database engines such as MySQL InnoDB.

