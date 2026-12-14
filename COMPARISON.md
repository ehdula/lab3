# Lab 3: Comparison of Regex and AI-Assisted Data Cleaning

## Task 3: Comparison of Outputs

Both methods were able to clean the clinical and FASTA datasets, but there were some differences in their results. For the clinical dataset, both approaches cleaned the sample IDs, names, dates of birth, sex, enrollment sites, and notes. The biggest difference was how they handled the glucose measurements. My Python script converted measurements labeled mmol/L to mg/dL, while Claude noticed that 13 of these values seemed questionable and left them blank instead. For example, sample S0006 had a value of 159.9 mmol/L. My script converted it to 2880.7 mg/dL, while Claude did not make the conversion. Both outputs kept the original measurements so they could be checked.

For the FASTA dataset, both methods produced the same final results. I used the diff command to compare the two CSV files, and it returned no differences. Both methods extracted the same five fields from all eight records. However, Claude also found some problems that my script did not catch. For example, some of the reported sequence lengths did not match the actual number of bases. Claude also included extra columns and the DNA sequences in its first output, so I had to ask it to remove those and keep only the required columns.

Overall, using Claude was quicker than writing the Python code myself, but I still had to check its work and ask it to make corrections. Writing the regex script took more time because I had to test it and fix errors along the way. I think both methods were useful, but I would rather use Python for the actual cleaning and AI to help find problems that I might have missed.

## Task 4: Failure Mode Analysis

One example of a problem in the clinical dataset was sample S0039. Its glucose measurement was listed as 241.2* mmol/L. My Python script removed the asterisk and converted the value to 4345.4 mg/dL without recognizing that the result was questionable. Claude caught that something was wrong and left the cleaned value blank. However, we still do not know what the correct unit should be or what the asterisk means.

Another example was sample_003 in the FASTA dataset. Its header reported a sequence length of 150 bp, but the actual sequence contained 157 bases. My script extracted the reported length but did not check it against the actual sequence. Claude was able to identify the difference. This showed me that just extracting information from a file does not always mean that the information is correct.

## Graduate Addendum: Analytic Table and Readiness

For the graduate addendum, I reorganized the regex-cleaned clinical dataset into a table with one row for each of the 60 samples. Glucose concentration is the main numerical measurement, while patient names, dates of birth, sex, enrollment sites, measurement units, and notes provide additional information about each sample. A dash represents missing or unrecorded information, and U represents unknown sex.

| Sample ID | Glucose value | Glucose unit | Patient name | Date of birth | Sex | Enrollment site | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S0001 | 145.9 | mg/dL | A. Nguyen | 1962-07-09 | F | Site B | — |
| S0002 | 146.1 | mg/dL | T. Patel | 1974-12-16 | M | Site C | — |
| S0003 | 84.2 | mg/dL | R. Martinez | 1953-11-24 | F | Site B | — |
| S0004 | 120.0 | mg/dL | A. Patel | 1957-02-27 | F | Site B | — |
| S0005 | 138.3 | mg/dL | B. Martinez | 1997-12-02 | M | Site B | — |
| S0006 | 2880.7 | mg/dL | R. Kim | 1968-12-05 | F | Site C | — |
| S0007 | 206.0 | mg/dL | T. Martinez | 1969-09-04 | U | Site A | — |
| S0008 | 229.3 | mg/dL | K. Davis | 1999-08-20 | F | Site C | — |
| S0009 | 185.0 | mg/dL | S. Davis | 1995-07-19 | M | Site C | — |
| S0010 | 215.2 | mg/dL | A. Martinez | 1951-10-01 | F | Site C | re-draw requested |
| S0011 | 2972.6 | mg/dL | B. Davis | 1961-07-09 | M | Site A | — |
| S0012 | 110.4 | mg/dL | T. Johnson | 1996-06-07 | — | Site A | re-draw requested |
| S0013 | 2032.2 | mg/dL | A. Patel | 1952-10-26 | F | Site B | — |
| S0014 | 144.0 | mg/dL | K. Kim | 1958-09-12 | F | Site B | — |
| S0015 | 1855.6 | mg/dL | B. Patel | 1998-02-11 | M | Site B | — |
| S0016 | 157.4 | mg/dL | A. Davis | 1958-05-15 | — | Site B | — |
| S0017 | 123.4 | mg/dL | K. Nguyen | 2015-07-16 | — | Site A | — |
| S0018 | 82.2 | mg/dL | J. Smith | 1957-03-10 | F | Site B | — |
| S0019 | 190.6 | mg/dL | B. Kim | 2000-09-16 | M | Site A | — |
| S0020 | 108.4 | mg/dL | B. Smith | 2000-07-05 | F | Site B | — |
| S0021 | 88.6 | mg/dL | K. Davis | 2004-11-16 | M | Site C | — |
| S0022 | 233.0 | mg/dL | M. Johnson | 2006-11-25 | — | Site A | — |
| S0023 | 83.5 | mg/dL | S. Lee | 1999-06-30 | M | Site A | — |
| S0024 | 114.9 | mg/dL | S. Johnson | 1953-07-31 | F | Site C | — |
| S0025 | 202.6 | mg/dL | M. Lee | 1965-11-19 | M | Site A | — |
| S0026 | 3909.4 | mg/dL | J. Garcia | 1953-06-22 | F | Site A | — |
| S0027 | 161.7 | mg/dL | T. Johnson | 1956-03-24 | F | Site C | — |
| S0028 | 179.1 | mg/dL | S. Smith | 1988-12-26 | F | Site B | — |
| S0029 | 222.6 | mg/dL | M. Johnson | 2009-08-04 | F | Site C | — |
| S0030 | 168.6 | mg/dL | M. Kim | 1984-01-06 | M | Site B | — |
| S0031 | 85.3 | mg/dL | K. Brown | 1995-11-11 | M | Site C | — |
| S0032 | 229.5 | mg/dL | J. Smith | 1992-08-17 | U | Site B | — |
| S0033 | 114.9 | mg/dL | B. Kim | 2012-06-07 | M | Site B | — |
| S0034 | 3673.4 | mg/dL | K. Martinez | 1995-04-15 | U | Site A | — |
| S0035 | 130.5 | mg/dL | K. Patel | 1956-12-13 | F | Site A | — |
| S0036 | 145.6 | mg/dL | T. Johnson | 1987-04-21 | — | Site C | — |
| S0037 | 2145.7 | mg/dL | T. Kim | 2015-11-28 | U | Site A | re-draw requested |
| S0038 | 171.6 | mg/dL | K. Lee | 1997-12-02 | U | Site B | — |
| S0039 | 4345.4 | mg/dL | R. Patel | 1980-04-12 | M | Site C | — |
| S0040 | 105.9 | mg/dL | R. Patel | 2008-06-21 | M | Site A | — |
| S0041 | 89.5 | mg/dL | K. Nguyen | 1965-01-20 | M | Site A | — |
| S0042 | 209.0 | mg/dL | M. Garcia | 2006-04-10 | F | Site C | — |
| S0043 | 148.0 | mg/dL | B. Davis | 1951-02-19 | U | Site A | — |
| S0044 | 218.6 | mg/dL | S. Martinez | 1998-04-13 | U | Site B | — |
| S0045 | 223.2 | mg/dL | K. Martinez | 1984-01-01 | M | Site B | — |
| S0046 | 143.2 | mg/dL | S. Davis | 1967-02-21 | F | Site C | — |
| S0047 | 2983.4 | mg/dL | M. Kim | 1977-06-21 | U | Site B | — |
| S0048 | 1961.9 | mg/dL | M. Garcia | 1978-04-23 | M | Site A | — |
| S0049 | 166.1 | mg/dL | M. Nguyen | 1966-02-05 | M | Site C | re-draw requested |
| S0050 | 149.3 | mg/dL | K. Garcia | 2001-07-02 | U | Site B | — |
| S0051 | 216.0 | mg/dL | K. Garcia | 2011-08-02 | M | Site A | — |
| S0052 | 172.4 | mg/dL | M. Davis | 1989-09-20 | U | Site A | — |
| S0053 | 2585.2 | mg/dL | B. Lee | 1999-07-10 | M | Site A | — |
| S0054 | 168.0 | mg/dL | M. Nguyen | 2006-01-28 | U | Site A | — |
| S0055 | 2884.3 | mg/dL | S. Brown | 2011-10-14 | U | Site A | — |
| S0056 | 77.2 | mg/dL | A. Garcia | 2010-06-30 | M | Site B | — |
| S0057 | 88.8 | mg/dL | K. Garcia | 1986-08-20 | F | Site C | — |
| S0058 | 142.8 | mg/dL | A. Brown | 1972-08-23 | F | Site C | — |
| S0059 | 2682.5 | mg/dL | K. Brown | 1968-04-06 | M | Site A | — |
| S0060 | 186.6 | mg/dL | A. Davis | 1970-02-27 | U | Site A | — |

### Analytic Readiness

The glucose values are numeric and expressed in mg/dL, dates follow a consistent format, and categorical and missing values are documented. Before modeling, the original units of the 13 questionable glucose measurements need to be verified, even though the converted values have been retained in the table. Missing and unknown sex values, ambiguous dates, and re-draw requests would also need further review.
