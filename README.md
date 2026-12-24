# Hello, I'm Gatanna  

This repository contains a selection of my personal projects, showcasing my skills and interests across cybersecurity, networking, and automation.  
Feel free to explore the code and project descriptions to get a better understanding of my work.  

<a href="https://www.linkedin.com/in/gatanna-waruinge-807413290"><img src="https://img.shields.io/badge/-LinkedIn-0072b1?&style=for-the-badge&logo=linkedin&logoColor=white" /></a>  

I'm a Computer Science graduate (Strathmore University, 2026) working in cybersecurity. This repo holds my smaller projects. The bigger ones have their own repos, linked below.  

---

## Objective  
My journey in computer science has led me to develop a passion for **cybersecurity**, focusing on **threat detection**, **malware analysis**, and **automation** in **Security Operations Centers (SOCs)**.  
I aim to bridge AI, automation, and network defense to create adaptive, intelligent security systems.  

---

## Skills and Associated Projects  

| Skill                                         | Associated Project / Lab                                                                 |
|----------------------------------------------|-------------------------------------------------------------------------------------------|
| Network Configuration                         | [Campus Network Lab](#campus-network-lab)                                                |
| Python and TCP Port Scanning                  | [Port Scanner](#port-scanner)                                                            |
| CI/CD, Docker and Kubernetes                  | [University Group Projects](#university-group-projects-2025)                             |
| Security Information and Event Management (SIEM) | [Failed RDP to IP Geolocation](#failed-rdp-to-ip-geolocation)                            |
| Scripting and Automation for Threat Mitigation | [SOC Automation Lab](#soc-automation-lab)                                                |
| Vulnerability Management                      | [OpenVAS Vulnerability Assessment](#openvas-vulnerability-assessment)                    |
| Malware Analysis and Sandboxing               | [AI-Powered Malware Analysis Sandbox](#ai-powered-malware-analysis-sandbox)              |
| Phishing Detection using Deep Learning        | [DeepPhish Email Security Scanner](#deepphish-email-security-scanner)                     |

---

## Featured Projects  

### Campus Network Lab  
A three-site campus network in Cisco Packet Tracer, with redundant lab uplinks, DHCP for each user site and a separate server room for DNS.  
See [`network-lab`](network-lab)  

---

### Port Scanner  
A small TCP port scanner in Python that uses only the standard library.  
See [`port-scanner`](port-scanner)  

---

### University Group Projects (2025)  
Coursework built in teams. This lists the parts I worked on; each repo's history shows who did what.  

| Project | My part |
|---|---|
| [Expense Tracker on Kubernetes](https://github.com/Arnold-Og/Expense-Tracker-Kubernetes) | Wrote the first version of the GitHub Actions workflow that deploys the manifests to the cluster |
| [Docker Load Balancer](https://github.com/annKimani-ICS/Docker_Load_Balancer) | Worked on the Flask load balancer, its consistent hashing, and the load tests |
| [Kubernetes Distributed Systems](https://github.com/annKimani-ICS/Kubernetes-Distributed-Systems) | Split the deployments from the services, and added Secrets, a ConfigMap and environment variables |
| [Market Analysis Study](https://github.com/Arnold-Og/Market-Analysis-Study) | Built the Random Forest notebook that predicts financial stress level |
| [Farmer's Market](https://github.com/lorna-nyabuto/Farmer-s-Market) | Built the product catalogue in PHP and the landing page |

---

### Detection Lab  
A virtualized network environment for analyzing network behavior and testing detection tools.  
- Configured isolated internal and DMZ networks.  
- Deployed **Suricata**, **Zeek**, and **Wireshark** for packet inspection and analysis.  
- Collected and forwarded logs to **Wazuh SIEM** for centralized monitoring.  

---

### SOC Automation Lab  
An integrated environment for security automation and incident response.  
- Configured **TheHive**, **Cortex**, and **Wazuh** for alert correlation and case management.  
- Developed Python scripts for automated IOC extraction and alert enrichment.  
- Automated responses for brute-force and port scan detections using **SOAR workflows**.  

---

### Failed RDP to IP Geolocation  
An internet-facing Azure VM that sends failed RDP logons to Microsoft Sentinel and plots them on a world map.  
- Collected failed logons (Event ID 4625) from the Windows Security log.  
- Added attacker location data with a PowerShell script and the ipgeolocation.io API.  
- Built the attack map with KQL in a Sentinel workbook.  

Now in its own repo: [Azure-Honeypot](https://github.com/Gatan501st/Azure-Honeypot)  

---

### OpenVAS Vulnerability Assessment  
Performed vulnerability scanning and management using **Greenbone OpenVAS**.  
- Conducted authenticated and unauthenticated scans on Windows and Linux systems.  
- Analyzed CVSS scores and generated risk-based vulnerability reports.  
- Integrated scan results with **Wazuh** for centralized alerting and remediation tracking.  

---

### AI-Powered Malware Analysis Sandbox  
Developed a custom sandbox for dynamic and static malware analysis.  
- Built using **FLARE VM**, **REMnux**, and **Cuckoo Sandbox**.  
- Integrated AI models to analyze extracted strings, PE metadata, and behavior logs.  
- Automatically generated **YARA rules** and report summaries for SOC ingestion.  

---

### DeepPhish Email Security Scanner  
A browser-based phishing detection system using Deep Learning.  
- Implemented a **Chrome Extension** with AI-based phishing classification.  
- Analyzed URLs and email metadata for real-time phishing risk scoring.  
- Model trained on curated phishing datasets using **DNN and NLP models**.  

---

## Technical Stack  

### Network & Analysis Tools  
<div>
    <img src="https://img.shields.io/badge/-Wireshark-1679A7?&style=for-the-badge&logo=Wireshark&logoColor=white" />
    <img src="https://img.shields.io/badge/-Suricata-EF3B2D?&style=for-the-badge&logo=Suricata&logoColor=white" />
    <img src="https://img.shields.io/badge/-Zeek-777BB4?&style=for-the-badge&logo=Zeek&logoColor=white" />
    <img src="https://img.shields.io/badge/-Wazuh-00BFFF?&style=for-the-badge&logo=Wazuh&logoColor=white" />
    <img src="https://img.shields.io/badge/-OpenVAS-78BE20?&style=for-the-badge&logo=OpenVAS&logoColor=white" />
</div>

### Endpoint & Sandbox Tools  
<div>
    <img src="https://img.shields.io/badge/-FLARE%20VM-2B2B2B?&style=for-the-badge&logo=windows&logoColor=white" />
    <img src="https://img.shields.io/badge/-REMnux-CC0000?&style=for-the-badge&logo=linux&logoColor=white" />
    <img src="https://img.shields.io/badge/-Cuckoo%20Sandbox-000000?&style=for-the-badge&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/-TheHive-F7B500?&style=for-the-badge&logo=apachehive&logoColor=black" />
    <img src="https://img.shields.io/badge/-Cortex-20232A?&style=for-the-badge&logo=python&logoColor=white" />
</div>

### Machine Learning & Development  
<div>
    <img src="https://img.shields.io/badge/-Python-3776AB?&style=for-the-badge&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/-PyTorch-EE4C2C?&style=for-the-badge&logo=pytorch&logoColor=white" />
    <img src="https://img.shields.io/badge/-TensorFlow-FF6F00?&style=for-the-badge&logo=tensorflow&logoColor=white" />
    <img src="https://img.shields.io/badge/-Docker-2496ED?&style=for-the-badge&logo=docker&logoColor=white" />
    <img src="https://img.shields.io/badge/-GitHub-181717?&style=for-the-badge&logo=github&logoColor=white" />
</div>

---
