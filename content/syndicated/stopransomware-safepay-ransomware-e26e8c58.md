---
title: "#StopRansomware: SafePay Ransomware"
date: 2026-10-19T19:18:07+00:00
publisher: "CISA / US Department of Homeland Security"
feed: "CISA Advisories"
topic: cybersecurity-privacy
class: "FULL TEXT"
original_url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a"
site: "https://www.cisa.gov/uscert/ncas/"
teaser: "Advisory at a Glance Title #StopRansomware: SafePay Ransomware Original Publication October 20, 2026 Executive Summary This advisory details recent activity by the SafePay ransomware group. SafePay actors have been highly active since August 2024, targeting businesses and critical infrastructure …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/stopransomware-safepay-ransomware-e26e8c58/Collage-for-security-method-of-applying-glitter-nail-varnish-to-computer-screws.jpg"
image_credit: "MarkJFernandes"
image_license: "CC0"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ACollage_for_security_method_of_applying_glitter_nail_varnish_to_computer_screws.png"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a> &middot; October 19, 2026 &middot; via CISA Advisories</p>

<h2><strong>Advisory at a Glance</strong></h2>
<table>
<tbody>
<tr>
<th>Title</th>
<td>#StopRansomware: SafePay Ransomware</td>
</tr>
<tr>
<th>Original Publication </th>
<td>October 20, 2026</td>
</tr>
<tr>
<th>Executive Summary</th>
<td>
<p>This advisory details recent activity by the SafePay ransomware group. SafePay actors have been highly active since August 2024, targeting businesses and critical infrastructure across North America, South America, Europe, and Australia. SafePay actors typically gain access to networks by stealing or guessing passwords, exploiting vulnerabilities in security systems, and using phishing tactics. </p>
<p>Once inside the network, SafePay actors establish control by creating new accounts or taking over existing ones. They then use legitimate system tools to move through the network, identify valuable files, and disable security protections to avoid detection. Next, they encrypt the victim’s files, making them inaccessible, and leave a ransom note demanding payment in cryptocurrency. This advisory urges organizations to follow recommended security measures to reduce the risk and impact of SafePay ransomware attacks.</p>
</td>
</tr>
<tr>
<th>Affected Products</th>
<td>
<ul type="square">
<li><a href="https://www.cve.org/CVERecord?id=CVE-2020-3259" target="_blank">CVE-2020-3259</a> [<a href="https://cwe.mitre.org/data/definitions/200.html" target="_blank">Common Weakness Enumeration (CWE)-200: Exposure of Sensitive Information to an Unauthorized Actor</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2023-20269" target="_blank">CVE-2023-20269</a> [<a href="https://cwe.mitre.org/data/definitions/288.html" target="_blank">CWE-288: Authentication Bypass Using an Alternate Path or Channel</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2023-27532" target="_blank">CVE-2023-27532</a> [<a href="https://cwe.mitre.org/data/definitions/306.html">CWE-306: Missing Authentication for Critical Function</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2024-40711" target="_blank">CVE-2024-40711</a> [<a href="https://cwe.mitre.org/data/definitions/502" target="_blank">CWE-502: Deserialization of Untrusted Data</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2024-40766" target="_blank">CVE-2024-40766</a> [<a href="https://cwe.mitre.org/data/definitions/284.html" target="_blank">CWE-284: Improper Access Control</a>]</li>
</ul>
</td>
</tr>
<tr>
<th>Key Actions</th>
<td>
<ul type="square">
<li><strong>Regularly patch and update systems,</strong> especially firewalls, and other edge devices.</li>
<li><strong>Implement Zero Trust Principle.</strong></li>
<li><strong>Restrict administrative tools and privileges</strong> to necessary users only.</li>
<li>Strengthen account security by <strong>implementing identity, credential, and access management (ICAM) policies and multifactor authentication (MFA).</strong></li>
</ul>
</td>
</tr>
<tr>
<th>Indicators of Compromise</th>
<td>
<p>For a downloadable copy of indicators of compromise, see: </p>
<ul>
<li><a href="https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.xml">AA26-293A STIX XML</a> (40 KB)</li>
<li><a href="https://www.cisa.gov/sites/default/files/2026-10/AA26-293A-stix.json">AA26-293A STIX JSON</a> (38 KB)</li>
</ul>
</td>
</tr>
<tr>
<th>Intended Audience</th>
<td>
<p><strong>Organizations: </strong>Government; Federal Civilian Executive Branch (FCEB); State, Local, Tribal, and Territorial (SLTT); Critical Infrastructure</p>
<p><strong>Roles:</strong> <a href="https://niccs.cisa.gov/tools/nice-framework/work-role/defensive-cybersecurity" target="_blank">Defensive cybersecurity analysts</a>, <a href="https://niccs.cisa.gov/tools/nice-framework/work-role/vulnerability-analysis" target="_blank">vulnerability analysts</a>, <a href="https://niccs.cisa.gov/tools/nice-framework/work-role/systems-security-management" target="_blank">security systems managers</a>, and operational technology (OT) owners and operators</p>
</td>
</tr>
</tbody>
</table>
<h2><strong>Introduction</strong></h2>
<p><strong>Note:</strong> This joint Cybersecurity Advisory is part of an ongoing #StopRansomware effort to publish advisories for network defenders that detail various ransomware variants and ransomware threat actors. These #StopRansomware advisories include recently and historically observed tactics, techniques, and procedures (TTPs) and indicators of compromise (IOCs) to help organizations protect against ransomware. Visit <a href="https://www.cisa.gov/stopransomware" title="Stopransomware.gov">stopransomware.gov</a> to see all #StopRansomware advisories and to learn more about other ransomware threats and no-cost resources. </p>
<p>The Federal Bureau of Investigation (FBI), Cybersecurity and Infrastructure Security Agency (CISA), United States Secret Service (USSS), Germany’s Landeskriminalamt Rheinland-Pfalz, the United Kingdom’s National Crime Agency, and the United Kingdom’s North West Regional Organised Crime Unit—hereafter referred to as the authoring agencies—are releasing this joint advisory to disseminate known SafePay ransomware TTPs and IOCs identified through FBI, USSS, and Landeskriminalamt Rheinland-Pfalz investigations as recently as August 2026.</p>
<p>Since August 2024, SafePay ransomware group’s operations have affected a wide range of businesses and critical infrastructure in North America, South America, Europe, and Australia. SafePay ransomware was among the most active ransomware groups in 2026. The SafePay threat actors have impacted at least 600 separate victims from multiple critical infrastructure sectors.</p>
<p>The authoring agencies encourage organizations to implement the recommendations in the <a href="#Mitigations"><strong>Mitigations</strong></a><strong> </strong>section of this advisory to reduce the likelihood and impact of SafePay ransomware incidents.</p>
<p>Download the PDF version of this report:</p>





<div class="c-file">
<div class="c-file__download">
<a href="/sites/default/files/2026-10/aa26-293a-stopransomware-safepay-ransomware-508c_0.pdf" class="c-file__link" target="_blank">#StopRansomware: SafePay Ransomware</a>
<span class="c-file__size">(PDF,       1.06 MB
  )</span>
</div>
</div>
<p>For a downloadable copy of IOCs, see:</p>





<div class="c-file">
<div class="c-file__download">
<a href="/sites/default/files/2026-10/AA26-293A-stix.xml" class="c-file__link" target="_blank">AA26-293A-STIX XML</a>
<span class="c-file__size">(XML,       40.23 KB
  )</span>
</div>
</div>





<div class="c-file">
<div class="c-file__download">
<a href="/sites/default/files/2026-10/AA26-293A-stix.json" class="c-file__link" target="_blank">AA26-293A-STIX JSON</a>
<span class="c-file__size">(JSON,       37.49 KB
  )</span>
</div>
</div>
<h2><strong>Technical Details</strong></h2>
<p><strong>Note:</strong> This advisory uses the <a href="https://attack.mitre.org/versions/v20/matrices/enterprise/" target="_blank">MITRE ATT&amp;CK<sup>®</sup> Matrix for Enterprise</a> framework, version 20. See<strong> </strong><a href="#MITRE"><strong>MITRE ATT&amp;CK Tactics and Techniques</strong></a> section of this advisory for a table of the threat actors’ activity mapped to MITRE ATT&amp;CK tactics and techniques.</p>
<h3><strong>Initial Access</strong></h3>
<p>The FBI, USSS, and cybersecurity researchers observed SafePay threat actors obtaining initial access [<a href="https://attack.mitre.org/versions/v20/tactics/TA0001/" target="_blank" title="TA0001">TA0001</a>] to organizations through various means, including credential exposure, implementing brute force password attacks [<a href="https://attack.mitre.org/versions/v20/techniques/T1110/" target="_blank" title="T1110">T1110</a>], and exploiting virtual private network (VPN) access. SafePay threat actors use the IP addresses of the VPN provider “Mullvad” to attain initial access—specifically, SafePay threat actors use phished account profiles to access victim networks to exploit the following known Common Vulnerabilities and Exposures (CVEs) for edge device products:</p>
<ul type="square">
<li><a href="https://www.cve.org/CVERecord?id=CVE-2020-3259" target="_blank">CVE-2020-3259</a> [<a href="https://cwe.mitre.org/data/definitions/200.html" target="_blank">Common Weakness Enumeration (CWE)-200: Exposure of Sensitive Information to an Unauthorized Actor</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2023-20269" target="_blank">CVE-2023-20269</a> [<a href="https://cwe.mitre.org/data/definitions/288.html" target="_blank">CWE-288: Authentication Bypass Using an Alternate Path or Channel</a>] </li>
</ul>
<p>Additionally, the authoring agencies observed SafePay threat actors exploiting the following vulnerabilities across internet-exposed systems [<a href="https://attack.mitre.org/versions/v20/techniques/T1190/" target="_blank">T1190</a>] for initial access through automated scripts:</p>
<ul type="square">
<li><a href="https://www.cve.org/CVERecord?id=CVE-2023-27532" target="_blank" title="CVE-2023-27532">CVE-2023-27532</a> [<a href="https://cwe.mitre.org/data/definitions/306.html" target="_blank" title="CWE-306: Missing Authentication for Critical Function">CWE-306: Missing Authentication for Critical Function</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2024-40711" target="_blank" title="CVE-2024-40711">CVE-2024-40711</a> [<a href="https://cwe.mitre.org/data/definitions/502" target="_blank" title="CWE-502: Deserialization of Untrusted Data">CWE-502: Deserialization of Untrusted Data</a>]</li>
<li><a href="https://www.cve.org/CVERecord?id=CVE-2024-40766" target="_blank" title="CVE-2024-40766">CVE-2024-40766</a> [<a href="https://cwe.mitre.org/data/definitions/284.html" target="_blank">CWE-284: Improper Access Control</a>]</li>
</ul>
<h3><strong>Execution, Persistence, Stealth, and Defense Impairment</strong></h3>
<p>After SafePay threat actors gain access to a victim network, they establish persistence by gaining administrative privileges on existing accounts [<a href="https://attack.mitre.org/versions/v20/techniques/T1098/" target="_blank">T1098</a>], or on newly created accounts [<a href="https://attack.mitre.org/versions/v20/techniques/T1136/" target="_blank">T1136</a>], using built-in administrative tools consistent with <a href="https://www.cisa.gov/resources-tools/resources/identifying-and-mitigating-living-land-techniques">living off the land (LOTL)</a> techniques. Once SafePay threat actors establish a foothold in a victim’s network, they use LOTL binaries (LOLBins) [<a href="https://attack.mitre.org/versions/v20/techniques/T1218/" target="_blank">T1218</a>], such as <a href="https://attack.mitre.org/versions/v20/software/S0029/" target="_blank">PsExec</a> [<a href="https://attack.mitre.org/versions/v20/techniques/T1021/002/" target="_blank">T1021.002</a>] and Windows Remote Management (WinRM) [<a href="https://attack.mitre.org/versions/v20/techniques/T1021/006/" target="_blank">T1021.006</a>], to execute commands on remote systems. In several instances, SafePay threat actors used <code>ShareFinder.ps1</code>—a PowerShell script function used for enumerating network file shares in Windows Active Directory environments—to identify valuable assets for exfiltration [<a href="https://attack.mitre.org/techniques/T1059/001/" target="_blank">T1059.001</a>, <a href="https://attack.mitre.org/techniques/T1059/003/" target="_blank">T1059.003</a>]. Additionally, SafePay threat actors used <code>SharpShares.exe</code>, a tool used to identify and enumerate network file shares.</p>
<p>As SafePay threat actors prepare for lateral movement, they commonly disable security software [<a href="https://attack.mitre.org/versions/v20/techniques/T1685/" target="_blank" title="T1685">T1685</a>] to avoid detection. In some cases, the threat actors changed the passwords of system users, making valid logins impossible. SafePay threat actors have also been observed using software packing or virtual machine software protection to conceal their code [<a href="https://attack.mitre.org/versions/v20/techniques/T1027/002/" target="_blank" title="T1027.002">T1027.002</a>].</p>
<h3><strong>Privilege Escalation</strong></h3>
<p>The authoring agencies observed SafePay threat actors using a User Account Control (UAC) Bypass Privilege Escalation technique [<a href="https://attack.mitre.org/versions/v20/techniques/T1548/002/" target="_blank">T1548.002</a>] that creates an elevated process through a specified component object model, enabling the execution of malicious commands or binaries [<a href="https://attack.mitre.org/versions/v20/techniques/T1059/" target="_blank">T1059</a>]. SafePay threat actors have also been observed using token impersonation methods [<a href="https://attack.mitre.org/versions/v20/techniques/T1134/001/" target="_blank">T1134.001</a>].</p>
<h3><strong>Lateral Movement</strong></h3>
<p>To pivot laterally through a network and identify files for exfiltration [<a href="https://attack.mitre.org/versions/v20/tactics/TA0010/" target="_blank">TA0010</a>] and encryption, SafePay threat actors use legitimate tools like PsExec, WinRM, and Remote Management and Monitoring [<a href="https://attack.mitre.org/versions/v20/techniques/T1569/002/" target="_blank">T1569.002</a>] software. They also employ Remote Desktop Protocol (RDP) [<a href="https://attack.mitre.org/versions/v20/techniques/T1021/001/" target="_blank">T1021.001</a>, <a href="https://attack.mitre.org/versions/v20/techniques/T1133/" target="_blank">T1133</a>] to expand their presence within the compromised network [<a href="https://attack.mitre.org/versions/v20/techniques/T1021/" target="_blank">T1021</a>]. As SafePay threat actors move laterally through a network, they look for credentials to gain admin access and will create accounts, if needed.</p>
<h3><strong>Collection, Exfiltration, and Impact</strong></h3>
<p>SafePay threat actors use legitimate tools, such as FileZilla, 7-Zip, RClone, and WinRAR to compress files and collect data [<a href="https://attack.mitre.org/versions/v20/techniques/T1560/001/" target="_blank">T1560.001</a>], and WinSCP and RClone to facilitate the exfiltration of data [<a href="https://attack.mitre.org/versions/v20/techniques/T1048/" target="_blank">T1048</a>] from the compromised network to actor-controlled accounts. In some instances, SafePay threat actors use OneDrive to exfiltrate data [<a href="https://attack.mitre.org/versions/v20/techniques/T1567/" target="_blank">T1567</a>]. In other instances, the SafePay threat actors installed legitimate remote desktop tools like AnyDesk or TeamViewer on the victim’s systems. SafePay threat actors use these tools to transfer ransomware and other software onto a victim’s system. Additionally, SafePay threat actors halt the Volume Shadow Copy Service and reset Network Attached Storage containing victim backup data to initial factory settings to inhibit system recovery attempts [<a href="https://attack.mitre.org/versions/v20/techniques/T1490/" target="_blank">T1490</a>].</p>
<p>Following exfiltration, SafePay threat actors encrypt files [<a href="https://attack.mitre.org/versions/v20/techniques/T1486/" target="_blank" title="T1486">T1486</a>] using a sophisticated hybrid encryption scheme to lock data. This involves combining a ChaCha20 stream cipher with an RSA public-key cryptosystem for a fast and secure key exchange. This multilayered approach customizes encryption methods based on file type and size and enables full or partial encryption. Data encrypted with the SafePay ransomware variant (appended with <code>.SafePay</code>) cannot be recovered without the decryption key. SafePay threat actors hold the encrypted data for ransom and typically demand a subset of company revenue in cryptocurrency in exchange for decryption software. SafePay threat actors leave a ransom note on the victim’s system, typically on the desktop or root directory, advising them that SafePay locked their system and to reach out over a chat portal at a TOR <code>.onion</code> website link with a victim ID as the login. To put pressure on the victim, a representative makes phone calls on behalf of the ransomware group. If the victim does not pay, SafePay posts the exfiltrated data to their SafePay leak website, which is linked in the ransom note. Following encryption, SafePay may delete itself from the victim’s filesystem [<a href="https://attack.mitre.org/versions/v20/techniques/T1070/004/" target="_blank" title="T1070.004">T1070.004</a>].</p>
<h3><strong>Leveraged Tools</strong></h3>
<p><a href="#Table1"><strong>Table 1</strong></a><strong> </strong>lists publicly available tools and applications used by SafePay threat actors, including legitimate tools repurposed for their operations.<br><strong>Note: </strong>These tools and applications should not be attributed as malicious without analytical evidence to support threat actor use and/or control.</p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a id="Table1"></a><em><strong>Table 1. Tools Leveraged by SafePay Threat Actors</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Tool Name</th>
<th role="columnheader">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>7-Zip</td>
<td>An open source software that enables users to compress various file formats. SafePay threat actors maliciously use 7-Zip for data packaging and movement.</td>
</tr>
<tr>
<td>FileZilla</td>
<td>An open source client that enables users to transfer files between servers. SafePay threat actors use FileZilla maliciously for data exfiltration.</td>
</tr>
<tr>
<td>Mimikatz</td>
<td>A credential dumper that enables users to view and save authentication credentials, such as Kerberos tickets [<a href="https://attack.mitre.org/versions/v20/techniques/T1550/002/" target="_blank" title="T1550.002">T1550.002</a>]. SafePay threat actors use Mimikatz for password exfiltration.</td>
</tr>
<tr>
<td>PowerShell</td>
<td>A cross-platform task automation solution used for various malicious activities, including command execution. It is composed of a command-line shell, a scripting language, and a configuration management framework—which runs on Windows, Linux, and macOS. </td>
</tr>
<tr>
<td>PsExec</td>
<td>A tool designed to run programs that SafePay threat actors use to execute commands on remote systems.</td>
</tr>
<tr>
<td>RClone</td>
<td>A legitimate command-line program used to sync files with cloud storage services, such as Mega. SafePay threat actors maliciously use RClone for data packaging and movement.</td>
</tr>
<tr>
<td>ScreenConnect</td>
<td>A remote support, access, and meeting software that allows users to control devices remotely over the internet. SafePay threat actors use ScreenConnect for persistence and access.</td>
</tr>
<tr>
<td>ShareFinder.ps1</td>
<td>A PowerShell script used to scan an Active Directory network for shared folders. SafePay threat actors use <code>ShareFinder.ps1</code> for exfiltration hunting.</td>
</tr>
<tr>
<td>WinRAR</td>
<td>Archive utility used to split compromised data into segments and to compress [<a href="https://attack.mitre.org/versions/v20/techniques/T1560/001/" target="_blank" title="T1560.001">T1560.001</a>] files into a <code>.RAR</code> format prior to exfiltration. SafePay threat actors use WinRAR for data packaging and movement.</td>
</tr>
<tr>
<td>WinRM</td>
<td>A Windows-based protocol designed to facilitate remote management and automation. SafePay threat actors use WinRM for command execution.</td>
</tr>
<tr>
<td>AnyDesk and TeamViewer</td>
<td>Legitimate remote desktop tool used for accessing and controlling computers over the internet. SafePay threat actors use AnyDesk and TeamViewer to transfer malware to the victim’s system.</td>
</tr>
<tr>
<td>AcronisDiskDirector</td>
<td>A legitimate disk management tool.</td>
</tr>
<tr>
<td>SharpShares.exe</td>
<td>A network scanning tool used for host discovery and enumeration.</td>
</tr>
<tr>
<td>NetExec</td>
<td>A legitimate network assessment tool to enumerate systems, validate credentials, and manage remote operations across private networks.</td>
</tr>
<tr>
<td>Backblaze</td>
<td>A command-line tool for file management within Backblaze B2 cloud storage. SafePay threat actors executed commands via <code>b2.exe</code> to exfiltrate a victim’s data.</td>
</tr>
</tbody>
</table>
<h2><strong>Indicators of Compromise</strong></h2>
<p><a href="#Table2"><strong>Table 2</strong></a> through <a href="#Table5"><strong>Table 5</strong></a> list IOCs associated with SafePay ransomware that allowed for the identification of malicious activity.<br><strong>Disclaimer:</strong> The authoring agencies recommend organizations investigate or verify IP addresses prior to taking action, such as blocking. These IOCs were observed between November 2024 and August 2026.</p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a id="Table2"></a><em><strong>Table 2. IP Addresses</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">IP Address</th>
<th role="columnheader">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>104.26.2[.]223</td>
<td>SafePay victim intrusion</td>
</tr>
<tr>
<td>140.82.114[.]4</td>
<td>SafePay victim intrusion</td>
</tr>
<tr>
<td>185.199.108[.]133</td>
<td>SafePay victim intrusion</td>
</tr>
<tr>
<td>77.37.49[.]40</td>
<td>SafePay victim intrusion</td>
</tr>
<tr>
<td>173.194.194[.]94</td>
<td>Hosting victim data</td>
</tr>
<tr>
<td>167.235.225[.]149</td>
<td>Client login panels</td>
</tr>
<tr>
<td>5.255.11[.]134</td>
<td>Used in exfiltration</td>
</tr>
<tr>
<td>88.119.167[.]239</td>
<td>soc.dll command and control</td>
</tr>
<tr>
<td>37.10.71[.]188</td>
<td>Used in exfiltration</td>
</tr>
</tbody>
</table>
<p><br><strong>Note:</strong> Some of these files are legitimate tools. The authoring organizations recommend organizations investigate or verify tool use prior to taking action, such as blocking.</p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 3. Malicious Files</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Filename</th>
<th role="columnheader">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>1 - Copy.bat</td>
<td>A batch script likely used to copy, stage, or move files during lateral movement or data collection.</td>
</tr>
<tr>
<td>CCleaner.exe/ CCleaner64.exe</td>
<td>A legitimate system utility; however, it is suspicious if deployed in enterprise environments for file cleanup or anti-forensics.</td>
</tr>
<tr>
<td>CCleaner*.exe / *.dll</td>
<td>A file used for potential masquerading or abuse of CCleaner components for execution or persistence.</td>
</tr>
<tr>
<td>dcsync.exe</td>
<td>A tool used to perform DCSync operations to extract Active Directory credentials; high-confidence credential theft activity.</td>
</tr>
<tr>
<td>domains.txt</td>
<td>An output file likely containing enumerated domain information.</td>
</tr>
<tr>
<td>DYRasWtb.exe</td>
<td>A suspected malicious executable.</td>
</tr>
<tr>
<td>libsmb2.dll</td>
<td>A library associated with Server Message Block (SMB) communication; may support lateral movement or file transfer.</td>
</tr>
<tr>
<td>Libwa*.dll</td>
<td>A suspicious library set; likely part of a custom toolset or malware framework; requires further analysis.</td>
</tr>
<tr>
<td>License.txt</td>
<td>A benign file that may accompany tool packages or be used for masquerading. In one instance, it accompanied the tool “S.P_Network Scanner.”</td>
</tr>
<tr>
<td>locker.dll</td>
<td>A potential ransomware or encryption-related component.</td>
</tr>
<tr>
<td>netscan.exe</td>
<td>A network scanning tool used for host discovery and enumeration.</td>
</tr>
<tr>
<td>netscan.lic / netscan.xml</td>
<td>Output or configuration files associated with network scanning activity.</td>
</tr>
<tr>
<td>netscanNEW.zip</td>
<td>Archive file potentially used to stage or transfer scanning tools.</td>
</tr>
<tr>
<td>nltest.exe</td>
<td>Legitimate Windows tool used for domain trust enumeration; suspicious when used outside admin workflows.</td>
</tr>
<tr>
<td>oui.txt</td>
<td>A MAC address vendor lookup output—network reconnaissance artifact.</td>
</tr>
<tr>
<td>ping.txt</td>
<td>An output file from network connectivity testing.</td>
</tr>
<tr>
<td>portable.dat</td>
<td>A potential configuration or staging file (context-dependent).</td>
</tr>
<tr>
<td>scan.xml</td>
<td>An output file from scanning/enumeration tools.</td>
</tr>
<tr>
<td>sharefinder.ps1</td>
<td>A PowerShell script used to enumerate network shares (reconnaissance).</td>
</tr>
<tr>
<td>Socks.exe</td>
<td>A tool used to establish SOCKS proxy for tunneling traffic.</td>
</tr>
<tr>
<td>Socks_werfault.exe</td>
<td>A binary likely masquerading to blend with Windows processes.</td>
</tr>
<tr>
<td>subs.txt</td>
<td>A possible staging file or list of targets/data for exfiltration.</td>
</tr>
<tr>
<td>svchost.exe</td>
<td>A legitimate Windows process; suspicious if located outside System32 or used for masquerading.</td>
</tr>
<tr>
<td>wa_3rd_party_host_*.exe</td>
<td>A file of suspicious binaries—likely part of SafePay threat actor toolset or masquerading components.</td>
</tr>
<tr>
<td>winrar.exe</td>
<td>A legitimate archiving tool frequently used for data staging prior to exfiltration.</td>
</tr>
<tr>
<td>AnyDesk.exe</td>
<td>A legitimate remote desktop tool for accessing and controlling computers over the internet; most of the time it is used to transfer malware to a victim’s system.</td>
</tr>
<tr>
<td>SharpShares.exe</td>
<td>A network scanning tool used for host discovery and enumeration.</td>
</tr>
<tr>
<td>AcronisDiskDirector-12.5 / acro.exe / DiskDirector.exe / Acronis.exe</td>
<td>A legitimate disk management tool.</td>
</tr>
<tr>
<td>b2.exe</td>
<td>A command-line tool for data exfiltration to Backblaze B2 cloud storage.</td>
</tr>
<tr>
<td>nxc.exe</td>
<td>The executable for NetExec, a legitimate network assessment tool used to enumerate systems, validate credentials, and manage remote operations across private networks.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 4. SHA-1 Hash Values</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Hash</th>
<th role="columnheader">File/Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>07353237350c35d6dc2c8f143b649cd07c71f62b</td>
<td>1.exe (ransomware binary)</td>
</tr>
<tr>
<td>b498a2683640c983bb069fa2ea9e67cef4a3797d</td>
<td>Locker.dll PE32 executable</td>
</tr>
<tr>
<td>BBFED53E3BB1F306F4DA97D995CF4AE5B73AD081</td>
<td>locker.dll</td>
</tr>
<tr>
<td>d711a5af5aed48a3b36b98f4fcf52809aebef7a2</td>
<td>nxc</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a id="Table5"></a><em><strong>Table 5. SHA-256 Hash Files</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Hash</th>
<th role="columnheader">File/Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>921df888aaabcd828a3723f4c9f5fe8b8379c6b7067d16b2ea10152300417eae</td>
<td>soc.dll</td>
</tr>
<tr>
<td>6c1d36df94ebe367823e73ba33cfb4f40756a5e8ee1e30e8f0ae55d47e220a6a</td>
<td>RunPE bundled DLL</td>
</tr>
<tr>
<td>e79608cf1d6b51324c14bef8883054c1238ed5f080222cc464810e6e14adc346</td>
<td>Injected PE</td>
</tr>
<tr>
<td>327b8b61eb446cc4f710771e44484f62b804ae3d262b57a56575053e2df67917</td>
<td>locker.dll PE32 executable</td>
</tr>
<tr>
<td>a0dc80a37eb7e2716c02a94adc8df9baedec192a77bde31669faed228d9ff526</td>
<td>locker.dll</td>
</tr>
<tr>
<td>BBDD3620A67AEDEC4B9A68B2C9CC880B6631215E129816AEA19902A6F4BC6F41</td>
<td>SharpShares.exe</td>
</tr>
</tbody>
</table>
<p>The following are IOC hostnames:</p>
<ul type="square">
<li>WIN-SBOE3CPNAL</li>
<li>WIN-3IUUOFVTQAR</li>
<li>WIN-DK18BI83M0S</li>
<li>WIN-I1HRRJHCEIV</li>
</ul>
<h2><a id="MITRE"></a><strong>MITRE ATT&amp;CK Tactics and Techniques </strong></h2>
<p>See <a href="#Table6"><strong>Table 6</strong></a> through <a href="#Table16"><strong>Table 16</strong></a><strong> </strong>for all referenced threat actor tactics and techniques in this advisory. For assistance with mapping malicious cyber activity to the MITRE ATT&amp;CK framework, see CISA and MITRE ATT&amp;CK’s <a href="https://www.cisa.gov/news-events/news/best-practices-mitre-attckr-mapping" title="Best Practices for MITRE ATT&amp;CK Mapping">Best Practices for MITRE ATT&amp;CK Mapping</a> and CISA’s <a href="https://github.com/cisagov/Decider/" target="_blank" title="Decider Tool">Decider Tool</a>. </p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a id="Table6"></a><em><strong>Table 6. Initial Access</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>External Remote Services</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1133/" target="_blank" title="T1133">T1133</a></td>
<td>SafePay threat actors use external remote services, such as VPNs or other tools, to externally connect to an internal network.</td>
</tr>
<tr>
<td>Exploit Public-Facing Application</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1190/" target="_blank" title="T1190">T1190</a></td>
<td>SafePay threat actors attempt to exploit a vulnerability within a system to gain access. Common vulnerabilities include software bugs, glitches, or misconfigurations.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 7. Execution</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Command and Scripting Interpreter: PowerShell</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1059/001/" target="_blank" title="T1059.001">T1059.001</a></td>
<td>SafePay threat actors use PowerShell, an interactive command-line interface and scripting environment contained within Windows, to identify code within a targeted network.</td>
</tr>
<tr>
<td>Command and Scripting Interpreter: Windows Command Shell </td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1059/003/" target="_blank" title="T1059.003">T1059.003</a></td>
<td>SafePay threat actors use the Windows command shell prompt to gain control of a component on a system that requires specific permissions depending on the command executed.</td>
</tr>
<tr>
<td>System Services: Service Execution</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1569/002/" target="_blank" title="T1569.002">T1569.002</a></td>
<td>SafePay threat actors use tools, such as PsExec, to execute commands on remote systems.</td>
</tr>
<tr>
<td>Command and Scripting Interpreter</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1059/" target="_blank">T1059</a></td>
<td>SafePay threat actors use Windows UAC to elevate a program’s privileges, enabling the execution of malicious commands or binaries.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 8. Persistence</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Account Manipulation</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1098/" target="_blank" title="T1098">T1098</a></td>
<td>SafePay threat actors establish persistence by gaining administrative privileges on existing accounts.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 9. Privilege Escalation</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Abuse Elevation Control Mechanism: Bypass User Account Control </td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1548/002/" target="_blank" title="T1548.002">T1548.002</a></td>
<td>SafePay threat actors use Windows UAC to elevate a program’s privileges and execute a task on an administrator-level permission scale.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 10. Stealth</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Obfuscated Files or Information: Software Packing</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1027/002/" target="_blank" title="T1027.002">T1027.002</a></td>
<td>SafePay threat actors use software packing to conceal malicious code by means of encrypting an executable to avoid detection.</td>
</tr>
<tr>
<td>Indicator Removal: File Deletion</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1070/004/" target="_blank" title="T1070.004">T1070.004</a></td>
<td>SafePay threat actors delete files associated with the intrusion activity to minimize their digital footprint and obfuscate malicious activities.</td>
</tr>
<tr>
<td>System Binary Proxy Execution</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1218/" target="_blank" title="T1218">T1218</a></td>
<td>SafePay threat actors proxy the execution of malicious content with a trusted binary, often a Microsoft-signed file, to bypass signature-based network defenses.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 11. Defense Impairment</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Disable or Modify Tools </td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1685/" target="_blank" title="T1685">T1685</a></td>
<td>SafePay threat actors disable security features, modify or delete registry keys or configuration files to impair functionality, and disable updates such as security patches on a system or network.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 12. Credential Access</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Brute Force</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1110/" target="_blank" title="T1110">T1110</a></td>
<td>SafePay threat actors gain access to accounts by implementing brute force password attacks.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 13. Lateral Movement</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Remote Services: Remote Desktop Protocol</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1021/001/" target="_blank" title="T1021.001">T1021.001</a></td>
<td>SafePay threat actors gain access to a valid account using RDP and typically disable cybersecurity features, such as Windows Defender, while using LOLBins.</td>
</tr>
<tr>
<td>Remote Services: SMB/Windows Admin Shares</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1021/002/" target="_blank" title="T1021.002">T1021.002</a></td>
<td>SafePay threat actors gain access to a valid account using SMB to enable lateral movement throughout a network.</td>
</tr>
<tr>
<td>Remote Services</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1021/" target="_blank" title="T1021">T1021</a></td>
<td>SafePay threat actors employ remote services to expand their presence within the compromised network.</td>
</tr>
<tr>
<td>Remote Services: Windows Remote Management</td>
<td><a href="https://attack.mitre.org/techniques/T1021/006/" target="_blank" title="T1021.006">T1021.006</a></td>
<td>SafePay threat actors use tools, such as WinRM, to execute commands on remote systems.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 14. Collection</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Archive Collected Data: Archive via Utility</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1560/001/" target="_blank" title="T1560.001">T1560.001</a></td>
<td>SafePay threat actors use utilities to compress or encrypt collected data prior to exfiltration to change the format of the data to one compatible for transportation.</td>
</tr>
<tr>
<td>Archive Collected Data: Archive via Library</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1560/002/" target="_blank" title="T1560.002">T1560.002</a></td>
<td>SafePay threat actors use credential dumpers, such as Mimikatz, for password exfiltration.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><em><strong>Table 15. Exfiltration</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Exfiltration Over Alternative Protocol</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1048/" target="_blank" title="T1048">T1048</a></td>
<td>SafePay threat actors exfiltrate data over an alternative protocol, including file transfer protocol, simple mail transfer protocol, HTTP/S, domain name system, SMB, or another network protocol variation that is not the main or current command and control channel.</td>
</tr>
<tr>
<td>Exfiltration Over Web Service</td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1567/" target="_blank" title="T1567">T1567</a></td>
<td>SafePay threat actors exfiltrate data over web services, such as OneDrive.</td>
</tr>
</tbody>
</table>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a id="Table16"></a><em><strong>Table 16. Impact</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">Technique Title</th>
<th role="columnheader">ID</th>
<th role="columnheader">Use</th>
</tr>
</thead>
<tbody>
<tr>
<td>Data Encrypted for Impact </td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1486/" target="_blank" title="T1486">T1486</a></td>
<td>SafePay threat actors encrypt data on targeted systems to disrupt access to a particular system or network service. They then demand a ransom payment in exchange for a decryption key.</td>
</tr>
<tr>
<td>Inhibit System Recovery </td>
<td><a href="https://attack.mitre.org/versions/v20/techniques/T1490/" target="_blank" title="T1490">T1490</a></td>
<td>SafePay threat actors disable services designed to assist in recovery of a corrupted system. In some cases, SafePay threat actors deleted all network-attached backups of company data.</td>
</tr>
</tbody>
</table>
<h2><strong>Incident Response</strong></h2>
<p>If a potential compromise is detected, but ransomware actors have not (yet) encrypted items, organizations should take the following actions:</p>
<ol>
<li><strong>Determine which hosts were compromised and isolate them</strong> by quarantining or taking them offline.</li>
<li><strong>Initiate threat hunting activities to scope the intrusion</strong>. Collect and review relevant artifacts, logs, and other data to identify threat actor TTPs, compromised devices and accounts, a timeline of activity, etc.</li>
<li><strong>Report the suspected compromise</strong> to the FBI and other agencies as appropriate (if located within the U.K., report the compromise to <a href="https://www.reportfraud.police.uk/" target="_blank">Report Fraud</a> or <a href="https://www.police.uk/pu/contact-us/" target="_blank">local police force</a>) (see the <a href="#Reporting"><strong>Reporting</strong></a><strong> </strong>section for contact information).</li>
<li><strong>Apply eviction countermeasures</strong>, including those listed below, to contain the incident and eradicate the threat actor from the network (<strong>Note:</strong> Start applying countermeasures after collecting enough threat hunting data to inform effective countermeasure selection; this will likely overlap with threat hunting activities). <br>
<ol type="a">
<li>Use CISA’s <a href="https://www.cisa.gov/eviction-strategies-tool?utm_source=&amp;utm_medium=CSAEviction" title="Eviction Strategies Tool">Eviction Strategies Tool</a> to assemble countermeasures for a systematic eviction plan—the tool comprises <strong>Playbook-NG</strong> (a web application) and <strong>COUN7ER</strong> (a database of post-compromise countermeasures mapped to adversary TTPs). <br>
<ol type="i">
<li>Use Playbook-NG and COUN7ER together to assemble a systematic eviction plan, or playbook, that leverages distinct countermeasures to contain and evict cyber threat actors. The playbook features a list of recommended response actions based on threat actor TTPs and includes each action’s intended outcome, preparatory steps, and associated risks. For more information, see CISA’s <a href="https://www.cisa.gov/resources-tools/resources/eviction-strategies-tool">Eviction Strategies Tool</a> fact sheet.</li>
</ol>
</li>
</ol>
</li>
<li><strong>Harden the network to prevent additional malicious activity</strong> (see <a href="#Mitigations"><strong>Mitigations</strong></a> for guidance).</li>
</ol>
<p>If compromise is detected and items have been encrypted, see the “Ransomware and Data Extortion Response Checklist” in CISA’s joint <a href="https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf" title="#StopRansomware Guide">#StopRansomware Guide</a>.</p>
<h2><a id="Mitigations"></a><strong>Mitigations</strong></h2>
<p>The authoring agencies recommend organizations implement the mitigations below to improve their cybersecurity posture on the basis of the threat actors’ activity. These mitigations align with the <a href="https://www.cisa.gov/cpg">Cross-Sector Cybersecurity Performance Goals (CPGs)</a> developed by CISA and the National Institute of Standards and Technology (NIST). The CPGs provide a minimum set of practices and protections that CISA and NIST recommend all organizations implement. CISA and NIST based the CPGs on existing cybersecurity frameworks and guidance to protect against the most common and impactful threats, tactics, techniques, and procedures. Visit CISA’s <a href="https://www.cisa.gov/cpg">CPGs</a> webpage for more information on the CPGs, including additional recommended baseline protections.</p>
<p>Organizations should implement the following mitigations:</p>
<ul type="square">
<li><strong>Prioritize remediating known exploited vulnerabilities (KEVs) and keep all operating systems, software, and firmware up to date</strong>, as timely patching is one of the most efficient and cost-effective steps an organization can take to minimize its exposure to cybersecurity threats; specifically, prioritize patching <a href="https://www.cisa.gov/known-exploited-vulnerabilities-catalog" title="KEVs">KEVs</a> in internet-facing systems. [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#MitigateKnownVulnerabilities2B" title="CPG 2.B">CPG 2.B</a>].<br>
<ul type="circle">
<li>Additionally, using <a href="https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk">Binding Operational Directive 26-04</a> offers a framework for patch prioritization based on technology type and steps for forensics triage. Under its implementation guidance, it offers guidance and steps to perform forensic triage for severe vulnerability cases.</li>
</ul>
</li>
<li><strong>Implement identity, credential, and access management (ICAM) policies across the organization and require MFA</strong> for all services to the greatest extent possible—particularly for webmail, VPNs, and accounts that access critical systems [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#ImplementMultifactorAuthentication3F" title="CPG 3.F">CPG 3.F</a>].</li>
<li><strong>Require all accounts</strong> with password logins (e.g., service accounts, admin accounts, and domain admin accounts) to comply with NIST’s <a href="https://pages.nist.gov/800-63-4/" target="_blank" title="digital identity guidelines">digital identity guidelines</a>; require employees to use long passwords and consider not requiring recurring password changes, as these can weaken security [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#EstablishMinimumPasswordStrength3B" title="CPG 3.B">CPG 3.B</a>].<br>
<ul type="circle">
<li>Use longer passwords consisting of at least 15 characters and no more than 64 characters in length.</li>
<li>Store passwords in a hashed format using industry-recognized password managers.</li>
<li>Add password user “salts” to shared login credentials.</li>
<li>Avoid reusing passwords [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#CreateUniqueCredentials3C" title="CPG 3.C">CPG 3.C</a>].</li>
<li>Implement multiple failed login attempt account lockouts [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#MonitorUnsuccessfulAutomatedLoginAttempts3E" title="CPG 3.E">CPG 3.E</a>].</li>
<li>Disable password “hints.”</li>
<li>Refrain from requiring password changes more frequently than once per year.<br><strong>Note:</strong> NIST guidance suggests favoring longer passwords instead of requiring frequent password resets. Frequent password resets are more likely to result in users developing password patterns cyber threat actors can easily decipher.</li>
</ul>
</li>
<li><strong>Maintain offline backups of data and regularly test and maintain backup and restoration processes</strong> [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#MaintainSystemBackupsRestorationAbility3O" title="CPG 3.O">CPG 3.O</a>]; implementing this practice helps organizations avoid severe operational interruptions and prevents scenarios in which data is irretrievable.</li>
<li><strong>Ensure all backup data is encrypted, immutable</strong> (i.e., cannot be altered or deleted), and covers the entire organization’s data infrastructure [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#UtilizeStrongEncryption3K" title="CPG 3.K">CPG 3.K</a>].</li>
<li><strong>Implement a recovery plan</strong> to maintain and retain multiple copies of sensitive or proprietary data and servers in a physically separate, segmented, and secure location (e.g., hard drives, storage devices, or the cloud) [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#ImplementLogicalPhysicalNetworkSegmentation3I" title="CPG 3.I">CPG 3.I</a>, <a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#MaintainSystemBackupsRestorationAbility3O" title="3.O">3.O</a>, <a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#ManageIncidentResponsePlans1C" title="1.C">1.C</a>].</li>
<li><strong>Segment networks</strong> to prevent the spread of ransomware, as network segmentation can help control traffic flows between, and access to, various subnetworks and restrict adversary lateral movement [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#ImplementLogicalPhysicalNetworkSegmentation3I" title="CPG 3.I">CPG 3.I</a>].</li>
<li><strong>Identify, detect, and investigate abnormal activity and potential traversal of the indicated ransomware with a network monitoring tool</strong> [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#IdentifyAdverseEvents4B">CPG 4.B</a>].<br>
<ul type="circle">
<li>To aid in detecting ransomware, implement a tool that logs and reports all network traffic, including lateral movement activity on a network.</li>
<li>Endpoint Detection and Response (EDR) tools are particularly useful for detecting lateral connections as they have insight into common and uncommon network connections for each host.</li>
</ul>
</li>
<li><strong>Filter network traffic</strong> by preventing unknown or untrusted origins from accessing remote services on internal systems—this prevents threat actors from directly connecting to remote access services that they have established for persistence.</li>
<li><strong>Review domain controllers, servers, workstations, and Active Directories</strong> for new, unactive and/or unrecognized accounts.</li>
<li><strong>Disable unused ports</strong>.</li>
<li><strong>Consider adding an email banner to emails received from outside of your organization.</strong> </li>
<li><strong>Audit user accounts</strong> with administrative privileges and configure access controls according to the principle of least privilege [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#AdministratorsMaintainSeparateUserandPrivilegedAccounts3G" title="CPG 3.G">CPG 3.G</a>].</li>
<li><strong>Implement time-based access for accounts set at the admin level and higher</strong>; for example, the Just-in-Time (JIT) access method provisions privileged access when needed and can support enforcement of the principle of least privilege (as well as the <a href="https://www.cisa.gov/resources-tools/resources/zero-trust-maturity-model">Zero Trust Maturity Model</a>).<br>
<ul type="circle">
<li>This is a process where a network-wide policy is set in place to automatically disable admin accounts at the Active Directory level when the account is not in direct need.</li>
<li>Individual users may submit their requests through an automated process that grants them access to a specified system for a set timeframe when they need to support the completion of a certain task.</li>
</ul>
</li>
<li><strong>Disable command-line and scripting activities and permissions,</strong> since privilege escalation and lateral movement often depend on software utilities running from the command line; if threat actors cannot run these tools, they will have difficulty escalating privileges and moving laterally [<a href="https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0#DisableAutorunMacrosByDefault3M" title="CPG 3.M">CPG 3.M</a>].</li>
</ul>
<p>These mitigations align with principles provided in the joint guide <a href="https://www.cisa.gov/resources-tools/resources/secure-by-design" title="Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software">Shifting the Balance of Cybersecurity Risk: Principles and Approaches for Secure by Design Software</a>. CISA urges software manufacturers to take ownership of improving the security outcomes of their customers by applying these and other secure by design tactics. By implementing secure by design tactics, software manufacturers can make their product lines secure “out of the box” without requiring customers to make additional configuration changes, purchasing product security add-in software and logs, monitoring, and making frequent security updates.</p>
<h2><strong>Validate Security Controls</strong></h2>
<p>In addition to applying mitigations, the authoring agencies recommend exercising, testing, and validating your organization&#x27;s security program against the threat behaviors mapped to the MITRE ATT&amp;CK for Enterprise framework in this advisory.</p>
<p>To get started:</p>
<ol>
<li>Select an ATT&amp;CK technique described in this advisory (see <a href="#Table6"><strong>Table 6</strong></a> to <a href="#Table16"><strong>Table 16</strong></a>).</li>
<li>Align your security technologies against the technique.</li>
<li>Test your technologies against the technique.</li>
<li>Analyze your detection and prevention technologies’ performance.</li>
<li>Repeat the process for all security technologies to obtain a set of comprehensive performance data.</li>
<li>Tune your security program, including people, processes, and technologies, based on the data generated by this process.</li>
</ol>
<p>The authoring agencies recommend continually testing your security program, at scale, in a production environment to ensure optimal performance against the MITRE ATT&amp;CK techniques identified in this advisory.</p>
<h2><strong>Resources</strong></h2>
<ul type="square">
<li><a href="https://www.cisa.gov/stopransomware" title="Stopransomware.gov">Stopransomware.gov</a> is a whole-of-government approach that provides one central location for ransomware resources and alerts.</li>
<li>CISA’s <a href="https://www.cisa.gov/stopransomware/ransomware-guide" title="#StopRansomware Guide">#StopRansomware Guide</a> provides organizations with comprehensive best practices to mitigate the risk of ransomware attacks.</li>
<li>CISA’s <a href="https://www.cisa.gov/known-exploited-vulnerabilities-catalog" title="Known Exploited Vulnerabilities Catalog">Known Exploited Vulnerabilities Catalog</a> is an authoritative resource for organizations to support improvement of their patch management best practices.</li>
<li>CISA’s <a href="https://www.cisa.gov/topics/cybersecurity-best-practices/multifactor-authentication">Multifactor Authentication</a> webpage provides best practices for network defenders to mitigate threats to accounts and systems that use MFA.</li>
<li>CISA’s <a href="https://www.cisa.gov/cyber-hygiene-services" title="Cyber Hygiene Services">Cyber Hygiene Services</a> help organizations reduce the risk of a successful cyberattack.</li>
<li>USSS’s <a href="https://www.secretservice.gov/investigations/cyberincident" target="_blank" title="Preparing for a Cyber Incident">Preparing for a Cyber Incident</a> outlines basic steps an organization can take before, during, and after a cyber incident.</li>
<li>CISA’s Cyber Security Evaluation Tool (CSET) provides a systematic, disciplined, and repeatable approach for evaluating an organization’s security posture; see <a href="https://www.cisa.gov/downloading-and-installing-cset" title="Downloading and Installing CSET">Downloading and Installing CSET</a> for step-by-step guidance to help your organization evaluate cybersecurity practices on your networks.</li>
<li>CISA’s <a href="https://www.cisa.gov/resources-tools/services/ransomware-risk-assessment" title="Ransomware Risk Assessment">Ransomware Risk Assessment</a> helps assess an organization’s ability to counteract a ransomware infection.</li>
<li>Department of Health and Human Services’ <a href="https://hhscyber.hhs.gov/cybersecurity-performance-goals.html" target="_blank" title="Cybersecurity Performance Goals">Cybersecurity Performance Goals</a> is a resource to help healthcare organizations implement high-impact cybersecurity practices.</li>
<li>CISA’s <a href="https://www.cisa.gov/news-events/directives/bod-26-04-prioritizing-security-updates-based-risk">Binding Operational Directive 26-04: Prioritizing Security Updates Based on Risk</a> and its <a href="https://www.cisa.gov/news-events/directives/bod-26-04-implementation-guidance-prioritizing-security-updates-based-risk">implementation guidance</a> </li>
<li>CISA’s <a href="https://www.cisa.gov/topics/industrial-control-systems/ci-fortify">CI Fortify: Strengthening Resilience Across Critical Infrastructure</a></li>
<li>CISA’s <a href="https://www.cisa.gov/eviction-strategies-tool">Eviction Strategies Tool</a> enables incident response teams to quickly turn observed behaviors into remediation plans</li>
<li>U.K.’s <a href="https://www.ncsc.gov.uk/" target="_blank">National Cyber Security Centre</a> </li>
<li>U.K.’s <a href="https://www.nationalcrimeagency.gov.uk/what-we-do/crime-threats/cyber-crime" target="_blank">National Crime Agency</a> </li>
</ul>
<h2><a id="Reporting"></a><strong>Reporting</strong></h2>
<p>Your organization has no obligation to respond or provide information to the FBI and other authoring agencies in response to this joint advisory. If, after reviewing the information provided, your organization decides to provide information to the FBI or other authoring agencies, reporting must be consistent with applicable state and federal laws.</p>
<p>The FBI and other authoring agencies are interested in any information, to include boundary logs showing communication to and from foreign IP addresses, a sample ransom note, communications with threat actors, Bitcoin wallet information, decryptor files, and/or a benign sample of an encrypted file.</p>
<p>Additional details of interest include a targeted company point of contact, status and scope of infection, estimated loss, operational impact, transaction IDs, date of infection, date detected, initial attack vector, and host- and network-based indicators.</p>
<p>The authoring agencies do not encourage paying ransom as payment does not guarantee victim files will be recovered. Furthermore, payment may also embolden adversaries to target additional organizations, encourage other criminal actors to engage in the distribution of ransomware, and/or fund illicit activities. Regardless of whether you or your organization have decided to pay the ransom, the FBI and CISA urge you to promptly report ransomware incidents to the FBI’s <a href="https://www.ic3.gov/Home/ComplaintChoice" target="_blank" title="Internet Crime Complaint Center (IC3)">Internet Crime Complaint Center (IC3)</a>, a <a href="https://www.fbi.gov/contact-us/field-offices" target="_blank" title="local FBI field office">local FBI field office</a>, a <a href="https://www.secretservice.gov/contact/field-offices" target="_blank" title="local USSS Field Office">local USSS Field Office</a>, or CISA via the agency’s <a href="https://www.cisa.gov/report" title="Incident Reporting System">Incident Reporting System</a> or its 24/7 Operations Center (<a href="mailto:contact@cisa.dhs.gov" title="contact@cisa.dhs.gov">contact@cisa.dhs.gov</a>) or by calling 1-844-Say-CISA (1-844-729-2472).</p>
<p>In the U.K., report incidents of a cybercrime or fraud at the UK’s <a href="https://www.reportfraud.police.uk/" target="_blank">Home for Reporting Cyber Crime &amp; Fraud</a> or 0300-123-2040, your <a href="https://www.police.uk/pu/contact-us/" target="_blank">local police force</a>, or use the non-emergency number 101.</p>
<h2><strong>Disclaimer</strong></h2>
<p>The information in this report is being provided “as is” for informational purposes only. CISA and the FBI/USSS do not endorse any commercial entity, product, company, or service, including any entities, products, or services linked within this document. Any reference to specific commercial entities, products, processes, or services by service mark, trademark, manufacturer, or otherwise, does not constitute or imply endorsement, recommendation, or favoring by the FBI, CISA, or USSS.</p>
<p>The authoring agencies recognize that infrastructure used for malicious activity may be hosted on cloud or virtualized platforms where IP addresses can be dynamically or temporarily assigned. As a result, an address associated with malicious activity at one point in time may later be reassigned to benign services. Accordingly, these indicators should be interpreted as historically observed infrastructure within the activity window and should be corroborated with current network telemetry or additional intelligence sources when used for defensive or investigative purposes.</p>
<h2><strong>Version History</strong></h2>
<p><strong>October 20, 2026</strong>: Initial version.</p>

<p class="synd-source">Originally published by <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a>. Read the original at <a href="https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-293a">CISA / US Department of Homeland Security</a>.</p>
