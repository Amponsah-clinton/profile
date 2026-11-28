"""Fallback content when Supabase rows are empty.

This module is also the seed source: `python manage.py seed_content` pushes
everything below into Supabase, so it is the single place to edit site content
outside the dashboard.

Escaping note — some templates render their fields through `|safe` and some do
not. Fields rendered escaped (PROFILE text fields, RESEARCH, EDUCATION,
TEACHING) must use literal Unicode punctuation (– — “ ” ’ &), never HTML
entities, or the entity text shows up verbatim on the page. Fields rendered
with `|safe` (NEWS bodies, publication citations, AWARDS, SERVICE, and the
*_CONTENT custom pages) may carry inline HTML and entities.
"""

PROFILE = {
    'full_name': 'Clinton Amponsah',
    'name_alt': 'Amponsah Clinton',
    'title': 'M.Phil. Candidate in Computer Engineering',
    'department_1': 'Department of Computer & Electrical Engineering',
    'department_2': '',
    'university': 'University of Energy and Natural Resources',
    'address': 'Sunyani, Ghana',
    'office': '',
    'phone': '0556105897',
    'email': 'amponsah.clinton.stu@uenr.edu.gh',
    'photo_url': '',
    'biography': (
        'I am a Computer Engineer whose research sits at the intersection of artificial intelligence and '
        'machine learning, intelligent communication networks and optimization, and wireless '
        'communications and the Internet of Things. My work develops adaptive, secure, and energy-aware '
        'networked systems: systems that hold quality of service under dynamic load, draw less energy, '
        'and remain trustworthy to the people and devices that depend on them.\n\n'
        'I am currently reading for an M.Phil. in Computer Engineering at the University of Energy and '
        'Natural Resources (UENR), Sunyani, Ghana (January 2026 – June 2027). My thesis, “Topology-Aware '
        'Deep Reinforcement Learning for QoS-Constrained Energy-Efficient Traffic Engineering in '
        'Software-Defined Networks,” develops a graph attention-based Double Deep Q-Network (DDQN) '
        'framework that jointly optimizes traffic routing and adaptive link sleep/wake decisions. A '
        'QoS-constrained control mechanism preserves network connectivity, capacity, and service '
        'reliability under dynamic traffic conditions, and the framework is evaluated in OMNeT++ and INET '
        'on net energy savings, throughput, delay, packet loss, link utilization, and generalization to '
        'unseen network topologies.\n\n'
        'Since October 2025 I have been a Researcher and Software Developer at Metascholar Consult '
        'Limited, where I conduct research in artificial intelligence, intelligent systems, and '
        'cybersecurity, and design scalable software and web platforms in Python, Django, and JavaScript. '
        'I previously completed national service as a Teaching and Research Assistant in the IoT & Data '
        'Communication Laboratory at UENR (2023 – 2025), supporting instruction in Computer Literacy, '
        'Information Theory, and Secure Network Systems, and worked as a research intern at HackScience '
        'Technologies, Accra (2022 – 2023), investigating AI-related network attacks and the ethical, '
        'privacy, and security implications of intelligent systems.\n\n'
        'My work appears in the Journal of Electrical Systems and Information Technology, the Journal in '
        'Computer Virology and Hacking Techniques, Discover Robotics, the International Journal of '
        'Computers and Applications, Cyber-Physical Systems, and the International Journal of Smart Grid '
        'and Clean Energy, with papers at the 2026 IEEE Global Emerging Technologies Conference '
        '(IEEE-iGET) and the 2026 International Conference on Emerging Trends in Engineering and '
        'Computing (ETECOM). I serve as a manuscript reviewer for the Journal of Electrical Systems and '
        'Information Technology (Springer Nature) and as a conference peer reviewer for AIBThings 2026. I '
        'also co-founded the Veritas Foundation in Kumasi, through which I support educational mentorship '
        'for underprivileged students. I work in Python, Java, C++, R, JavaScript, MATLAB, and LaTeX, and '
        'simulate networks in OMNeT++ and INET.'
    ),
    'scholar_url': '',
    'linkedin_url': '',
    'github_url': 'https://github.com/Amponsah-clinton',
    'orcid_url': 'https://orcid.org/0009-0006-8414-9794',
    'cv_url': '',
    'cv_filename': '',
    'researchgate_url': '',
    'students_text': '',
    'students_email': '',
}

NEWS = [
    {'event_date': '2026-10-02', 'body': 'Co-authored &ldquo;Who bears the cost of fairness? Empirical evidence from a cross-regional bias detection and mitigation pipeline in machine learning&rdquo; in <em>SAP Social AI</em>, 2, 102.'},
    {'event_date': '2026-10-01', 'body': 'Presented &ldquo;Deep Reinforcement Learning-Based Resource Allocation for mmWave 6G IoT Networks&rdquo; at the 2026 International Conference on Emerging Trends in Engineering and Computing (ETECOM).'},
    {'event_date': '2026-10-01', 'body': 'Co-authored paper &ldquo;Deep Reinforcement Learning for City-Scale Adaptive Traffic Signal Coordination in Mixed Human&ndash;Autonomous Road Networks&rdquo; presented at the 2026 IEEE Global Emerging Technologies Conference (IEEE&ndash;iGET), Irvine, California.'},
    {'event_date': '2026-09-26', 'body': 'Co-authored &ldquo;Runtime detection of attacks and misconfigurations in cloud-native Kubernetes environments using eBPF network telemetry&rdquo; published in the <em>Journal in Computer Virology and Hacking Techniques</em>, 22, Article 89.'},
    {'event_date': '2026-09-01', 'body': 'Served as a conference peer reviewer for the IEEE 4th International Conference on Artificial Intelligence, Blockchain and Internet of Things (AIBThings 2026).'},
    {'event_date': '2026-08-28', 'body': 'Co-authored &ldquo;Hybrid quantum&ndash;classical AI models for secure communications: A systematic review&rdquo; in the <em>Journal of Electrical Systems and Information Technology</em>, 13, Article 86.'},
    {'event_date': '2026-08-24', 'body': 'Co-authored &ldquo;Safety-aware multi-robot coordination in industrial cyber-physical systems using potential fields and handcrafted communication&rdquo; in <em>Discover Robotics</em>, 2, Article 25.'},
    {'event_date': '2026-08-20', 'body': 'Published &ldquo;Performance evaluation of load balancing algorithms in software-defined networks under dynamic traffic conditions&rdquo; in the <em>International Journal of Computers and Applications</em>, 48(9), 730&ndash;747.'},
    {'event_date': '2026-08-16', 'body': 'Co-authored &ldquo;Performance evaluation of post-quantum cryptography in IoT-based cyber-physical systems&rdquo; in <em>Cyber-Physical Systems</em>.'},
    {'event_date': '2026-07-31', 'body': 'Published &ldquo;Toward transparent intrusion detection systems: An explainable AI approach for network security&rdquo; in the <em>Journal of Information Technology, Cybersecurity, and Artificial Intelligence</em>, 3(4), 135&ndash;148.'},
    {'event_date': '2026-07-30', 'body': 'Published &ldquo;Communication-efficient networking for distributed agentic AI: A systematic review of protocols, coordination, latency and energy consumption&rdquo; in <em>Computer Science</em> (Anatolian Science).'},
    {'event_date': '2026-05-01', 'body': 'Received the Graduate Research Excellence Award from the University of Energy and Natural Resources.'},
    {'event_date': '2026-03-01', 'body': 'Co-authored &ldquo;AI-driven demand response management in solar-powered smart grids: A review&rdquo; in the <em>International Journal of Smart Grid and Clean Energy</em>, 15(2), 92&ndash;107.'},
    {'event_date': '2026-02-01', 'body': 'Serving as a manuscript reviewer for the <em>Journal of Electrical Systems and Information Technology</em> (Springer Nature).'},
    {'event_date': '2026-01-01', 'body': 'Began the M.Phil. in Computer Engineering at the University of Energy and Natural Resources, researching topology-aware deep reinforcement learning for energy-efficient traffic engineering in software-defined networks.'},
    {'event_date': '2025-10-01', 'body': 'Joined Metascholar Consult Limited as a Researcher &amp; Software Developer.'},
]

RESEARCH = [
    'Artificial intelligence and machine learning',
    'Intelligent communication networks and optimization',
    'Wireless communications and the Internet of Things',
    'Deep reinforcement learning for network control and optimization',
    'Software-defined networking and intelligent traffic engineering',
    'Energy-efficient and sustainable computing systems',
    'Privacy-preserving and secure computing technologies',
    'Post-quantum and lightweight cryptography',
    'Explainable AI for network security',
]

EDUCATION = [
    {
        'degree': 'M.Phil. in Computer Engineering, January 2026 – June 2027',
        'institution': (
            'University of Energy and Natural Resources, Sunyani, Ghana. Thesis: “Topology-Aware Deep '
            'Reinforcement Learning for QoS-Constrained Energy-Efficient Traffic Engineering in '
            'Software-Defined Networks.” Research focus: deep reinforcement learning, software-defined '
            'networking, intelligent traffic engineering, and energy-efficient network optimization.'
        ),
    },
    {
        'degree': 'B.Sc. in Computer Engineering, September 2019 – April 2023',
        'institution': 'University of Energy and Natural Resources, Sunyani, Ghana',
    },
]

PUBLICATIONS_JOURNAL = [
    {
        'pub_id': 'J1',
        'citation': (
            'Larbi, K., &amp; <strong>Amponsah, C.</strong> (2026). &ldquo;AI-driven demand response '
            'management in solar-powered smart grids: A review,&rdquo; <em>International Journal of Smart '
            'Grid and Clean Energy</em>, 15(2), 92&ndash;107.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.12720/sgce.15.2.92-107', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J2',
        'citation': (
            'Kyiewu, B., <strong>Amponsah, C.</strong>, Odoi, H., Bessa-Simons, L., &amp; Komba, R. (2026). '
            '&ldquo;Hybrid quantum&ndash;classical AI models for secure communications: A systematic '
            'review,&rdquo; <em>Journal of Electrical Systems and Information Technology</em>, 13, '
            'Article 86.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1186/s43067-026-00390-6', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J3',
        'citation': (
            'Kyiewu, B., <strong>Amponsah, C.</strong>, Bessa-Simons, L., Oppong-Asante, A., &amp; Boakye '
            'Yiadom, C. (2026). &ldquo;Safety-aware multi-robot coordination in industrial cyber-physical '
            'systems using potential fields and handcrafted communication,&rdquo; <em>Discover '
            'Robotics</em>, 2, Article 25.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1007/s44430-026-00039-z', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J4',
        'citation': (
            'Oppong-Asante, A., Kyiewu, B., <strong>Amponsah, C.</strong>, Bessa-Simons, L., &amp; Boakye '
            'Yiadom, C. (2026). &ldquo;Runtime detection of attacks and misconfigurations in cloud-native '
            'Kubernetes environments using eBPF network telemetry,&rdquo; <em>Journal in Computer Virology '
            'and Hacking Techniques</em>, 22, Article 89.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1007/s11416-026-00671-8', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J5',
        'citation': (
            '<strong>Amponsah, C.</strong>, Owusu, J., &amp; Kyiewu, B. (2026). &ldquo;Performance '
            'evaluation of load balancing algorithms in software-defined networks under dynamic traffic '
            'conditions,&rdquo; <em>International Journal of Computers and Applications</em>, 48(9), '
            '730&ndash;747.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1080/1206212x.2026.2720756', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J6',
        'citation': (
            'Nimbe, P., Kyiewu, B., Bessa-Simons, L., <strong>Amponsah, C.</strong>, &amp; Oppong-Asante, '
            'A. (2026). &ldquo;Performance evaluation of post-quantum cryptography in IoT-based '
            'cyber-physical systems,&rdquo; <em>Cyber-Physical Systems</em>, 1&ndash;28.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1080/23335777.2026.2718708', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J7',
        'citation': (
            '<strong>Amponsah, C.</strong>, Kyiewu, B., Oppong-Asante, A., &amp; Nimoh Antwi, M. (2026). '
            '&ldquo;Toward transparent intrusion detection systems: An explainable AI approach for network '
            'security,&rdquo; <em>Journal of Information Technology, Cybersecurity, and Artificial '
            'Intelligence</em>, 3(4), 135&ndash;148.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.70715/jitcai.2026.v3.i4.079', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J8',
        'citation': (
            '<strong>Amponsah, C.</strong> (2026). &ldquo;Communication-efficient networking for '
            'distributed agentic AI: A systematic review of protocols, coordination, latency and energy '
            'consumption,&rdquo; <em>Anatolian Science &mdash; Journal of Computer Science</em>.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.53070/bbd.2002408', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J9',
        'citation': (
            '<strong>Clinton, A.</strong>, Tweneboah-Koduah, S., Owusu, J., &amp; Kyiewu, B. (2026). '
            '&ldquo;Adaptive resource allocation in dynamic wireless environments: A systematic '
            'review,&rdquo; <em>Journal of Electrical Systems and Information Technology</em>, 13, '
            'Article 76.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.1186/s43067-026-00378-2', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J10',
        'citation': (
            'Bessa-Simons, L., <strong>Amponsah, C.</strong>, &amp; Kyiewu, B. (2026). &ldquo;Who bears '
            'the cost of fairness? Empirical evidence from a cross-regional bias detection and mitigation '
            'pipeline in machine learning,&rdquo; <em>SAP Social AI</em>, 2, 102.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.62486/sai2026102', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'J11',
        'citation': (
            'Atianashie, A., Kuffour, M. K., Kyiewu, B., &amp; <strong>Amponsah, C.</strong> (2025). '
            '&ldquo;Examining the role of AI-based learning tools in higher education: A critical '
            'synthesis of effects on student performance and engagement,&rdquo; <em>SAP Social AI</em>.'
        ),
        'pdf_url': '', 'doi_url': 'https://doi.org/10.62486/sai202529', 'award_note': '', 'year': 2025,
    },
]

PUBLICATIONS_CONFERENCE = [
    {
        'pub_id': 'C1',
        'citation': (
            'Owusu, J., <strong>Amponsah, C.</strong>, Oppong-Asante, A., Twenewaa, M., Kyiewu, B., &amp; '
            'Bessa-Simons, L. (2026). &ldquo;Deep reinforcement learning for city-scale adaptive traffic '
            'signal coordination in mixed human&ndash;autonomous road networks,&rdquo; 2026 IEEE Global '
            'Emerging Technologies Conference (IEEE&ndash;iGET): Empowering Future Engineers, '
            'Irvine, California, United States, October 21&ndash;25, 2026.'
        ),
        'pdf_url': '', 'doi_url': '', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'C2',
        'citation': (
            '<strong>Amponsah, C.</strong>, Oppong-Asante, A., Kyiewu, B., Twenewaa, M., Owusu, J., &amp; '
            'Ampong, W. (2026). &ldquo;Deep reinforcement learning-based resource allocation for mmWave 6G '
            'IoT networks,&rdquo; 2026 International Conference on Emerging Trends in Engineering and '
            'Computing (ETECOM), October 2026.'
        ),
        'pdf_url': '', 'doi_url': '', 'award_note': '', 'year': 2026,
    },
    {
        'pub_id': 'C3',
        'citation': (
            '<strong>Amponsah, C.</strong>, Kyiewu, B., Oppong-Asante, A., &amp; Bessa-Simons, L. (2026). '
            '&ldquo;Integrated sensing and communication for 6G-enabled IoT systems,&rdquo; IEEE 4th '
            'International Conference on Artificial Intelligence, Blockchain and Internet of Things '
            '(AIBThings), Central Michigan University, United States, September 5&ndash;6, 2026.'
        ),
        'pdf_url': '', 'doi_url': '', 'award_note': '', 'year': 2026,
    },
]

# Rendered under the "Preprints" heading. Empty while every manuscript that was
# posted as a preprint has reached its journal of record — the eBPF/Kubernetes
# study moved from Research Square to the Journal in Computer Virology and
# Hacking Techniques and is now listed as J4.
PUBLICATIONS_WORKSHOP = []

TEACHING = [
    'Computer Literacy (CENG 101) — Teaching Assistant, 2023 – 2025',
    'Information Theory (CENG 201) — Teaching Assistant, 2023 – 2025',
    'Secure Network Systems (CENG 413) — Teaching Assistant, 2023 – 2025',
]

# Repurposed as "Certifications" (see seed_content / site_pages rename).
AWARDS = [
    '<strong>Huawei Routing &amp; Switching Associate</strong> &mdash; Huawei',
    '<strong>Foundations of User Experience (UX) Design</strong> &mdash; Google. <a href="https://coursera.org/share/5c61189e35553b4aacd075c9d2798098" rel="noopener noreferrer">View certificate</a>',
    '<strong>Understanding Research Methods</strong> &mdash; University of London. <a href="https://coursera.org/share/b127257498ae8cdd9d7fea30ea4d22f1" rel="noopener noreferrer">View certificate</a>',
    '<strong>Data, Security, and Privacy</strong> &mdash; University of California, Irvine. <a href="https://coursera.org/share/bac9fe877747022cb54941aa0a451dde" rel="noopener noreferrer">View certificate</a>',
    '<strong>Django Web Framework</strong> &mdash; Meta. <a href="https://coursera.org/share/e0bd8ffeb766fa196f1f4ce6a8d5ccff" rel="noopener noreferrer">View certificate</a>',
    '<strong>Programming for Everybody</strong> &mdash; University of Michigan. <a href="https://coursera.org/share/03d2db62a37ec9dc443c891874728752" rel="noopener noreferrer">View certificate</a>',
]

SERVICE = {
    'Peer Review': [
        'Manuscript Reviewer, <em>Journal of Electrical Systems and Information Technology</em>, Springer Nature (2026) &mdash; peer review of submitted manuscripts in electrical systems and information technology, with written assessments of technical content, scientific methodology, and scholarly presentation.',
        'Conference Peer Reviewer, IEEE 4th International Conference on Artificial Intelligence, Blockchain and Internet of Things (AIBThings 2026), September 2026 &mdash; scientific review of conference research submissions.',
    ],
    'Leadership': [
        'Vice President, Association of Computer Engineering Students (ACES), University of Energy and Natural Resources.',
        'Secretary, Ghana National Association of Adventist Students (GNASS), UENR Chapter.',
        'Public Relations Officer, Ghana Institution of Engineering, UENR Chapter.',
    ],
    'Community Engagement': [
        'Co-Founder, <strong>Veritas Foundation</strong>, Kumasi (April 2021&ndash;Present) &mdash; educational support, academic guidance, and mentorship for underprivileged students.',
    ],
}

# Custom-page content (rendered with |safe; blank line = new paragraph).
EXPERIENCE_CONTENT = (
    '<strong>M.Phil. Thesis Researcher</strong> &mdash; University of Energy and Natural Resources, '
    'Sunyani, Ghana (Jan 2026 &ndash; Present). Conducting graduate research on intelligent, '
    'topology-aware, and energy-efficient traffic engineering in software-defined networks using deep '
    'reinforcement learning; developing a graph attention-based Double Deep Q-Network (DDQN) framework '
    'that jointly optimizes traffic routing and adaptive link sleep/wake decisions; designing a '
    'QoS-constrained control mechanism to ensure network connectivity, capacity, and service reliability '
    'under dynamic traffic conditions; and evaluating net energy savings, throughput, delay, packet loss, '
    'link utilization, and generalization across unseen network topologies using OMNeT++ and INET.\n\n'
    '<strong>Researcher &amp; Software Developer</strong> &mdash; Metascholar Consult Limited, Sunyani, '
    'Ghana (Oct 2025 &ndash; Present). Conduct academic and industry-oriented research in artificial '
    'intelligence, intelligent systems, cybersecurity, and emerging computing technologies; design, '
    'develop, deploy, and maintain scalable software applications and web platforms using Python, Django, '
    'and JavaScript; undertake systematic literature reviews, research design, data analysis, manuscript '
    'preparation, and scientific documentation; collaborate with multidisciplinary teams on AI-driven '
    'solutions and educational technologies; and contribute to software architecture, backend '
    'development, database management, API integration, and system testing.\n\n'
    '<strong>Teaching &amp; Research Assistant, IoT &amp; Data Communication Laboratory (National '
    'Service)</strong> &mdash; University of Energy and Natural Resources, Sunyani, Ghana (May 2023 '
    '&ndash; Sep 2025). Assisted faculty in teaching Computer Literacy (CENG 101), Information Theory '
    '(CENG 201), and Secure Network Systems (CENG 413); facilitated tutorials, laboratory demonstrations, '
    'and practical sessions; graded assignments, quizzes, laboratory reports, and examinations; supported '
    'the preparation and coordination of continuous assessments; and provided academic mentoring and '
    'feedback to students.\n\n'
    '<strong>Research Intern</strong> &mdash; HackScience Technologies, Accra, Ghana (Aug 2022 &ndash; '
    'Dec 2023). Conducted research on the ethical, privacy, and security implications of artificial '
    'intelligence systems; investigated AI-related network attacks, system vulnerabilities, and emerging '
    'cybersecurity threats; examined approaches to strengthening the security and reliability of '
    'intelligent computing systems; and supported technical reports, research documentation, and project '
    'development.\n\n'
    '<strong>Engineering Laboratory Assistant</strong> &mdash; IoT &amp; Data Communication Laboratory, '
    'University of Energy and Natural Resources, Sunyani, Ghana (Feb 2022 &ndash; Jul 2023). Supported '
    'undergraduate engineering laboratory sessions and practical demonstrations, configured network '
    'devices, troubleshot hardware and software issues, maintained laboratory equipment, and provided '
    'technical assistance to students undertaking networking and computing exercises.'
)

PROJECTS_CONTENT = (
    '<strong>Swarm Robots in Environmental Monitoring</strong> &mdash; Robotics and Vision Intelligence '
    'Systems (RVIS) Lab, University of Energy and Natural Resources (2023). Participated in the design '
    'and evaluation of intelligent robotic systems for environmental data collection and monitoring, and '
    'contributed to research exploring coordinated robotic operations and their potential applications in '
    'environmental observation.\n\n'
    '<strong>Lightweight Cryptography for Secure IoT Data Transmission</strong> &mdash; IoT and Data '
    'Communication Laboratory, University of Energy and Natural Resources (2022). Investigated '
    'lightweight cryptographic mechanisms for securing data transmission in resource-constrained IoT '
    'environments, and explored approaches to improving communication security while accounting for the '
    'limited processing power, memory, and energy resources of embedded devices.\n\n'
    '<strong>AI-Based Web Platform for Job Listing in Ghana</strong> (2023). Developed an intelligent web '
    'platform to support employment opportunities and digital recruitment services in Ghana.'
)

SKILLS_CONTENT = (
    '<strong>Technical &amp; Research Skills</strong> &mdash; Python, Java, C++, R, JavaScript, MATLAB, '
    'LaTeX, SPSS, Visual Paradigm, Adobe Photoshop, OMNeT++.\n\n'
    '<strong>Research Methods &amp; Tooling</strong> &mdash; Systematic literature review, research '
    'design and experimental evaluation, statistical analysis, discrete-event network simulation '
    '(OMNeT++ / INET), deep reinforcement learning, and scientific writing.\n\n'
    '<strong>Communication, Interpersonal &amp; Professional Skills</strong> &mdash; Written and verbal '
    'communication; teamwork and collaboration; analytical and critical thinking; problem-solving; '
    'presentation and public speaking; leadership and initiative.\n\n'
    '<strong>Languages</strong> &mdash; English, French.'
)

HONORS_CONTENT = (
    '<strong>Graduate Research Excellence Award</strong> &mdash; University of Energy and Natural '
    'Resources, 2026.\n\n'
    '<strong>Outstanding Teaching Assistant Recognition</strong> &mdash; Department of Computer and '
    'Electrical Engineering, University of Energy and Natural Resources, 2024.\n\n'
    '<strong>Dean&rsquo;s List for Outstanding Academic Performance</strong> &mdash; University of Energy '
    'and Natural Resources, 2023.\n\n'
    '<strong>Best Student Award, CENG 401: Data Communication and Computer Networking</strong> &mdash; '
    'Department of Computer Engineering, University of Energy and Natural Resources, 2022.'
)

REFERENCES_CONTENT = (
    '<strong>Prof. Benjamin Asubam Weyori</strong>, Head of Department &mdash; Department of Computer '
    '&amp; Electrical Engineering, University of Energy and Natural Resources. '
    '<a href="mailto:benjamin.weyori@uenr.edu.gh">benjamin.weyori@uenr.edu.gh</a>\n\n'
    '<strong>Dr. Samuel Tweneboah-Koduah</strong>, Senior Lecturer &mdash; Department of Computer '
    '&amp; Electrical Engineering, University of Energy and Natural Resources, Ghana. '
    '<a href="mailto:samuel.tweneboahkoduah@uenr.edu.gh">samuel.tweneboahkoduah@uenr.edu.gh</a>\n\n'
    '<strong>Joseph Owusu</strong>, Lecturer &mdash; Department of Computer &amp; Electrical Engineering, '
    'University of Energy and Natural Resources. '
    '<a href="mailto:joseph.owusu@uenr.edu">joseph.owusu@uenr.edu</a>'
)

MEDIA_CONTENT = (
    'Selected public commentary on artificial intelligence, digital trust, and technology policy in '
    'Ghana, written for a general readership. These are opinion pieces in the national press and are '
    'not peer-reviewed; refereed work is listed under Publications.\n\n'
    '<strong>&ldquo;The Silent Rise of AI-Generated Content&rdquo;</strong> &mdash; <em>Modern '
    'Ghana</em>. On labelling synthetic media, accessible reporting channels, and open editorial '
    'standards as defences for public trust. '
    '<a href="https://www.modernghana.com/news/1539377/the-silent-rise-of-ai-generated-content-can-ghana.html" '
    'rel="noopener noreferrer">Read the article</a>\n\n'
    '<strong>&ldquo;Artificial Intelligence and Ghana&rsquo;s Future: Are We Ready or Just '
    'Excited?&rdquo;</strong> &mdash; <em>Modern Ghana</em>. On the gap between national enthusiasm '
    'for AI and national readiness for it, covering equitable access, curriculum reform, local-language '
    'datasets, and data governance. '
    '<a href="https://www.modernghana.com/news/1505146/artificial-intelligence-and-ghanas-future-are.html" '
    'rel="noopener noreferrer">Read the article</a>\n\n'
    '<strong>&ldquo;Can We Trust AI with the Truth? Ghana Stands at a Digital Crossroads&rdquo;</strong> '
    '&mdash; <em>Modern Ghana</em>. On generative AI, misinformation, and the erosion of visual evidence '
    'as a basis for public truth. '
    '<a href="https://www.modernghana.com/news/1481941/can-we-trust-ai-with-the-truth-ghana-stands-at.html" '
    'rel="noopener noreferrer">Read the article</a>'
)

SECTIONS = [
    {'id': 'biography', 'label': 'Biography', 'url_name': 'biography'},
    {'id': 'news', 'label': 'News', 'url_name': 'news'},
    {'id': 'research', 'label': 'Research', 'url_name': 'research'},
    {'id': 'education', 'label': 'Education', 'url_name': 'education'},
    {'id': 'publications', 'label': 'Publications', 'url_name': 'publications'},
    {'id': 'teaching', 'label': 'Teaching', 'url_name': 'teaching'},
    {'id': 'awards', 'label': 'Certifications', 'url_name': 'awards'},
    {'id': 'service', 'label': 'Service', 'url_name': 'service'},
]
