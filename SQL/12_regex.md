# Create MySQL Regex Table

**User:** Anonymous  
**Created:** 12/25/2026 10:14:19  
**Updated:** 12/25/2026 10:21:37  
**Exported:** 12/25/2026 10:25:53  
**Link:** [https://chatgpt.com/c/6b2df4a2-890c-83ec-8de7-1a432ab6d9e8](https://chatgpt.com/c/6b2df4a2-890c-83ec-8de7-1a432ab6d9e8)  

## Response:
12/25/2026, 10:14:32 AM · gpt-6

# MySQL Table for Regular Expression Practice

We will create a table named **`regex_practice`** containing valid and invalid values so that students can practice MySQL `REGEXP`, `REGEXP_LIKE()`, `REGEXP_REPLACE()`, `REGEXP_SUBSTR()`, and `REGEXP_INSTR()`\.

## 1\. Create Table

```sql
CREATE TABLE regex_practice (
    id INT PRIMARY KEY AUTO_INCREMENT,
    full_name VARCHAR(100),
    email VARCHAR(150),
    phone VARCHAR(20),
    pan_no VARCHAR(20),
    aadhaar_no VARCHAR(20),
    website VARCHAR(200),
    description VARCHAR(255)
);
```

All validation-related columns are stored as `VARCHAR` because the objective is to identify valid and invalid formats using regular expressions.

## 2\. Insert Practice Data

```sql
INSERT INTO regex_practice
(full_name, email, phone, pan_no, aadhaar_no, website, description)
VALUES

('Rahul Sharma',
 'rahul@gmail.com',
 '9876543210',
 'ABCDE1234F',
 '234567891234',
 'https://www.google.com',
 'Order amount is 1500'),

('Priya Verma',
 'priya@yahoo.com',
 '8765432109',
 'PQRSV5678K',
 '345678912345',
 'http://example.com',
 'Discount is 250'),

('Amit Kumar',
 'amit.kumar@gmail.com',
 '7654321098',
 'AMITK1234P',
 '456789123456',
 'https://amazon.in',
 'Bill due on 04-05-2026'),

('Neha Singh',
 'neha123@outlook.com',
 '6543210987',
 'NEHAS9876D',
 '567891234567',
 'https://flipkart.com',
 'Product code is AB123'),

('Rohan Mehta',
 'rohan@gmail',
 '98765',
 'ABCDE12345',
 '123456789012',
 'www.example.com',
 'Contact at 9876543210'),

('Anjali Gupta',
 'anjali@.com',
 '1234567890',
 'abcde1234f',
 '12345',
 'https://example.org',
 'Price is 999.50'),

('Vikram Rathore',
 'vikram@@gmail.com',
 '98765432101',
 'ABCDE123F',
 '678912345678',
 'example.com',
 'Meeting on 12-12-2026'),

('Sneha Jain',
 'sneha.jain@company.co.in',
 '9123456780',
 'SNEHA1234J',
 '789123456789',
 'https://company.co.in',
 'Email support@company.com'),

('Arjun',
 'arjun@gmail.com',
 '9988776655',
 'ARJUN4567A',
 '891234567891',
 'https://github.com',
 'Invoice INV-2026-001'),

('Kavita',
 'kavita@company',
 'abcdefghij',
 'KAVIT1234B',
 '912345678912',
 'ftp://files.example.com',
 'No numeric value available'),

('Mohan Lal',
 'mohan_lal@gmail.com',
 '+919876543210',
 'MOHAN1234C',
 '234512345678',
 'https://www.wikipedia.org',
 'Salary is 45000'),

('Pooja123',
 'pooja123@gmail.com',
 '98765-43210',
 'POOJA1234E',
 '345623456789',
 'https://openai.com',
 'Batch starts at 09:30 AM'),

('Deepak',
 NULL,
 NULL,
 NULL,
 NULL,
 NULL,
 NULL),

('Suresh Patel',
 'suresh.patel@gmail.com',
 '7894561230',
 'SURES1234F',
 '456734567891',
 'https://example.com',
 'Temperature is -15'),

('Meena Joshi',
 'meena+work@gmail.com',
 '6789451230',
 'MEENA7890H',
 '567845678912',
 'https://www.example.co.in',
 'Offer ends 17Dec2026'),

('Ravi_99',
 'ravi99@gmail.com',
 '5678912345',
 'RAVIK1234L',
 '678956789123',
 'https://example',
 'Reference number 00125'),

('Simran Kaur',
 'simran@gmail.com',
 '4567891234',
 'SIMRA4321M',
 '789167891234',
 'https://www.netflix.com',
 'Amount: Rs. 2500'),

('12345',
 'user123@example.com',
 '3456789123',
 'USERX1234N',
 '891278912345',
 'http://localhost',
 'Transaction TXN98765'),

('Aditya Raj',
 'aditya-raj@gmail.com',
 '2345678910',
 'ADITY1234Q',
 '912389123456',
 'https://www.youtube.com',
 'Visit on 07-11-2026'),

('Nisha Agarwal',
 'nisha@gmail.com',
 '1987654321',
 'NISHA1234Z',
 '012345678912',
 'https://example.com/path',
 'Flat number 204');
```

## 3\. View the Data

```sql
SELECT * FROM regex_practice;
```

```sql
SELECT COUNT(*) AS total_records
FROM regex_practice;
```

**Total records\:** 20

## 4\. Practice Regular Expressions

The following examples are compatible with MySQL 8.0.

### Example 1: Find names starting with `A`

```sql
SELECT *
FROM regex_practice
WHERE full_name REGEXP '^A';
```

- `^` - beginning of the string.
- `A` - matches the character A.

### Example 2: Find names ending with `a`

```sql
SELECT *
FROM regex_practice
WHERE full_name REGEXP 'a$';
```

\- `$` - end of the string.

### Example 3: Find names starting with a vowel

```sql
SELECT *
FROM regex_practice
WHERE full_name REGEXP '^[AEIOU]';
```

### Example 4: Find names containing digits

```sql
SELECT *
FROM regex_practice
WHERE full_name REGEXP '[0-9]';
```

### Example 5: Find exactly 10-digit phone numbers

```sql
SELECT *
FROM regex_practice
WHERE phone REGEXP '^[0-9]{10}$';
```

### Example 6: Find invalid 10-digit phone numbers

```sql
SELECT *
FROM regex_practice
WHERE phone NOT REGEXP '^[0-9]{10}$';
```

`NULL` values are excluded by this condition.

### Example 7: Validate PAN format

```sql
SELECT *
FROM regex_practice
WHERE REGEXP_LIKE(
    pan_no,
    '^[A-Z]{5}[0-9]{4}[A-Z]$',
    'c'
);
```

- `[A-Z]{5}` - exactly five uppercase letters.
- `[0-9]{4}` - exactly four digits.
- `[A-Z]` - one uppercase letter.
- `c` - case-sensitive matching.

This validates the format only, not whether the PAN is officially registered.

### Example 8: Validate 12-digit Aadhaar format

```sql
SELECT *
FROM regex_practice
WHERE aadhaar_no REGEXP '^[0-9]{12}$';
```

This checks length and numeric format only, not Aadhaar authenticity or checksum.

### Example 9: Find emails ending with `gmail.com`

```sql
SELECT *
FROM regex_practice
WHERE email REGEXP '@gmail[.]com$';
```

### Example 10: Find descriptions containing numbers

```sql
SELECT *
FROM regex_practice
WHERE description REGEXP '[0-9]+';
```

### Example 11: Extract the first number from a description

```sql
SELECT
    id,
    description,
    REGEXP_SUBSTR(description, '[0-9]+') AS extracted_number
FROM regex_practice;
```

### Example 12: Replace digits with `X`

```sql
SELECT
    phone,
    REGEXP_REPLACE(phone, '[0-9]', 'X') AS masked_phone
FROM regex_practice;
```

### Example 13: Find the position of the first digit

```sql
SELECT
    description,
    REGEXP_INSTR(description, '[0-9]') AS digit_position
FROM regex_practice;
```

### Example 14: Find descriptions containing dates in `DD-MM-YYYY` format

```sql
SELECT *
FROM regex_practice
WHERE description REGEXP
'[0-9]{2}-[0-9]{2}-[0-9]{4}';
```

This matches the date pattern, not necessarily a valid calendar date.

## 5\. Student Practice Questions

| S.No. | Task |
|--------|--------|
| 1 | Find names starting with `S`\. |
| 2 | Find names ending with `r`\. |
| 3 | Find names starting with A, R or S. |
| 4 | Find names containing only alphabets. |
| 5 | Find names containing alphabets and spaces only. |
| 6 | Find names containing special characters. |
| 7 | Find exactly 10-digit phone numbers. |
| 8 | Find invalid phone numbers. |
| 9 | Find phone numbers starting with 6, 7, 8 or 9. |
| 10 | Find valid PAN-format records. |
| 11 | Find invalid PAN-format records, including NULL. |
| 12 | Find emails ending with `.com`\. |
| 13 | Find Gmail, Yahoo and Outlook emails. |
| 14 | Find emails containing consecutive `@` symbols. |
| 15 | Find websites starting with `https://`\. |
| 16 | Find websites ending with `.com` or `.in`\. |
| 17 | Extract all numeric sequences from descriptions. |
| 18 | Find descriptions containing decimal numbers. |
| 19 | Find descriptions containing negative numbers. |
| 20 | Find descriptions containing dates in `DD-MM-YYYY` format. |
| 21 | Find descriptions containing alphanumeric product codes. |
| 22 | Mask all digits in Aadhaar numbers. |
| 23 | Find descriptions that do not contain any digits. |
| 24 | Extract the domain name from email addresses. |
| 25 | Classify phone numbers as valid, invalid or NULL using `CASE`\. |

**Dataset design\:** I intentionally included malformed values, special characters, missing values, and borderline cases. These are practice strings, not real customer records or verified identity documents.

Would you like me to continue with **all 25 practice questions and their SQL solutions**, one group at a time?

## Prompt:
12/25/2026, 10:20:26 AM

select * from regex_practice where pan_no regexp '^[A-Z]{5}[0-9]{4}[A-Z]$'; correct or not ?

## Response:
12/25/2026, 10:20:27 AM · gpt-6

**Yes, the regular expression pattern is correct, but there is one important issue in MySQL: case sensitivity.**

## Your Query

```sql
SELECT *
FROM regex_practice
WHERE pan_no REGEXP '^[A-Z]{5}[0-9]{4}[A-Z]$';
```

### Pattern Explanation

| Pattern | Meaning |
|--------|--------|
| `^` | Starting of the string |
| `[A-Z]{5}` | Exactly 5 uppercase alphabets |
| `[0-9]{4}` | Exactly 4 digits |
| `[A-Z]` | Exactly 1 uppercase alphabet |
| `$` | Ending of the string |

**Expected PAN format\:**

# ABCDE

# 1234

# F

5 Letters

4 Digits

1 Letter

## 1\. Problem with case sensitivity

MySQL regular expressions generally follow the column's collation. If your column uses a case-insensitive collation, lowercase letters may also match `[A-Z]`\.

For example\:

| PAN | Your Query (case-insensitive collation) | Expected |
|--------|--------|--------|
| `ABCDE1234F` | Match | Valid format |
| `PQRSV5678K` | Match | Valid format |
| `abcde1234f` | May match | Invalid format |
| `ABCDE12345` | No match | Invalid format |
| `ABCDE123F` | No match | Invalid format |
| `ABCDE1234FF` | No match | Invalid format |

## 2\. Recommended Query in MySQL 8.0

Use `REGEXP_LIKE()` with the `'c'` parameter to explicitly enable case-sensitive matching.

```sql
SELECT *
FROM regex_practice
WHERE REGEXP_LIKE(
    pan_no,
    '^[A-Z]{5}[0-9]{4}[A-Z]$',
    'c'
);
```

### REGEXP\_LIKE() Syntax

```sql
REGEXP_LIKE(expression, pattern, match_type)
```

| Match type | Meaning |
|--------|--------|
| `c` | Case-sensitive |
| `i` | Case-insensitive |
| `m` | Multiple-line mode |
| `n` | Dot matches newline |

## 3\. Find Invalid PAN Numbers

```sql
SELECT *
FROM regex_practice
WHERE NOT REGEXP_LIKE(
    pan_no,
    '^[A-Z]{5}[0-9]{4}[A-Z]$',
    'c'
);
```

To include `NULL` values as well\:

```sql
SELECT *
FROM regex_practice
WHERE pan_no IS NULL
   OR NOT REGEXP_LIKE(
       pan_no,
       '^[A-Z]{5}[0-9]{4}[A-Z]$',
       'c'
   );
```

## 4\. Classify Every PAN as Valid or Invalid

```sql
SELECT
    id,
    pan_no,
    CASE
        WHEN pan_no IS NULL THEN 'Missing'
        WHEN REGEXP_LIKE(
            pan_no,
            '^[A-Z]{5}[0-9]{4}[A-Z]$',
            'c'
        ) THEN 'Valid'
        ELSE 'Invalid'
    END AS pan_status
FROM regex_practice;
```

**Conclusion\:** Your regex pattern is correct for basic PAN format validation. Use `REGEXP_LIKE(..., 'c')` to ensure uppercase letters are enforced regardless of collation. This checks the pattern, not whether the PAN is officially issued.



---
Powered by [ChatGPT Exporter](https://www.chatgptexporter.com)