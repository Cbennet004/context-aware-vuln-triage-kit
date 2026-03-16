\# Scoring Logic



\## Purpose



This project uses a context-aware prioritization model to rank vulnerability findings more effectively than CVSS alone.



Traditional vulnerability reports often sort findings by severity or CVSS score only. In practice, remediation priority should also consider business context, system importance, exposure, and compliance impact.



\---



\## Why CVSS Alone Is Not Enough



CVSS is useful for measuring technical severity, but it does not fully account for:



\- whether the affected asset is internet-facing

\- whether the asset supports a critical business function

\- whether known exploits exist

\- whether the issue affects regulated or audited systems

\- whether the finding creates operational or reputational risk



A medium or high-severity issue can become a top priority when it affects a critical exposed system.



\---



\## Context-Aware Priority Factors



This project uses the following factors when assigning a Priority Score:



1\. \*\*CVSS Score\*\*  

&#x20;  Baseline technical severity



2\. \*\*Asset Criticality\*\*  

&#x20;  Importance of the affected system to operations or sensitive data handling



3\. \*\*Exploitability\*\*  

&#x20;  Estimated ease of exploitation



4\. \*\*Exposure Level\*\*  

&#x20;  Whether the asset is internet-facing, internal, or restricted



5\. \*\*Compliance Impact\*\*  

&#x20;  Whether the issue affects frameworks such as NIST CSF, PCI-DSS, or HIPAA



6\. \*\*Business Impact\*\*  

&#x20;  Potential effect on confidentiality, integrity, availability, operations, or trust



\---



\## Example Priority Model



The project uses a simple practical weighting approach:



\- CVSS Score: 40%

\- Asset Criticality: 20%

\- Exploitability: 15%

\- Exposure Level: 10%

\- Compliance Impact: 5%

\- Business Impact: 10%



This model is intended as a portfolio demonstration rather than a universal standard.



\---



\## Example Rating Conversion



\### Asset Criticality

\- Critical = 100

\- High = 80

\- Medium = 50

\- Low = 20



\### Exploitability

\- Easy = 100

\- Moderate = 60

\- Difficult = 30



\### Exposure Level

\- Internet-Facing = 100

\- Internal = 50

\- Restricted = 20

\- Unknown = 40



\### Compliance Impact

\- Multiple Major Frameworks = 100

\- One Major Framework = 70

\- Minor/Indirect Impact = 40

\- None = 0



\### Business Impact

\- Severe = 100

\- Significant = 75

\- Moderate = 50

\- Limited = 20



\---



\## Example Formula



Priority Score can be estimated using:



Priority Score =

(CVSS\_Normalized × 0.40) +

(Asset\_Criticality × 0.20) +

(Exploitability × 0.15) +

(Exposure\_Level × 0.10) +

(Compliance\_Impact × 0.05) +

(Business\_Impact × 0.10)



Where CVSS\_Normalized is the CVSS base score converted to a 0-100 scale.



For example:

\- CVSS 9.1 becomes 91

\- CVSS 7.5 becomes 75



\---



\## Example Interpretation



\- \*\*90–100\*\* = Immediate remediation priority

\- \*\*75–89\*\* = High operational priority

\- \*\*50–74\*\* = Planned remediation required

\- \*\*Below 50\*\* = Lower priority or monitoring candidate



\---



\## Notes



This scoring model is intentionally simple so that:

\- it is easy to explain

\- it is easy to reproduce

\- it is easy to adapt to other environments



In a production environment, organizations may add additional variables such as threat intelligence, exploit activity, asset owner responsiveness, compensating controls, and patch availability.

