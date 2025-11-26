#!/usr/bin/env python3
"""
Website Security Guide - Comprehensive 30+ Page PDF Generator
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib.colors import HexColor, black, white, grey
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus.tableofcontents import TableOfContents

# Colors
PRIMARY_COLOR = HexColor('#1a365d')
SECONDARY_COLOR = HexColor('#2c5282')
ACCENT_COLOR = HexColor('#e53e3e')
LIGHT_BG = HexColor('#f7fafc')

def create_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name='MainTitle',
        parent=styles['Title'],
        fontSize=28,
        textColor=PRIMARY_COLOR,
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))

    styles.add(ParagraphStyle(
        name='Subtitle',
        parent=styles['Normal'],
        fontSize=14,
        textColor=SECONDARY_COLOR,
        spaceAfter=20,
        alignment=TA_CENTER,
        fontName='Helvetica-Oblique'
    ))

    styles.add(ParagraphStyle(
        name='ChapterTitle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=PRIMARY_COLOR,
        spaceBefore=20,
        spaceAfter=15,
        fontName='Helvetica-Bold'
    ))

    styles.add(ParagraphStyle(
        name='SectionTitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=SECONDARY_COLOR,
        spaceBefore=15,
        spaceAfter=10,
        fontName='Helvetica-Bold'
    ))

    styles.add(ParagraphStyle(
        name='SubSection',
        parent=styles['Heading3'],
        fontSize=13,
        textColor=PRIMARY_COLOR,
        spaceBefore=12,
        spaceAfter=8,
        fontName='Helvetica-Bold'
    ))

    styles['BodyText'].fontSize = 11
    styles['BodyText'].textColor = black
    styles['BodyText'].spaceBefore = 6
    styles['BodyText'].spaceAfter = 6
    styles['BodyText'].alignment = TA_JUSTIFY
    styles['BodyText'].leading = 14

    styles.add(ParagraphStyle(
        name='CodeBlock',
        parent=styles['Normal'],
        fontSize=9,
        fontName='Courier',
        textColor=HexColor('#2d3748'),
        backColor=LIGHT_BG,
        spaceBefore=8,
        spaceAfter=8,
        leftIndent=20,
        rightIndent=20
    ))

    styles.add(ParagraphStyle(
        name='Warning',
        parent=styles['Normal'],
        fontSize=10,
        textColor=ACCENT_COLOR,
        spaceBefore=10,
        spaceAfter=10,
        leftIndent=15,
        fontName='Helvetica-Bold'
    ))

    styles.add(ParagraphStyle(
        name='BulletPoint',
        parent=styles['Normal'],
        fontSize=11,
        textColor=black,
        spaceBefore=3,
        spaceAfter=3,
        leftIndent=25,
        bulletIndent=15
    ))

    return styles

def build_content(styles):
    content = []

    # ==================== TITLE PAGE ====================
    content.append(Spacer(1, 2*inch))
    content.append(Paragraph("COMPREHENSIVE GUIDE TO", styles['Subtitle']))
    content.append(Paragraph("WEBSITE SECURITY", styles['MainTitle']))
    content.append(Spacer(1, 0.5*inch))
    content.append(Paragraph("Protecting Your Web Applications from Modern Threats", styles['Subtitle']))
    content.append(Spacer(1, 1*inch))
    content.append(Paragraph("A Complete Reference for Developers, Security Professionals,<br/>and IT Administrators", styles['BodyText']))
    content.append(Spacer(1, 2*inch))
    content.append(Paragraph("2024 Edition", styles['Subtitle']))
    content.append(PageBreak())

    # ==================== TABLE OF CONTENTS ====================
    content.append(Paragraph("TABLE OF CONTENTS", styles['ChapterTitle']))
    content.append(Spacer(1, 0.3*inch))

    toc_items = [
        ("Chapter 1: Introduction to Website Security", "3"),
        ("Chapter 2: Understanding the Threat Landscape", "5"),
        ("Chapter 3: The OWASP Top 10 Vulnerabilities", "7"),
        ("Chapter 4: SQL Injection Attacks", "9"),
        ("Chapter 5: Cross-Site Scripting (XSS)", "11"),
        ("Chapter 6: Cross-Site Request Forgery (CSRF)", "13"),
        ("Chapter 7: Authentication Security", "15"),
        ("Chapter 8: Session Management", "17"),
        ("Chapter 9: Access Control and Authorization", "19"),
        ("Chapter 10: Security Headers", "21"),
        ("Chapter 11: HTTPS and TLS Configuration", "23"),
        ("Chapter 12: Input Validation and Sanitization", "25"),
        ("Chapter 13: Secure Coding Practices", "27"),
        ("Chapter 14: Security Testing Methodologies", "29"),
        ("Chapter 15: Incident Response", "31"),
        ("Chapter 16: Compliance and Regulations", "33"),
        ("Chapter 17: Best Practices Summary", "35"),
    ]

    for title, page in toc_items:
        content.append(Paragraph(f"{title} {'.'*50} {page}", styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 1: INTRODUCTION ====================
    content.append(Paragraph("CHAPTER 1", styles['Subtitle']))
    content.append(Paragraph("Introduction to Website Security", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Website security is the practice of protecting websites and web applications from cyber threats,
    unauthorized access, and data breaches. In today's interconnected digital world, websites serve
    as the primary interface between organizations and their customers, making them attractive targets
    for malicious actors seeking to steal sensitive information, disrupt services, or damage reputations.
    """, styles['BodyText']))

    content.append(Paragraph("""
    The consequences of inadequate website security can be devastating. Organizations may face financial
    losses from fraud, regulatory fines, legal liabilities, and the cost of remediation. Beyond monetary
    impacts, security breaches erode customer trust and can permanently damage brand reputation. For
    individuals, compromised websites can lead to identity theft, financial fraud, and privacy violations.
    """, styles['BodyText']))

    content.append(Paragraph("1.1 The Importance of Web Security", styles['SectionTitle']))

    content.append(Paragraph("""
    Web security has become paramount for several critical reasons. First, the attack surface of modern
    web applications has expanded dramatically. Contemporary websites are complex systems integrating
    multiple technologies, third-party services, APIs, and user-generated content. Each integration point
    represents a potential vulnerability that attackers can exploit.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Second, the sophistication of cyber attacks continues to evolve. Attackers employ advanced techniques
    including automated scanning tools, artificial intelligence, and coordinated campaigns. Nation-state
    actors, organized crime groups, and hacktivists all pose significant threats to web infrastructure.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Third, regulatory requirements have intensified. Laws such as the General Data Protection Regulation
    (GDPR), California Consumer Privacy Act (CCPA), and Payment Card Industry Data Security Standard
    (PCI DSS) mandate specific security measures and impose substantial penalties for non-compliance.
    """, styles['BodyText']))

    content.append(Paragraph("1.2 Core Security Principles", styles['SectionTitle']))

    content.append(Paragraph("""
    Effective website security is built upon fundamental principles that guide security decisions and
    implementations. Understanding these principles provides a foundation for evaluating security measures
    and responding to new threats.
    """, styles['BodyText']))

    content.append(Paragraph("Defense in Depth", styles['SubSection']))

    content.append(Paragraph("""
    Defense in depth is a security strategy that employs multiple layers of protection. Rather than
    relying on a single security control, this approach assumes that any individual measure may fail
    and implements redundant safeguards. For web applications, this means combining network security,
    application security, data encryption, access controls, and monitoring systems.
    """, styles['BodyText']))

    content.append(Paragraph("Principle of Least Privilege", styles['SubSection']))

    content.append(Paragraph("""
    The principle of least privilege dictates that users, processes, and systems should only have the
    minimum permissions necessary to perform their intended functions. Limiting privileges reduces the
    potential impact of compromised accounts or components. In web applications, this applies to database
    users, service accounts, API permissions, and administrative access.
    """, styles['BodyText']))

    content.append(Paragraph("Secure by Default", styles['SubSection']))

    content.append(Paragraph("""
    Security should be the default configuration rather than an optional add-on. Systems should ship
    with secure settings enabled, requiring explicit action to reduce security rather than to increase
    it. This principle recognizes that administrators may not always enable security features and that
    default configurations often remain unchanged in production environments.
    """, styles['BodyText']))

    content.append(Paragraph("1.3 The Security Mindset", styles['SectionTitle']))

    content.append(Paragraph("""
    Developing a security mindset means thinking like an attacker while building systems. Security
    professionals must understand how attackers identify targets, discover vulnerabilities, and exploit
    weaknesses. This adversarial thinking helps identify potential attack vectors before malicious actors
    can exploit them.
    """, styles['BodyText']))

    content.append(Paragraph("""
    A security mindset also involves questioning assumptions. What happens if input validation fails?
    What if an attacker can manipulate session data? What if a trusted third-party service is compromised?
    By considering these scenarios during development, teams can build more resilient applications.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 2: THREAT LANDSCAPE ====================
    content.append(Paragraph("CHAPTER 2", styles['Subtitle']))
    content.append(Paragraph("Understanding the Threat Landscape", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    The threat landscape facing modern websites is diverse and constantly evolving. Understanding the
    types of adversaries, their motivations, and their methods is essential for implementing effective
    security measures. This chapter examines the various threat actors and attack categories that
    security professionals must address.
    """, styles['BodyText']))

    content.append(Paragraph("2.1 Types of Threat Actors", styles['SectionTitle']))

    content.append(Paragraph("Cybercriminals", styles['SubSection']))

    content.append(Paragraph("""
    Financially motivated cybercriminals represent the largest category of threat actors. Their
    objectives include stealing credit card information, personal data for identity theft, intellectual
    property for sale, and credentials for account takeover. These actors range from individual hackers
    to sophisticated organized crime syndicates operating globally.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Cybercriminal operations have become increasingly professionalized. Underground marketplaces offer
    hacking services, stolen data, and attack tools. Ransomware-as-a-Service (RaaS) allows less technical
    criminals to deploy sophisticated attacks. This professionalization has lowered the barrier to entry
    for cybercrime while increasing the frequency and severity of attacks.
    """, styles['BodyText']))

    content.append(Paragraph("Nation-State Actors", styles['SubSection']))

    content.append(Paragraph("""
    Government-sponsored hacking groups possess significant resources and technical capabilities. Their
    objectives include espionage, intellectual property theft, critical infrastructure disruption, and
    influence operations. Nation-state actors often target specific industries or organizations aligned
    with their strategic interests.
    """, styles['BodyText']))

    content.append(Paragraph("""
    These actors are particularly dangerous because they can invest substantial time and resources in
    developing custom exploits, conducting reconnaissance, and maintaining persistent access to
    compromised systems. Their attacks may go undetected for months or years as they carefully extract
    valuable information.
    """, styles['BodyText']))

    content.append(Paragraph("Hacktivists", styles['SubSection']))

    content.append(Paragraph("""
    Hacktivists are ideologically motivated actors who use hacking to promote political or social causes.
    Their attacks often aim to embarrass targets, expose perceived wrongdoing, or disrupt operations of
    organizations they oppose. Common tactics include website defacement, data leaks, and denial-of-service
    attacks.
    """, styles['BodyText']))

    content.append(Paragraph("Insider Threats", styles['SubSection']))

    content.append(Paragraph("""
    Malicious or negligent insiders pose significant risks to website security. Employees, contractors,
    and partners with legitimate access can abuse their privileges to steal data, sabotage systems, or
    inadvertently create security vulnerabilities. Insider threats are particularly challenging because
    they operate within trusted network boundaries.
    """, styles['BodyText']))

    content.append(Paragraph("2.2 Attack Categories", styles['SectionTitle']))

    content.append(Paragraph("""
    Web attacks can be categorized by their objectives and methods. Understanding these categories helps
    security teams prioritize defenses and allocate resources effectively.
    """, styles['BodyText']))

    content.append(Paragraph("Injection Attacks", styles['SubSection']))

    content.append(Paragraph("""
    Injection attacks occur when untrusted data is sent to an interpreter as part of a command or query.
    SQL injection, the most common form, allows attackers to manipulate database queries. Other injection
    types include LDAP injection, XML injection, and command injection. These attacks can result in data
    theft, data modification, and complete system compromise.
    """, styles['BodyText']))

    content.append(Paragraph("Authentication Attacks", styles['SubSection']))

    content.append(Paragraph("""
    Authentication attacks target the mechanisms that verify user identities. Credential stuffing uses
    leaked username/password combinations from other breaches. Brute force attacks systematically try
    possible passwords. Session hijacking captures or predicts session tokens to impersonate authenticated
    users.
    """, styles['BodyText']))

    content.append(Paragraph("Client-Side Attacks", styles['SubSection']))

    content.append(Paragraph("""
    Client-side attacks target users rather than servers directly. Cross-site scripting injects malicious
    scripts into web pages viewed by other users. Clickjacking tricks users into clicking hidden elements.
    Drive-by downloads exploit browser vulnerabilities to install malware.
    """, styles['BodyText']))

    content.append(Paragraph("2.3 Attack Vectors", styles['SectionTitle']))

    content.append(Paragraph("""
    Attack vectors are the paths or means by which attackers gain access to systems. Common web attack
    vectors include user input fields, URL parameters, HTTP headers, cookies, file uploads, and API
    endpoints. Each input channel must be properly validated and secured to prevent exploitation.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Modern web applications also face supply chain risks. Third-party libraries, content delivery networks,
    analytics services, and advertising networks can all introduce vulnerabilities. Attackers may compromise
    upstream dependencies to affect downstream applications, making supply chain security increasingly
    important.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 3: OWASP TOP 10 ====================
    content.append(Paragraph("CHAPTER 3", styles['Subtitle']))
    content.append(Paragraph("The OWASP Top 10 Vulnerabilities", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    The Open Web Application Security Project (OWASP) maintains the Top 10, a regularly updated list of
    the most critical web application security risks. This list represents a broad consensus about the
    most dangerous vulnerabilities and serves as a foundation for web security programs worldwide.
    """, styles['BodyText']))

    content.append(Paragraph("3.1 A01:2021 - Broken Access Control", styles['SectionTitle']))

    content.append(Paragraph("""
    Broken access control has risen to become the most serious web application security risk. This
    vulnerability occurs when applications fail to properly enforce restrictions on what authenticated
    users are allowed to do. Attackers can exploit these flaws to access unauthorized functionality or
    data, modify other users' data, or escalate privileges.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Common manifestations include insecure direct object references (IDOR), where attackers modify
    parameters to access other users' resources; missing function-level access control, where
    administrative functions are accessible to regular users; and metadata manipulation, where attackers
    forge tokens or cookies to elevate privileges.
    """, styles['BodyText']))

    content.append(Paragraph("3.2 A02:2021 - Cryptographic Failures", styles['SectionTitle']))

    content.append(Paragraph("""
    Previously known as Sensitive Data Exposure, cryptographic failures refer to weaknesses related to
    cryptography that lead to exposure of sensitive data. This includes using deprecated or weak
    cryptographic algorithms, improper key management, transmitting data in clear text, and failing to
    encrypt sensitive data at rest.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Organizations must identify all sensitive data their applications handle and ensure appropriate
    protections. This includes personal information, health records, financial data, credentials, and
    any data subject to privacy regulations. Strong encryption must be applied both in transit and at
    rest.
    """, styles['BodyText']))

    content.append(Paragraph("3.3 A03:2021 - Injection", styles['SectionTitle']))

    content.append(Paragraph("""
    Injection flaws occur when hostile data is sent to an interpreter as part of a command or query.
    The attacker's hostile data can trick the interpreter into executing unintended commands or accessing
    data without proper authorization. SQL injection remains the most prevalent form, but injection
    vulnerabilities also affect NoSQL databases, LDAP directories, operating system commands, and XML
    parsers.
    """, styles['BodyText']))

    content.append(Paragraph("3.4 A04:2021 - Insecure Design", styles['SectionTitle']))

    content.append(Paragraph("""
    Insecure design is a new category focusing on risks related to design and architectural flaws. Unlike
    implementation bugs that can be fixed with better coding, insecure design represents fundamental
    weaknesses in the application's architecture that require significant redesign to address.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Preventing insecure design requires threat modeling, secure design patterns, and reference architectures.
    Security must be considered from the earliest stages of development rather than being added as an
    afterthought.
    """, styles['BodyText']))

    content.append(Paragraph("3.5 A05:2021 - Security Misconfiguration", styles['SectionTitle']))

    content.append(Paragraph("""
    Security misconfiguration is the most commonly seen vulnerability. It results from insecure default
    configurations, incomplete or ad-hoc configurations, open cloud storage, misconfigured HTTP headers,
    and verbose error messages containing sensitive information. All operating systems, frameworks,
    libraries, and applications must be securely configured and maintained.
    """, styles['BodyText']))

    content.append(Paragraph("3.6 A06:2021 - Vulnerable and Outdated Components", styles['SectionTitle']))

    content.append(Paragraph("""
    Applications using components with known vulnerabilities may be compromised. This risk applies to
    operating systems, web servers, database servers, applications, APIs, libraries, and frameworks.
    Organizations must maintain an inventory of components and their versions, monitor for vulnerabilities,
    and promptly apply security updates.
    """, styles['BodyText']))

    content.append(Paragraph("3.7 A07:2021 - Identification and Authentication Failures", styles['SectionTitle']))

    content.append(Paragraph("""
    Authentication-related attacks remain prevalent. Weaknesses include permitting brute force attacks,
    allowing weak passwords, using plain text or weakly hashed passwords, having missing or ineffective
    multi-factor authentication, exposing session IDs in URLs, and failing to properly invalidate
    sessions.
    """, styles['BodyText']))

    content.append(Paragraph("3.8 A08:2021 - Software and Data Integrity Failures", styles['SectionTitle']))

    content.append(Paragraph("""
    This category focuses on making assumptions about software updates, critical data, and CI/CD pipelines
    without verifying integrity. Applications that rely on plugins, libraries, or modules from untrusted
    sources, repositories, or content delivery networks are at risk. Insecure CI/CD pipelines can
    introduce unauthorized code changes.
    """, styles['BodyText']))

    content.append(Paragraph("3.9 A09:2021 - Security Logging and Monitoring Failures", styles['SectionTitle']))

    content.append(Paragraph("""
    Without logging and monitoring, breaches cannot be detected. Insufficient logging, detection,
    monitoring, and active response allows attackers to maintain persistence, move laterally, and
    extract or destroy data. Most breach studies show time to detect a breach is over 200 days, typically
    detected by external parties rather than internal monitoring.
    """, styles['BodyText']))

    content.append(Paragraph("3.10 A10:2021 - Server-Side Request Forgery (SSRF)", styles['SectionTitle']))

    content.append(Paragraph("""
    SSRF flaws occur when a web application fetches a remote resource without validating the user-supplied
    URL. This allows attackers to coerce the application to send crafted requests to unexpected destinations,
    even when protected by firewalls, VPNs, or network access control lists.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 4: SQL INJECTION ====================
    content.append(Paragraph("CHAPTER 4", styles['Subtitle']))
    content.append(Paragraph("SQL Injection Attacks", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    SQL injection (SQLi) remains one of the most dangerous and prevalent web application vulnerabilities.
    Despite being well-understood and easily preventable, SQL injection continues to cause significant
    breaches. This chapter provides a comprehensive examination of SQL injection attacks and defenses.
    """, styles['BodyText']))

    content.append(Paragraph("4.1 Understanding SQL Injection", styles['SectionTitle']))

    content.append(Paragraph("""
    SQL injection occurs when user-supplied input is incorporated into SQL queries without proper
    sanitization. When applications construct queries by concatenating strings with user input, attackers
    can inject SQL code that alters the query's logic or executes additional commands.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Consider a login form that checks credentials against a database. If the application constructs the
    query by simply concatenating the username and password inputs, an attacker can bypass authentication
    by entering specially crafted input that modifies the query structure.
    """, styles['BodyText']))

    content.append(Paragraph("Vulnerable Code Example:", styles['SubSection']))

    content.append(Paragraph("""
    query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + password + "'"
    """, styles['CodeBlock']))

    content.append(Paragraph("""
    If an attacker enters ' OR '1'='1 as the username and password, the resulting query becomes:
    """, styles['BodyText']))

    content.append(Paragraph("""
    SELECT * FROM users WHERE username='' OR '1'='1' AND password='' OR '1'='1'
    """, styles['CodeBlock']))

    content.append(Paragraph("""
    Since '1'='1' is always true, this query returns all users, typically logging the attacker in as
    the first user in the database, often an administrator.
    """, styles['BodyText']))

    content.append(Paragraph("4.2 Types of SQL Injection", styles['SectionTitle']))

    content.append(Paragraph("In-Band SQL Injection", styles['SubSection']))

    content.append(Paragraph("""
    In-band SQL injection is the most common and straightforward attack. The attacker uses the same
    communication channel to launch the attack and gather results. Error-based SQL injection extracts
    information from database error messages. Union-based SQL injection uses the UNION SQL operator
    to combine results from multiple queries.
    """, styles['BodyText']))

    content.append(Paragraph("Blind SQL Injection", styles['SubSection']))

    content.append(Paragraph("""
    When an application is vulnerable to SQL injection but its HTTP responses do not contain query
    results or database errors, attackers use blind techniques. Boolean-based blind injection sends
    queries that return different responses depending on whether the condition is true or false.
    Time-based blind injection uses database functions that cause delays to infer information.
    """, styles['BodyText']))

    content.append(Paragraph("Out-of-Band SQL Injection", styles['SubSection']))

    content.append(Paragraph("""
    Out-of-band techniques are used when the attacker cannot use the same channel to launch the attack
    and gather results. This relies on features like DNS or HTTP requests that the database server can
    make to external systems controlled by the attacker.
    """, styles['BodyText']))

    content.append(Paragraph("4.3 Prevention Techniques", styles['SectionTitle']))

    content.append(Paragraph("Parameterized Queries", styles['SubSection']))

    content.append(Paragraph("""
    The primary defense against SQL injection is parameterized queries (also called prepared statements).
    With parameterized queries, the SQL code is defined first with placeholders for parameters, and user
    input is then bound to these parameters. The database treats the parameters as data, not as SQL code.
    """, styles['BodyText']))

    content.append(Paragraph("Secure Implementation Example (Python):", styles['SubSection']))

    content.append(Paragraph("""
    cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
    """, styles['CodeBlock']))

    content.append(Paragraph("Stored Procedures", styles['SubSection']))

    content.append(Paragraph("""
    Stored procedures can provide protection when implemented correctly. However, stored procedures can
    still be vulnerable if they dynamically construct SQL queries within the procedure. The safest
    approach combines stored procedures with parameterized calls.
    """, styles['BodyText']))

    content.append(Paragraph("Input Validation", styles['SubSection']))

    content.append(Paragraph("""
    While not a complete defense alone, input validation adds a layer of protection. Whitelist validation
    ensures input matches expected patterns. For numeric fields, verify the input is actually a number.
    For constrained values like status codes, verify against a list of valid options.
    """, styles['BodyText']))

    content.append(Paragraph("Principle of Least Privilege", styles['SubSection']))

    content.append(Paragraph("""
    Database accounts used by web applications should have minimal privileges. A read-only operation
    should use a connection with only SELECT privileges. Administrative functions should use separate,
    more restricted connections. This limits damage if SQL injection is successful.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 5: XSS ====================
    content.append(Paragraph("CHAPTER 5", styles['Subtitle']))
    content.append(Paragraph("Cross-Site Scripting (XSS)", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Cross-Site Scripting (XSS) is a client-side code injection attack that allows attackers to execute
    malicious scripts in victims' browsers. XSS vulnerabilities occur when applications include untrusted
    data in web pages without proper validation or escaping. These attacks can steal session cookies,
    capture keystrokes, redirect users to malicious sites, and perform actions on behalf of users.
    """, styles['BodyText']))

    content.append(Paragraph("5.1 Types of XSS Attacks", styles['SectionTitle']))

    content.append(Paragraph("Reflected XSS", styles['SubSection']))

    content.append(Paragraph("""
    Reflected XSS (also called non-persistent XSS) occurs when user input is immediately returned by the
    application in an error message, search result, or other response that includes the input as part of
    the page. The malicious script is not stored on the server; instead, it is delivered through a
    specially crafted link that the victim clicks.
    """, styles['BodyText']))

    content.append(Paragraph("""
    For example, if a search page displays the search term in results without encoding, an attacker can
    craft a URL containing JavaScript. When a victim clicks this link, the script executes in their
    browser with access to their session.
    """, styles['BodyText']))

    content.append(Paragraph("Stored XSS", styles['SubSection']))

    content.append(Paragraph("""
    Stored XSS (persistent XSS) occurs when the malicious script is permanently stored on the target
    server, such as in a database, message forum, comment field, or visitor log. Every user who views
    the infected content becomes a victim without needing to click a malicious link.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Stored XSS is particularly dangerous because it affects all users who access the compromised content.
    A single stored XSS vulnerability in a popular feature can compromise thousands or millions of users.
    """, styles['BodyText']))

    content.append(Paragraph("DOM-Based XSS", styles['SubSection']))

    content.append(Paragraph("""
    DOM-based XSS occurs when the vulnerability exists in client-side code rather than server-side code.
    The malicious payload is executed as a result of modifying the DOM environment in the victim's browser.
    The page itself does not change, but client-side code runs differently due to malicious modifications
    to the DOM.
    """, styles['BodyText']))

    content.append(Paragraph("""
    These attacks are harder to detect because the payload may not pass through the server at all.
    Vulnerable JavaScript that uses document.location, document.URL, or document.referrer without
    validation can be exploited.
    """, styles['BodyText']))

    content.append(Paragraph("5.2 Impact of XSS Attacks", styles['SectionTitle']))

    content.append(Paragraph("""
    XSS attacks can have severe consequences including session hijacking by stealing session cookies,
    credential theft by capturing login form inputs, defacement by modifying page content, malware
    distribution by redirecting to exploit sites, and phishing by displaying fake login forms.
    """, styles['BodyText']))

    content.append(Paragraph("5.3 Prevention Strategies", styles['SectionTitle']))

    content.append(Paragraph("Output Encoding", styles['SubSection']))

    content.append(Paragraph("""
    The primary defense against XSS is context-appropriate output encoding. Data must be encoded based
    on where it appears in the HTML document. HTML entity encoding for HTML content, JavaScript encoding
    for JavaScript contexts, URL encoding for URL parameters, and CSS encoding for style contexts all
    use different encoding rules.
    """, styles['BodyText']))

    content.append(Paragraph("Content Security Policy", styles['SubSection']))

    content.append(Paragraph("""
    Content Security Policy (CSP) is an HTTP header that helps prevent XSS by specifying which sources
    of content are allowed. A strict CSP can block inline scripts, require all scripts to be loaded from
    specific domains, and disable dangerous functions like eval(). While CSP is not a complete solution,
    it provides significant defense-in-depth.
    """, styles['BodyText']))

    content.append(Paragraph("Example CSP Header:", styles['SubSection']))

    content.append(Paragraph("""
    Content-Security-Policy: default-src 'self'; script-src 'self' https://trusted.cdn.com; style-src 'self' 'unsafe-inline'
    """, styles['CodeBlock']))

    content.append(Paragraph("Input Validation", styles['SubSection']))

    content.append(Paragraph("""
    While output encoding is the primary defense, input validation provides an additional layer. Reject
    input that contains unexpected characters where possible. Use allowlists rather than blocklists
    since it is easier to define what should be allowed than to anticipate all malicious patterns.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 6: CSRF ====================
    content.append(Paragraph("CHAPTER 6", styles['Subtitle']))
    content.append(Paragraph("Cross-Site Request Forgery (CSRF)", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Cross-Site Request Forgery (CSRF) is an attack that forces authenticated users to submit unwanted
    requests to a web application. Unlike XSS, which exploits the user's trust in a website, CSRF
    exploits the website's trust in the user's browser. A successful CSRF attack can force the user
    to perform state-changing requests like transferring funds, changing email addresses, or modifying
    account settings.
    """, styles['BodyText']))

    content.append(Paragraph("6.1 How CSRF Works", styles['SectionTitle']))

    content.append(Paragraph("""
    CSRF attacks work because browsers automatically include authentication credentials (cookies, HTTP
    authentication, client-side SSL certificates) with every request to a website. If a user is
    authenticated to a banking site and visits a malicious page, that page can trigger requests to
    the banking site that include the user's session cookie.
    """, styles['BodyText']))

    content.append(Paragraph("""
    The attack typically requires the victim to be authenticated to the target site. The attacker
    crafts a request that performs some action and tricks the victim into triggering that request.
    This can be done through a malicious link, hidden image tag, or JavaScript that submits a form.
    """, styles['BodyText']))

    content.append(Paragraph("Example CSRF Attack:", styles['SubSection']))

    content.append(Paragraph("""
    An attacker creates a page with a hidden form that transfers money:
    """, styles['BodyText']))

    content.append(Paragraph("""
    &lt;form action="https://bank.com/transfer" method="POST"&gt;
      &lt;input type="hidden" name="amount" value="10000"&gt;
      &lt;input type="hidden" name="to" value="attacker-account"&gt;
    &lt;/form&gt;
    &lt;script&gt;document.forms[0].submit();&lt;/script&gt;
    """, styles['CodeBlock']))

    content.append(Paragraph("6.2 Prevention Techniques", styles['SectionTitle']))

    content.append(Paragraph("Synchronizer Token Pattern", styles['SubSection']))

    content.append(Paragraph("""
    The most common CSRF defense is the synchronizer token pattern. The server generates a unique,
    unpredictable token for each session or request. This token is included in the page as a hidden
    form field and must be submitted with each request. The server validates the token before
    processing the request. Attackers cannot forge requests because they cannot obtain the token value.
    """, styles['BodyText']))

    content.append(Paragraph("Double Submit Cookie", styles['SubSection']))

    content.append(Paragraph("""
    When server-side state is difficult to maintain, the double submit cookie pattern can be used.
    A random value is stored in a cookie and also included as a request parameter. The server
    verifies that both values match. Attackers cannot read cookie values from the target domain
    due to same-origin policy restrictions.
    """, styles['BodyText']))

    content.append(Paragraph("SameSite Cookie Attribute", styles['SubSection']))

    content.append(Paragraph("""
    The SameSite cookie attribute provides browser-level CSRF protection. When set to 'Strict', cookies
    are only sent with requests originating from the same site. When set to 'Lax', cookies are sent
    with top-level navigations and GET requests from other sites but not with other cross-site requests.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Set-Cookie: session=abc123; SameSite=Strict; Secure; HttpOnly
    """, styles['CodeBlock']))

    content.append(Paragraph("6.3 Additional Considerations", styles['SectionTitle']))

    content.append(Paragraph("""
    CSRF tokens should be tied to user sessions and regenerated when the session changes. Tokens should
    be cryptographically random and sufficiently long to prevent guessing. AJAX requests can use custom
    headers as an alternative defense since cross-origin requests with custom headers trigger CORS
    preflight checks.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 7: AUTHENTICATION ====================
    content.append(Paragraph("CHAPTER 7", styles['Subtitle']))
    content.append(Paragraph("Authentication Security", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Authentication is the process of verifying that a user is who they claim to be. As the gateway to
    protected resources, authentication mechanisms are primary targets for attackers. Implementing
    strong authentication is fundamental to website security.
    """, styles['BodyText']))

    content.append(Paragraph("7.1 Password Security", styles['SectionTitle']))

    content.append(Paragraph("Password Storage", styles['SubSection']))

    content.append(Paragraph("""
    Passwords must never be stored in plain text. They should be hashed using a slow, salted hashing
    algorithm designed for passwords. Bcrypt, scrypt, and Argon2 are recommended algorithms. These
    algorithms are intentionally slow to make brute force attacks impractical and include built-in
    salting to prevent rainbow table attacks.
    """, styles['BodyText']))

    content.append(Paragraph("""
    MD5 and SHA-1 should never be used for password hashing. Even SHA-256 is not recommended because
    it is too fast, allowing attackers to test billions of password guesses per second. Password-specific
    algorithms include a work factor that can be adjusted as hardware improves.
    """, styles['BodyText']))

    content.append(Paragraph("Password Requirements", styles['SubSection']))

    content.append(Paragraph("""
    Modern password guidance has evolved from complex composition rules to emphasizing length. NIST
    guidelines recommend allowing passwords up to 64 characters, checking passwords against breach
    databases, not requiring periodic password changes (unless there is evidence of compromise), and
    avoiding composition rules that reduce password space.
    """, styles['BodyText']))

    content.append(Paragraph("7.2 Multi-Factor Authentication", styles['SectionTitle']))

    content.append(Paragraph("""
    Multi-factor authentication (MFA) requires users to provide two or more verification factors.
    These factors typically fall into three categories: something you know (password), something you
    have (phone, hardware token), and something you are (biometrics).
    """, styles['BodyText']))

    content.append(Paragraph("""
    SMS-based OTP, while better than password alone, is vulnerable to SIM swapping and interception.
    Time-based One-Time Passwords (TOTP) using authenticator apps are more secure. Hardware security
    keys using FIDO2/WebAuthn provide the strongest protection against phishing.
    """, styles['BodyText']))

    content.append(Paragraph("7.3 Brute Force Protection", styles['SectionTitle']))

    content.append(Paragraph("""
    Applications must protect against brute force attacks that attempt to guess credentials. Rate
    limiting should restrict the number of login attempts from a single source. Account lockout
    policies temporarily or permanently lock accounts after failed attempts. CAPTCHA can help
    distinguish humans from automated attacks.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Care must be taken that brute force protections do not enable denial-of-service attacks against
    legitimate users. Progressive delays and lockout durations help balance security with usability.
    """, styles['BodyText']))

    content.append(Paragraph("7.4 Credential Recovery", styles['SectionTitle']))

    content.append(Paragraph("""
    Password reset mechanisms are often the weakest link in authentication. Security questions are
    particularly problematic because answers are often guessable or publicly available. Reset tokens
    should be random, time-limited, single-use, and delivered over secure channels.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Email-based password reset should use tokens rather than temporary passwords. The token should
    expire after a short period (typically 15-60 minutes) and become invalid after use. Users should
    be notified when password changes occur.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 8: SESSION MANAGEMENT ====================
    content.append(Paragraph("CHAPTER 8", styles['Subtitle']))
    content.append(Paragraph("Session Management", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    HTTP is a stateless protocol, meaning each request is independent. Sessions allow web applications
    to maintain state across multiple requests. Secure session management is critical because session
    tokens effectively become temporary credentials that authenticate users.
    """, styles['BodyText']))

    content.append(Paragraph("8.1 Session Token Security", styles['SectionTitle']))

    content.append(Paragraph("Token Generation", styles['SubSection']))

    content.append(Paragraph("""
    Session tokens must be generated using cryptographically secure random number generators. The token
    should be long enough to resist brute force attacks; 128 bits of entropy is typically recommended.
    Tokens should not contain any user data or be predictable based on user information.
    """, styles['BodyText']))

    content.append(Paragraph("Cookie Security Attributes", styles['SubSection']))

    content.append(Paragraph("""
    Session cookies should include security attributes that limit exposure. The Secure attribute ensures
    cookies are only transmitted over HTTPS. The HttpOnly attribute prevents JavaScript access, protecting
    against XSS-based session theft. The SameSite attribute provides CSRF protection.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Set-Cookie: session=token; Secure; HttpOnly; SameSite=Strict; Path=/
    """, styles['CodeBlock']))

    content.append(Paragraph("8.2 Session Lifecycle", styles['SectionTitle']))

    content.append(Paragraph("Session Creation", styles['SubSection']))

    content.append(Paragraph("""
    A new session should be created upon successful authentication. Critically, any pre-authentication
    session token should be replaced with a new token after login. This prevents session fixation attacks
    where an attacker sets a known session ID before the user authenticates.
    """, styles['BodyText']))

    content.append(Paragraph("Session Timeout", styles['SubSection']))

    content.append(Paragraph("""
    Sessions should expire after a period of inactivity (idle timeout) and after a maximum lifetime
    (absolute timeout) regardless of activity. Typical idle timeouts range from 15 to 30 minutes for
    sensitive applications. Users should be warned before timeout and given the option to extend.
    """, styles['BodyText']))

    content.append(Paragraph("Session Termination", styles['SubSection']))

    content.append(Paragraph("""
    When users log out, the session must be properly invalidated on the server. Simply clearing the
    client-side cookie is insufficient because an attacker who captured the token could still use it.
    The server should maintain a session store and remove the session upon logout.
    """, styles['BodyText']))

    content.append(Paragraph("8.3 Additional Protections", styles['SectionTitle']))

    content.append(Paragraph("""
    Binding sessions to additional factors can provide defense in depth. Session tokens can be tied to
    the client's IP address, user agent, or TLS session. While these measures can cause issues with
    legitimate IP changes, they raise the bar for session hijacking attacks.
    """, styles['BodyText']))

    content.append(Paragraph("""
    For high-security applications, consider requiring re-authentication for sensitive operations like
    changing passwords, viewing payment information, or modifying account settings. This protects
    against session hijacking for critical functions.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 9: ACCESS CONTROL ====================
    content.append(Paragraph("CHAPTER 9", styles['Subtitle']))
    content.append(Paragraph("Access Control and Authorization", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Access control determines what authenticated users are allowed to do. While authentication verifies
    identity, authorization enforces permissions. Broken access control is now the number one web
    application security risk according to OWASP, making proper implementation critical.
    """, styles['BodyText']))

    content.append(Paragraph("9.1 Access Control Models", styles['SectionTitle']))

    content.append(Paragraph("Role-Based Access Control (RBAC)", styles['SubSection']))

    content.append(Paragraph("""
    RBAC assigns permissions to roles, and roles are assigned to users. This model simplifies
    administration because permissions are managed at the role level rather than for individual users.
    Common roles include administrator, manager, user, and guest, each with different permission sets.
    """, styles['BodyText']))

    content.append(Paragraph("Attribute-Based Access Control (ABAC)", styles['SubSection']))

    content.append(Paragraph("""
    ABAC evaluates attributes of users, resources, and the environment to make access decisions.
    This model is more flexible than RBAC, allowing rules like "users can only access documents in
    their department during business hours." ABAC can express complex policies but requires more
    sophisticated implementation.
    """, styles['BodyText']))

    content.append(Paragraph("9.2 Common Access Control Vulnerabilities", styles['SectionTitle']))

    content.append(Paragraph("Insecure Direct Object References", styles['SubSection']))

    content.append(Paragraph("""
    Insecure Direct Object References (IDOR) occur when applications expose internal implementation
    objects like database keys in URLs or form parameters. If access control is not properly enforced,
    users can manipulate these references to access unauthorized resources. Changing /user/123/profile
    to /user/124/profile should not grant access to another user's profile.
    """, styles['BodyText']))

    content.append(Paragraph("Missing Function-Level Access Control", styles['SubSection']))

    content.append(Paragraph("""
    Applications sometimes rely on hiding links or URLs to restrict access to administrative functions.
    This security-through-obscurity approach fails because attackers can discover or guess hidden URLs.
    Access control must be enforced on the server for every function, regardless of how the user
    arrived at that function.
    """, styles['BodyText']))

    content.append(Paragraph("9.3 Implementation Best Practices", styles['SectionTitle']))

    content.append(Paragraph("""
    Access control should be centralized in a single component rather than scattered throughout the
    application. This makes the system easier to audit, test, and maintain. The authorization component
    should deny access by default, requiring explicit grants for each protected resource.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Access control decisions should be made on the server, never trusting client-side checks. The
    application should verify authorization for every request, not just when generating the user
    interface. Audit logging should record access control decisions, especially failures, to detect
    potential attacks.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 10: SECURITY HEADERS ====================
    content.append(Paragraph("CHAPTER 10", styles['Subtitle']))
    content.append(Paragraph("Security Headers", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    HTTP security headers provide an additional layer of defense by instructing browsers on how to
    handle content and connections. Properly configured security headers can prevent entire classes
    of attacks with minimal implementation effort.
    """, styles['BodyText']))

    content.append(Paragraph("10.1 Essential Security Headers", styles['SectionTitle']))

    content.append(Paragraph("Content-Security-Policy", styles['SubSection']))

    content.append(Paragraph("""
    Content Security Policy (CSP) is one of the most powerful security headers. It specifies valid
    sources for various content types, helping prevent XSS and data injection attacks. A well-configured
    CSP can block inline scripts, restrict script sources, prevent framing, and disable dangerous
    features like eval().
    """, styles['BodyText']))

    content.append(Paragraph("""
    Content-Security-Policy: default-src 'self'; script-src 'self' https://cdn.example.com;
    style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; frame-ancestors 'none'
    """, styles['CodeBlock']))

    content.append(Paragraph("Strict-Transport-Security", styles['SubSection']))

    content.append(Paragraph("""
    HTTP Strict Transport Security (HSTS) tells browsers to only access the site over HTTPS. This
    prevents downgrade attacks and cookie hijacking over insecure connections. The includeSubDomains
    directive extends protection to all subdomains. Preloading registers the domain with browsers'
    built-in HSTS list.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Strict-Transport-Security: max-age=31536000; includeSubDomains; preload
    """, styles['CodeBlock']))

    content.append(Paragraph("X-Content-Type-Options", styles['SubSection']))

    content.append(Paragraph("""
    This header prevents browsers from MIME-sniffing a response away from the declared content type.
    Without it, browsers might interpret a file as a different type than intended, potentially executing
    malicious content.
    """, styles['BodyText']))

    content.append(Paragraph("""
    X-Content-Type-Options: nosniff
    """, styles['CodeBlock']))

    content.append(Paragraph("X-Frame-Options", styles['SubSection']))

    content.append(Paragraph("""
    X-Frame-Options prevents clickjacking by controlling whether the page can be displayed in frames.
    DENY prevents all framing, while SAMEORIGIN allows framing only by the same origin. This header
    is being superseded by CSP's frame-ancestors directive but remains important for older browser
    support.
    """, styles['BodyText']))

    content.append(Paragraph("""
    X-Frame-Options: DENY
    """, styles['CodeBlock']))

    content.append(Paragraph("10.2 Additional Headers", styles['SectionTitle']))

    content.append(Paragraph("""
    Referrer-Policy controls how much referrer information is sent with requests. Permissions-Policy
    (formerly Feature-Policy) controls access to browser features like camera, microphone, and
    geolocation. X-XSS-Protection, while deprecated in modern browsers, may still provide protection
    for older browsers.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 11: HTTPS AND TLS ====================
    content.append(Paragraph("CHAPTER 11", styles['Subtitle']))
    content.append(Paragraph("HTTPS and TLS Configuration", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Transport Layer Security (TLS) provides encryption, authentication, and integrity for data in
    transit. HTTPS (HTTP over TLS) is essential for protecting sensitive communications between
    browsers and web servers. Proper TLS configuration is critical for security.
    """, styles['BodyText']))

    content.append(Paragraph("11.1 TLS Fundamentals", styles['SectionTitle']))

    content.append(Paragraph("""
    TLS establishes a secure connection through a handshake process. The client and server negotiate
    which TLS version and cipher suite to use. The server provides its certificate, which the client
    validates against trusted certificate authorities. A shared secret is established for encrypting
    subsequent communications.
    """, styles['BodyText']))

    content.append(Paragraph("11.2 Certificate Management", styles['SectionTitle']))

    content.append(Paragraph("""
    TLS certificates verify server identity and enable encryption. Certificates should be obtained
    from trusted Certificate Authorities (CAs). Let's Encrypt provides free, automated certificates.
    Certificates have expiration dates and must be renewed before expiry to prevent service disruption
    and security warnings.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Certificate best practices include using 2048-bit or larger RSA keys (or ECDSA equivalents),
    including all necessary hostnames in Subject Alternative Names (SANs), implementing Certificate
    Transparency (CT) logging, and monitoring for unauthorized certificates through CAA records.
    """, styles['BodyText']))

    content.append(Paragraph("11.3 Protocol and Cipher Configuration", styles['SectionTitle']))

    content.append(Paragraph("""
    Only TLS 1.2 and TLS 1.3 should be enabled. Older versions (SSL 3.0, TLS 1.0, TLS 1.1) have known
    vulnerabilities and are deprecated. TLS 1.3 offers improved security and performance with a
    simplified handshake and the removal of obsolete cryptographic algorithms.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Cipher suite selection should prioritize forward secrecy (ECDHE, DHE key exchanges), strong
    encryption (AES-GCM, ChaCha20-Poly1305), and authenticated encryption. Weak ciphers including
    RC4, DES, 3DES, and export-grade ciphers must be disabled.
    """, styles['BodyText']))

    content.append(Paragraph("Recommended Cipher Suite (TLS 1.2):", styles['SubSection']))

    content.append(Paragraph("""
    TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
    TLS_ECDHE_RSA_WITH_AES_128_GCM_SHA256
    TLS_ECDHE_RSA_WITH_CHACHA20_POLY1305_SHA256
    """, styles['CodeBlock']))

    content.append(Paragraph("11.4 HTTPS Best Practices", styles['SectionTitle']))

    content.append(Paragraph("""
    All pages should be served over HTTPS, not just login or payment pages. HTTP should redirect to
    HTTPS using 301 permanent redirects. HSTS headers ensure browsers always use HTTPS. Mixed content
    (loading HTTP resources on HTTPS pages) should be eliminated as it undermines security.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 12: INPUT VALIDATION ====================
    content.append(Paragraph("CHAPTER 12", styles['Subtitle']))
    content.append(Paragraph("Input Validation and Sanitization", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Input validation is the practice of ensuring that user input meets expected criteria before
    processing. Since user input is the primary vector for attacks, robust input handling is
    fundamental to web security. This chapter covers validation strategies and implementation.
    """, styles['BodyText']))

    content.append(Paragraph("12.1 Validation Approaches", styles['SectionTitle']))

    content.append(Paragraph("Allowlist Validation", styles['SubSection']))

    content.append(Paragraph("""
    Allowlist (whitelist) validation accepts only input that matches known good patterns. This is
    the preferred approach because it is easier to define what is acceptable than to anticipate all
    possible malicious inputs. For example, a phone number field might only accept digits and
    specific formatting characters.
    """, styles['BodyText']))

    content.append(Paragraph("Blocklist Validation", styles['SubSection']))

    content.append(Paragraph("""
    Blocklist (blacklist) validation rejects input containing known bad patterns. This approach is
    inherently weaker because it requires predicting all attack variations. Attackers can often
    bypass blocklists through encoding, case variations, or novel attack patterns. Blocklists
    should only supplement allowlist validation.
    """, styles['BodyText']))

    content.append(Paragraph("12.2 Validation by Data Type", styles['SectionTitle']))

    content.append(Paragraph("""
    Different data types require different validation strategies. Numeric fields should verify the
    value is actually a number within expected ranges. Email addresses should match valid email
    patterns. Dates should be valid and within reasonable ranges. URLs should use allowed protocols
    and domains.
    """, styles['BodyText']))

    content.append(Paragraph("""
    File uploads are particularly dangerous and require extensive validation. Verify file type using
    content analysis, not just file extension. Limit file sizes. Store uploads outside the web root.
    Rename files to prevent path traversal. Consider malware scanning for uploaded files.
    """, styles['BodyText']))

    content.append(Paragraph("12.3 Server-Side vs Client-Side Validation", styles['SectionTitle']))

    content.append(Paragraph("""
    Client-side validation improves user experience by providing immediate feedback but provides no
    security. Attackers can bypass client-side validation by disabling JavaScript, modifying requests,
    or using tools like intercepting proxies. All validation must be performed server-side.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Client-side validation should duplicate server-side rules for usability. The server should never
    trust that client-side validation occurred. Defense-in-depth means implementing validation at
    multiple layers, but security enforcement happens only on the server.
    """, styles['BodyText']))

    content.append(Paragraph("12.4 Encoding and Sanitization", styles['SectionTitle']))

    content.append(Paragraph("""
    While validation rejects bad input, encoding and sanitization transform input to be safe.
    Context-appropriate encoding (HTML, JavaScript, URL, SQL) converts special characters to safe
    representations. Sanitization removes or modifies dangerous elements from input, such as stripping
    HTML tags from user comments.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 13: SECURE CODING ====================
    content.append(Paragraph("CHAPTER 13", styles['Subtitle']))
    content.append(Paragraph("Secure Coding Practices", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Secure coding practices integrate security into the software development process. Rather than
    treating security as an afterthought, these practices help developers build applications that
    resist attacks from the start. This chapter outlines key principles and practices.
    """, styles['BodyText']))

    content.append(Paragraph("13.1 Secure Development Principles", styles['SectionTitle']))

    content.append(Paragraph("Fail Securely", styles['SubSection']))

    content.append(Paragraph("""
    Applications should fail in a way that maintains security. Error handling should not reveal
    sensitive information about the system. When errors occur, the application should default to
    denying access rather than granting it. Exception handling should be comprehensive to prevent
    unexpected application states.
    """, styles['BodyText']))

    content.append(Paragraph("Minimize Attack Surface", styles['SubSection']))

    content.append(Paragraph("""
    Attack surface is the sum of all points where an attacker can interact with the application.
    Reducing attack surface means removing unnecessary features, disabling unused protocols, closing
    unneeded ports, and limiting exposed functionality. Every input point and feature represents
    potential risk.
    """, styles['BodyText']))

    content.append(Paragraph("Don't Trust User Input", styles['SubSection']))

    content.append(Paragraph("""
    All user input should be treated as potentially malicious. This includes obvious inputs like
    form fields but also headers, cookies, file names, and any data originating from outside the
    trusted system boundary. Defense measures should assume the worst about input data.
    """, styles['BodyText']))

    content.append(Paragraph("13.2 Language-Specific Security", styles['SectionTitle']))

    content.append(Paragraph("""
    Different programming languages have different security characteristics. Static typing can
    prevent certain classes of errors. Memory-safe languages eliminate buffer overflows. Each
    language ecosystem has security-focused libraries and frameworks that should be utilized.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Developers should understand security features and pitfalls of their specific languages. Use
    language-native security functions rather than implementing cryptography or encoding manually.
    Keep runtime environments and dependencies updated to receive security patches.
    """, styles['BodyText']))

    content.append(Paragraph("13.3 Secure Dependencies", styles['SectionTitle']))

    content.append(Paragraph("""
    Third-party libraries and frameworks can introduce vulnerabilities. Maintain an inventory of
    all dependencies including transitive dependencies. Monitor for vulnerability disclosures
    affecting used components. Use tools like Dependabot, Snyk, or OWASP Dependency-Check to
    automate vulnerability detection.
    """, styles['BodyText']))

    content.append(Paragraph("""
    When selecting dependencies, consider the project's maintenance status, security track record,
    and community support. Prefer well-established libraries with active development. Pin dependency
    versions and verify integrity using checksums or signatures.
    """, styles['BodyText']))

    content.append(Paragraph("13.4 Code Review for Security", styles['SectionTitle']))

    content.append(Paragraph("""
    Security-focused code review examines changes for potential vulnerabilities. Reviewers should
    look for injection flaws, authentication issues, access control problems, and cryptographic
    weaknesses. Automated static analysis tools can assist by flagging potential issues for human
    review.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 14: SECURITY TESTING ====================
    content.append(Paragraph("CHAPTER 14", styles['Subtitle']))
    content.append(Paragraph("Security Testing Methodologies", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Security testing identifies vulnerabilities before attackers can exploit them. A comprehensive
    testing program combines multiple approaches including automated scanning, manual testing, and
    code analysis. This chapter covers essential security testing methodologies.
    """, styles['BodyText']))

    content.append(Paragraph("14.1 Static Application Security Testing (SAST)", styles['SectionTitle']))

    content.append(Paragraph("""
    Static analysis examines source code without executing it. SAST tools identify potential
    vulnerabilities by analyzing code patterns, data flows, and configuration. This approach can
    find issues early in development before code reaches production.
    """, styles['BodyText']))

    content.append(Paragraph("""
    SAST tools can detect SQL injection, XSS, hardcoded credentials, and many other vulnerability
    types. They produce false positives that require manual review but provide valuable coverage
    of large codebases. Popular SAST tools include SonarQube, Checkmarx, and Fortify.
    """, styles['BodyText']))

    content.append(Paragraph("14.2 Dynamic Application Security Testing (DAST)", styles['SectionTitle']))

    content.append(Paragraph("""
    Dynamic analysis tests running applications by sending requests and analyzing responses. DAST
    tools crawl applications and probe inputs for vulnerabilities. This approach finds issues
    related to deployment configuration and runtime behavior that static analysis cannot detect.
    """, styles['BodyText']))

    content.append(Paragraph("""
    DAST tools include OWASP ZAP, Burp Suite, and commercial scanners. They simulate attacker
    behavior by testing inputs with malicious payloads. Results require validation as automated
    scanners produce both false positives and false negatives.
    """, styles['BodyText']))

    content.append(Paragraph("14.3 Penetration Testing", styles['SectionTitle']))

    content.append(Paragraph("""
    Penetration testing simulates real-world attacks by skilled security professionals. Testers
    attempt to exploit vulnerabilities to demonstrate actual risk. Unlike automated scanning,
    penetration testing applies human creativity and can chain multiple issues into complex attacks.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Penetration tests should be conducted by qualified professionals following a defined scope and
    rules of engagement. Results should prioritize findings by risk and include remediation guidance.
    Regular penetration testing validates other security controls and identifies gaps.
    """, styles['BodyText']))

    content.append(Paragraph("14.4 Bug Bounty Programs", styles['SectionTitle']))

    content.append(Paragraph("""
    Bug bounty programs invite security researchers to find and report vulnerabilities in exchange
    for rewards. These programs leverage a diverse community of testers with varied skills and
    perspectives. Platforms like HackerOne and Bugcrowd help organizations manage bug bounty programs.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Effective bug bounty programs define clear scope and rules, provide responsive triaging, and
    offer fair compensation. They complement rather than replace formal security testing. The
    external perspective often identifies issues internal teams miss.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 15: INCIDENT RESPONSE ====================
    content.append(Paragraph("CHAPTER 15", styles['Subtitle']))
    content.append(Paragraph("Incident Response", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Despite best efforts, security incidents will occur. Incident response is the process of
    detecting, containing, and recovering from security breaches. A well-prepared incident response
    capability minimizes damage and accelerates recovery.
    """, styles['BodyText']))

    content.append(Paragraph("15.1 Preparation", styles['SectionTitle']))

    content.append(Paragraph("""
    Preparation is the foundation of effective incident response. Organizations should establish
    an incident response team with defined roles and responsibilities. Create incident response
    plans documenting procedures for different incident types. Conduct tabletop exercises to
    practice response procedures and identify gaps.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Ensure logging and monitoring systems are in place to detect incidents. Maintain current
    contact information for team members, vendors, and relevant authorities. Prepare communication
    templates for notifying stakeholders, customers, and regulators.
    """, styles['BodyText']))

    content.append(Paragraph("15.2 Detection and Analysis", styles['SectionTitle']))

    content.append(Paragraph("""
    Incidents may be detected through security monitoring, user reports, external notifications,
    or automated alerts. Initial analysis determines whether an event is actually a security
    incident, assesses severity, and identifies affected systems.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Documentation is critical during analysis. Record all observations, actions taken, and
    decisions made with timestamps. This information supports investigation, remediation, and
    post-incident review. Preserve evidence by making copies before making changes.
    """, styles['BodyText']))

    content.append(Paragraph("15.3 Containment and Eradication", styles['SectionTitle']))

    content.append(Paragraph("""
    Containment prevents further damage while investigation continues. Short-term containment
    might involve isolating affected systems from the network. Long-term containment implements
    temporary fixes that allow safe continued operation.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Eradication removes the threat from the environment. This includes removing malware, closing
    exploited vulnerabilities, resetting compromised credentials, and patching systems. Thorough
    eradication prevents recurrence of the same incident.
    """, styles['BodyText']))

    content.append(Paragraph("15.4 Recovery and Lessons Learned", styles['SectionTitle']))

    content.append(Paragraph("""
    Recovery restores systems to normal operation. Verify systems are clean before returning to
    production. Monitor recovered systems closely for signs of continued compromise. Gradually
    relax containment measures while maintaining vigilance.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Post-incident review analyzes what happened, why, and how to prevent similar incidents.
    Document lessons learned and update procedures accordingly. Share appropriate information
    with the security community to help others.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 16: COMPLIANCE ====================
    content.append(Paragraph("CHAPTER 16", styles['Subtitle']))
    content.append(Paragraph("Compliance and Regulations", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    Many industries and jurisdictions have regulatory requirements for web security. Compliance
    with these regulations is both a legal obligation and a framework for security practices.
    This chapter covers major regulations affecting web applications.
    """, styles['BodyText']))

    content.append(Paragraph("16.1 General Data Protection Regulation (GDPR)", styles['SectionTitle']))

    content.append(Paragraph("""
    GDPR is the European Union's comprehensive data protection regulation. It applies to any
    organization processing personal data of EU residents, regardless of where the organization
    is located. Key requirements include obtaining valid consent, implementing data protection
    by design, maintaining records of processing activities, and reporting breaches within 72 hours.
    """, styles['BodyText']))

    content.append(Paragraph("""
    GDPR grants individuals rights including access to their data, correction of inaccurate data,
    erasure (right to be forgotten), data portability, and objection to processing. Penalties for
    non-compliance can reach 4% of annual global revenue or €20 million.
    """, styles['BodyText']))

    content.append(Paragraph("16.2 Payment Card Industry Data Security Standard (PCI DSS)", styles['SectionTitle']))

    content.append(Paragraph("""
    PCI DSS applies to any organization that stores, processes, or transmits payment card data.
    The standard includes 12 main requirements covering network security, data protection,
    vulnerability management, access control, monitoring, and security policies.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Compliance validation ranges from self-assessment questionnaires to external audits depending
    on transaction volume. Organizations must maintain compliance continuously, not just at
    assessment time. Non-compliance can result in fines, increased transaction fees, and loss
    of the ability to process cards.
    """, styles['BodyText']))

    content.append(Paragraph("16.3 Other Regulations", styles['SectionTitle']))

    content.append(Paragraph("""
    The California Consumer Privacy Act (CCPA) and its successor CPRA provide privacy rights for
    California residents. HIPAA governs health information in the United States. SOC 2 provides
    a framework for service organizations. Industry-specific regulations may apply to financial
    services, healthcare, and government contractors.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Organizations should identify all applicable regulations and map security controls to
    regulatory requirements. Many security frameworks like NIST Cybersecurity Framework and
    ISO 27001 provide structures that facilitate multiple compliance objectives.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== CHAPTER 17: BEST PRACTICES ====================
    content.append(Paragraph("CHAPTER 17", styles['Subtitle']))
    content.append(Paragraph("Best Practices Summary", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("""
    This chapter consolidates the key recommendations from throughout this guide into actionable
    best practices. These practices form the foundation of a strong web security program.
    """, styles['BodyText']))

    content.append(Paragraph("17.1 Authentication and Access Control", styles['SectionTitle']))

    content.append(Paragraph("""
    • Implement multi-factor authentication for all users, especially administrators
    • Use strong password hashing (bcrypt, scrypt, or Argon2) with appropriate work factors
    • Enforce rate limiting and account lockout to prevent brute force attacks
    • Implement principle of least privilege for all accounts and services
    • Verify authorization on every request, not just at the user interface
    • Generate new session tokens after authentication to prevent session fixation
    • Set secure cookie attributes (Secure, HttpOnly, SameSite)
    """, styles['BodyText']))

    content.append(Paragraph("17.2 Input and Output Handling", styles['SectionTitle']))

    content.append(Paragraph("""
    • Validate all input on the server side using allowlist validation
    • Use parameterized queries for all database operations
    • Apply context-appropriate output encoding to prevent XSS
    • Implement Content Security Policy headers
    • Sanitize file uploads and store them safely
    • Validate and sanitize data from third-party sources
    """, styles['BodyText']))

    content.append(Paragraph("17.3 Transport and Data Protection", styles['SectionTitle']))

    content.append(Paragraph("""
    • Use TLS 1.2 or higher for all connections
    • Implement HSTS with a long max-age and includeSubDomains
    • Obtain certificates from trusted CAs and monitor expiration
    • Disable weak cipher suites and protocols
    • Encrypt sensitive data at rest using strong algorithms
    • Properly manage cryptographic keys
    """, styles['BodyText']))

    content.append(Paragraph("17.4 Security Headers", styles['SectionTitle']))

    content.append(Paragraph("""
    • Implement a strict Content-Security-Policy
    • Enable Strict-Transport-Security
    • Set X-Content-Type-Options: nosniff
    • Set X-Frame-Options: DENY or use CSP frame-ancestors
    • Configure appropriate Referrer-Policy
    • Use Permissions-Policy to restrict unnecessary features
    """, styles['BodyText']))

    content.append(Paragraph("17.5 Operational Security", styles['SectionTitle']))

    content.append(Paragraph("""
    • Maintain an inventory of all components and dependencies
    • Apply security updates promptly
    • Implement comprehensive logging and monitoring
    • Prepare and test incident response procedures
    • Conduct regular security testing (SAST, DAST, penetration testing)
    • Perform security-focused code reviews
    • Train developers on secure coding practices
    """, styles['BodyText']))

    content.append(Paragraph("17.6 Development Lifecycle", styles['SectionTitle']))

    content.append(Paragraph("""
    • Integrate security into all phases of development
    • Perform threat modeling during design
    • Use secure development frameworks and libraries
    • Automate security testing in CI/CD pipelines
    • Document security requirements and decisions
    • Conduct post-implementation security reviews
    """, styles['BodyText']))

    content.append(Spacer(1, 0.5*inch))

    content.append(Paragraph("Conclusion", styles['SectionTitle']))

    content.append(Paragraph("""
    Website security requires ongoing attention and continuous improvement. Threats evolve, new
    vulnerabilities are discovered, and attack techniques advance. Organizations must stay informed
    about emerging threats and adapt their defenses accordingly.
    """, styles['BodyText']))

    content.append(Paragraph("""
    Security is not a destination but a journey. By implementing the practices outlined in this
    guide and maintaining a security-conscious culture, organizations can significantly reduce
    their risk exposure and protect their users, data, and reputation.
    """, styles['BodyText']))

    content.append(PageBreak())

    # ==================== APPENDIX ====================
    content.append(Paragraph("APPENDIX A", styles['Subtitle']))
    content.append(Paragraph("Security Checklist", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    checklist_items = [
        "Authentication uses multi-factor authentication",
        "Passwords are hashed with bcrypt, scrypt, or Argon2",
        "Session tokens are cryptographically random and sufficient length",
        "Session cookies have Secure, HttpOnly, and SameSite attributes",
        "CSRF tokens are implemented for state-changing operations",
        "All database queries use parameterized statements",
        "User output is context-appropriately encoded",
        "Content Security Policy is implemented",
        "HTTPS is enforced with HSTS",
        "TLS 1.2+ is required with strong cipher suites",
        "Security headers are properly configured",
        "Input validation uses allowlist approach",
        "File uploads are validated and stored securely",
        "Access control is enforced on every request",
        "Error messages do not reveal sensitive information",
        "Logging captures security-relevant events",
        "Dependencies are monitored for vulnerabilities",
        "Security testing is part of the development process",
        "Incident response procedures are documented and tested",
        "Compliance requirements are identified and addressed"
    ]

    for item in checklist_items:
        content.append(Paragraph(f"☐  {item}", styles['BodyText']))

    content.append(PageBreak())

    # ==================== APPENDIX B ====================
    content.append(Paragraph("APPENDIX B", styles['Subtitle']))
    content.append(Paragraph("Recommended Resources", styles['ChapterTitle']))
    content.append(Spacer(1, 0.2*inch))

    content.append(Paragraph("Organizations and Standards Bodies", styles['SectionTitle']))

    content.append(Paragraph("""
    • OWASP (Open Web Application Security Project) - owasp.org
    • NIST (National Institute of Standards and Technology) - nist.gov
    • SANS Institute - sans.org
    • CIS (Center for Internet Security) - cisecurity.org
    • CISA (Cybersecurity and Infrastructure Security Agency) - cisa.gov
    """, styles['BodyText']))

    content.append(Paragraph("Testing Tools", styles['SectionTitle']))

    content.append(Paragraph("""
    • OWASP ZAP - Free web application security scanner
    • Burp Suite - Web vulnerability scanner and proxy
    • Nmap - Network discovery and security auditing
    • SQLMap - Automatic SQL injection detection and exploitation
    • Nikto - Web server scanner
    """, styles['BodyText']))

    content.append(Paragraph("Learning Resources", styles['SectionTitle']))

    content.append(Paragraph("""
    • OWASP WebGoat - Deliberately insecure application for learning
    • PortSwigger Web Security Academy - Free online training
    • HackTheBox - Penetration testing practice platform
    • PentesterLab - Web security training exercises
    • Cybrary - Free cybersecurity training
    """, styles['BodyText']))

    content.append(Paragraph("Documentation and Guides", styles['SectionTitle']))

    content.append(Paragraph("""
    • OWASP Testing Guide - Comprehensive web security testing methodology
    • OWASP Cheat Sheet Series - Quick reference guides for security topics
    • Mozilla Web Security Guidelines - Security best practices for web developers
    • NIST Cybersecurity Framework - Risk management framework
    • CIS Controls - Prioritized security actions
    """, styles['BodyText']))

    content.append(Spacer(1, 1*inch))

    content.append(Paragraph("— End of Document —", styles['Subtitle']))

    return content

def generate_pdf():
    doc = SimpleDocTemplate(
        "/home/user/test/Website_Security_Guide.pdf",
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )

    styles = create_styles()
    content = build_content(styles)

    # Build PDF
    doc.build(content)
    print("PDF generated successfully: Website_Security_Guide.pdf")

if __name__ == "__main__":
    generate_pdf()
