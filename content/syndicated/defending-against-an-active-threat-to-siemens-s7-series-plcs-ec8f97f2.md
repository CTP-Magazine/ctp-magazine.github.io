---
title: "Defending Against an Active Threat to Siemens S7 Series PLCs"
date: 2026-08-14T20:06:03+00:00
publisher: "CISA / US Department of Homeland Security"
feed: "CISA Advisories"
topic: cybersecurity-privacy
class: "FULL TEXT"
original_url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a"
site: "https://www.cisa.gov/uscert/ncas/"
teaser: "Executive summary Note: This advisory relates to an active threat to Siemens S7 Series programmable logic controllers (PLCs). However, ongoing PLC targeting activity is broader than Siemens PLCs. All PLC owners and operators should apply relevant mitigations to reduce the risk to their devices and …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/defending-against-an-active-threat-to-siemens-s7-series-plcs-ec8f97f2/Ladislaus-IV-defending-Hungary-against-Cumans-c.-1282.jpg"
image_credit: "Unknown authorUnknown author"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3ALadislaus_IV_defending_Hungary_against_Cumans%2C_c._1282.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a> &middot; August 14, 2026 &middot; via CISA Advisories</p>

<h2><strong>Executive summary</strong></h2>
<p><em><strong>Note:</strong> This advisory relates to an active threat to Siemens S7 Series programmable logic controllers (PLCs). However, ongoing PLC targeting activity is broader than Siemens PLCs. All PLC owners and operators should apply relevant mitigations to reduce the risk to their devices and systems. The Siemens-specific content in this advisory should be understood and applied as one subset of the wider threat landscape.</em></p>
<p><strong>Top Mitigations</strong></p>
<ul type="disc">
<li><strong>Inventory&nbsp;</strong>all Siemens S7 Series programmable logic controllers (PLCs)</li>
<li><strong>Apply&nbsp;</strong>critical security patches<strong>&nbsp;</strong></li>
<li><strong>Ensure&nbsp;</strong>PLCs are <strong>not&nbsp;</strong>accessible<strong>&nbsp;</strong>from the Internet</li>
<li><strong>Strengthen&nbsp;</strong>access controls</li>
<li><strong>Monitor&nbsp;</strong>for unauthorized activity</li>
<li><strong>Harden&nbsp;</strong>PLC services, protocols, and ladder logic integrity<strong>&nbsp;</strong></li>
<li><strong>Hunt&nbsp;</strong>for anomalies that may indicate a compromise</li>
</ul>
<p>The National Security Agency (NSA), Cybersecurity and Infrastructure Security Agency (CISA), Federal Bureau of Investigation (FBI), Department of Energy (DOE), and Environmental Protection Agency (EPA)—hereafter referred to as the authoring agencies—are releasing this Cybersecurity Advisory to warn owners and operators of industrial control systems (ICSs) of an active cyber threat to Siemens S7 Series PLCs and provide relevant mitigations to protect and defend them.&nbsp;</p>
<p>The threat actors are conducting reconnaissance and capability development against U.S.-based Siemens PLC installations using AI-generated exploitation scripts disguised as legitimate monitoring tools. The actors leverage Internet scanning services to find Internet-exposed PLCs running outdated software or that are otherwise poorly protected. The U.S. critical infrastructure sectors most targeted by this threat activity include <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/critical-manufacturing-sector">Critical Manufacturing</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/energy-sector">Energy</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/water-and-wastewater-sector">Water and Wastewater</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/chemical-sector">Chemical</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/food-and-agriculture-sector">Food and Agriculture</a>, and <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/commercial-facilities-sector">Commercial Facilities</a>. This is not a theoretical risk—it is an active threat. Depending on the specific circumstances, exploitation of poorly protected PLCs&nbsp;could lead to disruption of critical industrial processes, safety incidents, downtime or equipment damage, compromise of sensitive data, compliance violations, and cascading impacts across interconnected systems.&nbsp;</p>
<p>The authoring agencies urge all owners and operators of operational technology (OT) systems using Siemens S7 Series and other PLC devices to proactively check their systems:</p>
<ul type="disc">
<li>are properly protected with all applicable security patches and updates,&nbsp;</li>
<li>are isolated from the Internet wherever possible,&nbsp;</li>
<li>have strong access controls, and&nbsp;</li>
<li>employ security tooling to monitor ICS environments for anomalous or malicious activity.</li>
</ul>
<p>These mitigations are particularly important for owners and operators who work with third-party service providers or system integrators who may have remote access to PLCs, as the asset owners may not realize that their systems are exposed and at risk.</p>
<h2><strong>Technical details</strong></h2>
<p><strong>Note:</strong>&nbsp;This advisory uses the <a href="https://attack.mitre.org/versions/v19/matrices/ics/" target="_blank">MITRE ATT&amp;CK<sup>®</sup>&nbsp;Matrix for ICS</a><a href="#Note1"><strong><sup>1</sup></strong></a> framework, version 19, and the&nbsp;<a href="https://attack.mitre.org/versions/v19/matrices/enterprise/" target="_blank" title="MITRE ATTACK Matrix for Enterprise">MITRE ATT&amp;CK&nbsp;Matrix for Enterprise</a>&nbsp;framework, version 19.&nbsp;This advisory also uses <a href="https://d3fend.mitre.org/" target="_blank">MITRE D3FEND<sup>TM</sup></a>, version 1.5.0. See <a href="#AppA"><strong>Appendix A</strong></a> and <a href="#AppB"><strong>Appendix B</strong></a> for tables of the activity mapped to MITRE ATT&amp;CK and MITRE D3FEND tactics, techniques, and countermeasures.</p>
<h3><em><strong>Threat actor targeting</strong></em></h3>
<p>Threat actors are actively targeting the following Siemens PLC models:</p>
<ul type="disc">
<li><strong>S7-200 Series</strong>&nbsp;(all CPU variants)</li>
<li><strong>S7-300 Series</strong>&nbsp;(all CPU variants including 314, 315, 317 models)</li>
<li><strong>S7-400 Series</strong>&nbsp;(all CPU variants)</li>
<li><strong>S7-1200 Series</strong>&nbsp;(CPU 1211C, 1212C, 1214C, 1215C, 1217C variants)</li>
<li><strong>S7-1500 Series</strong>&nbsp;(all CPU variants, including F-series safety controllers)</li>
</ul>
<p>Threat actors are using AI assistance to generate exploitation scripts using publicly available information on these Siemens S7 Series PLCs for initial access, credential access, denial of service, and other objectives. If these PLCs are exposed to the Internet or insufficiently segmented, then threat actors can exploit various critical and high severity known vulnerabilities in these PLCs.</p>
<p><strong>Note:</strong>&nbsp;Using AI to generate exploitation scripts represents an evolution in threat actor capabilities, dramatically reducing the technical expertise and time required to develop working ICS exploitation scripts and malicious tools. In addition, AI enables adversaries to rapidly leverage additional attack vectors and adapt to defensive measures. Threat actors can easily collect public information about vulnerabilities and weaknesses, find exposed and exploitable PLCs, and use AI-generated scripts to act on that information. If PLCs are exposed to the Internet, they are at high risk for exploitation.&nbsp;</p>
<p>Threat actors are leveraging open source industrial automation libraries—specifically <code>snap7.dll</code>/<code>python-snap7</code>—combined with AI-assisted scripting to create custom tools that mimic legitimate OT monitoring solutions. These tools provide read/write access to Siemens S7 Series PLC memory, configuration data, and ladder logic programs via the S7comm protocol.</p>
<h3><em><strong>Threat actor techniques</strong></em></h3>
<p>Threat actors are:</p>
<ul type="disc">
<li><strong>Using Internet scanning services</strong>&nbsp;(e.g., Censys, ZoomEye) to identify Internet-exposed or insufficiently segmented Siemens S7 Series PLCs [<a href="https://attack.mitre.org/versions/v19/techniques/T1596/005/" target="_blank">T1596.005</a>]</li>
<li><strong>Rapidly iterating exploit code</strong>&nbsp;through AI-assisted development, lowering technical barriers to ICS attacks [<a href="https://attack.mitre.org/versions/v19/techniques/T1587/004/" target="_blank">T1587.004</a>, <a href="https://attack.mitre.org/versions/v19/techniques/T1588/007/" target="_blank">T1588.007</a>]</li>
<li><strong>Taking advantage of insecure credentials</strong> to access exposed devices that have unconfigured (default) or minimally configured authentication [<a href="https://attack.mitre.org/versions/v19/techniques/T1694/" target="_blank">T1694</a>]</li>
<li><strong>Deploying AI-generated Python scripts</strong>&nbsp;that incorporate the <code>snap7.dll</code> library from public repositories [<a href="https://attack.mitre.org/versions/v19/techniques/T0834/" target="_blank">T0834</a>] to gain read/write access to the PLC and mimic legitimate tools</li>
<li><strong>Masquerading malicious scripts as legitimate monitoring tools</strong>&nbsp;to evade detection by security teams [<a href="https://attack.mitre.org/versions/v19/techniques/T0849/" target="_blank">T0849</a>]</li>
<li><strong>Conducting read/write operations</strong>&nbsp;on data blocks, potentially for reconnaissance, capability testing, or pre-positioning for effects operations [<a href="https://attack.mitre.org/versions/v19/techniques/T0893/" target="_blank">T0893</a>, <a href="https://attack.mitre.org/versions/v19/techniques/T0821/" target="_blank">T0821</a>]</li>
</ul>
<p>The authoring agencies assess this activity pattern is likely intended as persistent reconnaissance in targeted sectors and facilities to develop capabilities and prepare to cause operational effects against critical infrastructure. For capability development, actors are testing and refining their exploitation techniques against specific PLC models to improve their ability to compromise the PLCs. To prepare for operational effects, actors are leveraging read access to understand target environments, enabling preparation and positioning for future write operations to cause disruption or other operational impacts.</p>
<h3><em><strong>Potential operational impacts</strong></em></h3>
<p>The U.S. critical infrastructure sectors most targeted by this threat activity include <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/critical-manufacturing-sector">Critical Manufacturing</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/energy-sector">Energy</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/water-and-wastewater-sector">Water and Wastewater</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/chemical-sector">Chemical</a>, <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/food-and-agriculture-sector">Food and Agriculture</a>, and <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/commercial-facilities-sector">Commercial Facilities</a>. Additionally, Siemens S7 Series PLCs are used in other sectors, including the <a href="https://www.cisa.gov/topics/critical-infrastructure-security-and-resilience/critical-infrastructure-sectors/defense-industrial-base-sector">Defense Industrial Base (DIB)</a>, and could be targeted there as well. Unauthorized access to PLCs could result in:</p>
<ul type="disc">
<li><strong>Disruption of critical industrial processes</strong>&nbsp;affecting production throughput, product quality, and public services</li>
<li><strong>Safety incidents affecting personnel</strong>&nbsp;through manipulation of safety interlocks, emergency shutdown systems, or process parameters</li>
<li><strong>Equipment damage and extended operational downtime</strong>&nbsp;from process upsets, improper sequencing, or forced equipment operation outside design parameters</li>
<li><strong>Compromise of sensitive operational data</strong>,&nbsp;including proprietary process recipes, control strategies, and facility configurations</li>
<li><strong>Cascading impacts across interconnected systems</strong>&nbsp;affecting supply chains, dependent facilities, and integrated business operations</li>
<li><strong>Regulatory compliance violations</strong>&nbsp;and potential liability from process safety management failures</li>
</ul>
<h2><strong>Mitigation actions</strong></h2>
<p>Since threat actors are developing capabilities using AI to compromise PLCs using known vulnerabilities, misconfigurations, and other weaknesses and then may use compromised PLCs to interfere with normal operations, the authoring agencies urge organizations to implement comprehensive defense-in-depth strategies, in addition to Common Vulnerabilities and Exposures (CVE) remediation, to protect and defend their PLCs.</p>
<h3><em><strong>Detection opportunities</strong></em></h3>
<p>Organizations should implement detection strategies and hunt for anomalies that may indicate a compromise, focusing on [<a href="https://d3fend.mitre.org/technique/d3f:PlatformMonitoring/" target="_blank">D3-PM</a>]:</p>
<ul type="disc">
<li><strong>Anomalous S7comm behavior:</strong>&nbsp;Connections from non-engineering workstations, unusual data block access patterns, or write operations outside change windows</li>
<li><strong>Reconnaissance indicators:</strong>&nbsp;Sequential IP scanning on port <code>102</code>, repeated connection attempts with varying parameters, or enumeration of CPU properties</li>
<li><strong>Tool artifacts:</strong>&nbsp;<code>Snap7.dll</code> library usage outside approved engineering workstations, Python scripts with S7comm functionality, or unauthorized monitoring software installations</li>
<li><strong>Temporal anomalies:</strong>&nbsp;S7comm activity during off-hours, unexpected connection patterns consistent with automated scripting rather than human operators, or configuration changes without corresponding work orders or change tickets</li>
<li><strong>Geographic anomalies:</strong>&nbsp;Connections originating from unexpected countries or IP ranges not associated with vendors or integrators</li>
</ul>
<h3><em><strong>Preventative hardening actions</strong></em></h3>
<p>To counter threats to PLCs, the authoring agencies recommend all PLC owners and operators follow the mitigations in joint guidance <a href="https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology">Primary Mitigations to Reduce Cyber Threats to Operational Technology</a>.</p>
<p>To harden Siemens S7 Series PLCs, the authoring agencies strongly urge all owners implement the hardening steps below. Entities that rely on systems integrators or third-party managed service providers should share this advisory with those parties and request implementation of the following mitigations:</p>
<h4><strong>1. Conduct an immediate inventory of all Siemens S7 Series PLCs in your environment [</strong><a href="https://d3fend.mitre.org/technique/d3f:HardwareComponentInventory/" target="_blank"><strong>D3-HCI</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Verify current firmware versions for all S7-200, S7-300, S7-400, S7-1200, and S7-1500 controllers against backup gold copy</li>
<li>Identify any systems directly or indirectly accessible from untrusted networks</li>
<li>Map all engineering workstations with Totally Integrated Automation (TIA) Portal, STEP 7, or S7 programming access</li>
</ul>
<h4><strong>2. Apply critical security patches as soon as possible [</strong><a href="https://d3fend.mitre.org/technique/d3f:SoftwareUpdate/"><strong>D3-SU</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Update Siemens S7 Series PLC firmware to the latest versions that address known vulnerabilities</li>
<li>Prioritize Internet-facing or demilitarized zone (DMZ)-resident controllers</li>
<li>Update TIA Portal and STEP 7 software to current versions</li>
<li>Consult <a href="https://www.siemens.com/en-us/content/cert-services/#6cOXgBJ3xa94mcOefayaUh" target="_blank">Siemens ProductCERT advisories</a> for information on known vulnerabilities, along with relevant workarounds and mitigations</li>
<li>Test all updates in a development environment before production deployment</li>
</ul>
<h4><strong>3. Verify network segmentation and ensure PLCs are NOT accessible from the Internet [</strong><a href="https://d3fend.mitre.org/technique/d3f:NetworkIsolation/" target="_blank"><strong>D3-NI</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Audit firewall rules for any exposed S7comm services (Transmission Control Protocol [TCP] port <code>102</code>)</li>
<li>Block TCP port <code>102</code> at perimeter firewalls entirely</li>
<li>Implement a DMZ architecture that separates OT and IT networks</li>
<li>Deploy unidirectional gateways for data historian connections where appropriate</li>
<li>Verify there is no unauthorized routing between corporate and industrial networks</li>
</ul>
<h4><strong>4. Review and strengthen access controls [</strong><a href="https://d3fend.mitre.org/technique/d3f:NetworkAccessMediation/" target="_blank"><strong>D3-NAM</strong></a><strong>, </strong><a href="https://d3fend.mitre.org/technique/d3f:CredentialHardening/" target="_blank"><strong>D3-CH</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Restrict TIA Portal/STEP 7 access to authorized engineering workstations only by MAC/IP allowlisting on PLCs</li>
<li>Enable PLC password protection on all Siemens S7 Series controllers&nbsp;</li>
<li>Configure protection levels (such as write protection and read/write protection) on Siemens S7 Series devices</li>
<li>Remove or change default SNMP community strings</li>
<li>Implement application allowlisting on all engineering workstations</li>
<li>Enable multi-factor authentication for all remote access to OT networks</li>
</ul>
<h4><strong>5. Enable comprehensive logging and monitoring [</strong><a href="https://d3fend.mitre.org/technique/d3f:PlatformMonitoring/" target="_blank"><strong>D3-PM</strong></a><strong>, </strong><a href="https://d3fend.mitre.org/technique/d3f:NetworkTrafficAnalysis/" target="_blank"><strong>D3-NTA</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Deploy ICS-aware intrusion detection&nbsp;(e.g., Claroty, Dragos Platform, Nozomi Networks, or similar)</li>
<li>Monitor all S7comm traffic on TCP port <code>102</code>&nbsp;for connections outside maintenance windows</li>
<li>Alert on unauthorized PUT/GET operations, especially write commands to data blocks or configuration areas of memory</li>
<li>Log all TIA Portal/STEP 7 connections to PLCs with timestamps and source IPs</li>
<li>Establish a baseline for legitimate behavior and configure monitoring tools to alert on deviations</li>
<li>Monitor for Python processes with <code>snap7.dll</code> library imports on engineering workstations</li>
<li>Watch for sequential IP scanning patterns or block reads of configuration data</li>
</ul>
<h4><strong>6. Implement S7-specific hardening measures [</strong><a href="https://d3fend.mitre.org/technique/d3f:ApplicationConfigurationHardening/" target="_blank"><strong>D3-ACH</strong></a><strong>]:</strong></h4>
<ul type="disc">
<li>Disable web servers on Siemens S7 Series devices if not operationally required</li>
<li>Disable unused communication protocols (such as Modbus TCP and PROFINET, if they are not required)</li>
<li>Configure connection resources to limit simultaneous S7comm sessions</li>
<li>Enable TIA Portal/STEP 7 “complete restart protection” and “know-how protection” features where available</li>
<li>Evaluate for ladder logic changes in online/offline modes</li>
</ul>
<h4><strong>7. Contact Siemens for model-specific guidance:</strong></h4>
<ul type="disc">
<li>Engage Siemens Technical Support for hardening recommendations specific to your CPU models and firmware versions</li>
<li>Verify patch compatibility with your specific operational environment and third-party integrations</li>
<li>Request assistance with protection level configuration and access control implementation</li>
</ul>
<h2><strong>Conclusion</strong></h2>
<p>There is an active threat targeting Internet-exposed Siemens S7 Series PLCs. The combination of known vulnerabilities, accessible exploitation libraries, and AI-assisted development creates a high-probability attack scenario against inadequately protected PLC installations. Organizations should treat this Cybersecurity Advisory with urgency and coordinate response efforts across security, engineering, executive leadership, plant operations, and vendor support teams to implement the recommended detection and hardening actions.</p>
<h2><strong>Resources</strong></h2>
<ul>
<li><a href="https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology">Primary Mitigations to Reduce Cyber Threats to Operational Technology</a></li>
<li><a href="https://www.ic3.gov/CSA/2026/260114.pdf" target="_blank">Secure connectivity principles for Operational Technology (OT): How organisations should design, secure, and manage connectivity in OT</a></li>
<li><a href="https://media.defense.gov/2022/Sep/22/2003083007/-1/-1/0/CSA_ICS_Know_the_Opponent_.PDF" target="_blank">Control System Defense: Know the Opponent</a></li>
</ul>
<h2><strong>Incident reporting&nbsp;</strong></h2>
<p>U.S. organizations are encouraged to report suspicious or criminal activity related to information in this advisory to CISA and/or the FBI. Contact CISA via CISA’s 24/7 Operations Center at <a href="mailto:contact@cisa.dhs.gov">contact@cisa.dhs.gov</a> or 1-844-Say-CISA (1-844-729-2472). File a claim with FBI’s <a href="https://ic3.gov/" target="_blank">Internet Crime Complaint Center</a> (IC3) or contact your local <a href="https://www.fbi.gov/contact-us/field-offices" target="_blank">FBI field office</a>. When available, please include the following information regarding the incident:&nbsp;</p>
<ul type="disc">
<li>Date, time, and location of the incident;</li>
<li>Type of activity;</li>
<li>Number of people affected;</li>
<li>Type of equipment used for the activity; and</li>
<li>Name of the submitting company or organization, and a designated point of contact.</li>
</ul>
<p>Entities required to report incidents to DOE should follow established reporting requirements, as appropriate. For other energy sector inquiries, contact <a href="mailto:EnergySRMA@hq.doe.gov">EnergySRMA@hq.doe.gov</a>.</p>
<p>In addition, consider contacting Siemens ProductCERT via <a href="https://www.siemens.com/cert" target="_blank">https://www.siemens.com/cert</a>&nbsp;or email&nbsp;<a href="mailto:productcert@siemens.com">productcert@siemens.com</a>.&nbsp;</p>
<p><em><strong>Disclaimer of endorsement</strong></em><br>The information and opinions contained in this document are provided "as is" and without any warranties or guarantees. Reference herein to any specific commercial products, process, or service by trade name, trademark, manufacturer, or otherwise, does not constitute or imply its endorsement, recommendation, or favoring by the United States Government, and this guidance shall not be used for advertising or product endorsement purposes.</p>
<p><em><strong>Purpose</strong></em><br>This document was developed in furtherance of the authoring agencies’ cybersecurity missions, including their responsibilities to identify and disseminate threats and to develop and issue cybersecurity specifications and mitigations. This information may be shared broadly to reach all appropriate stakeholders.</p>
<p><em><strong>Contact</strong></em><br>Cybersecurity Report Feedback:&nbsp;<a href="mailto:CybersecurityReports@nsa.gov">CybersecurityReports@nsa.gov</a></p>
<p>Defense Industrial Base Inquiries and Cybersecurity Services:&nbsp;<a href="mailto:DIB_Defense@cyber.nsa.gov">DIB_Defense@cyber.nsa.gov</a></p>
<p>Media Inquiries / Press Desk: NSA Media Relations: 443-634-0721,&nbsp;<a href="mailto:MediaRelations@nsa.gov">MediaRelations@nsa.gov</a></p>
<p>Contact Siemens ProductCERT for up-to-date information about the security of Siemens products or to report cybersecurity vulnerabilities at&nbsp;<a href="mailto:productcert@siemens.com">productcert@siemens.com</a>. For support with increasing the security of installed Siemens PLCs, contact Siemens Industrial Cybersecurity Services at&nbsp;<a href="mailto:services.automation@siemens.com">services.automation@siemens.com</a>. See&nbsp;<a href="https://www.siemens.com/en-us/content/cert-services/" target="_blank">Siemens ProductCERT and Siemens CERT</a> for more information.</p>
<h2><a class="ck-anchor" id="AppA"><strong>Appendix A</strong></a><strong>: MITRE ATT&amp;CK tactics and techniques</strong></h2>
<p>See <a href="#Table1"><strong>Table 1</strong></a><strong> </strong>for the threat actor tactics and techniques referenced in this advisory.</p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a class="ck-anchor" id="Table1"></a><em><strong>Table 1: MITRE ATT&amp;CK tactics and techniques</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">
<p class="text-align-center"><strong>Tactic</strong></p>
</th>
<th role="columnheader">
<p class="text-align-center"><strong>Technique Title</strong></p>
</th>
<th role="columnheader">
<p class="text-align-center"><strong>ID</strong></p>
</th>
<th role="columnheader">
<p class="text-align-center"><strong>Use</strong></p>
</th>
</tr>
</thead>
<tbody>
<tr>
<td>Reconnaissance</td>
<td>Search Open Technical Databases: Scan Databases</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T1596/005/" target="_blank">T1596.005</a></td>
<td>Using Internet scanning services&nbsp;to identify Internet-exposed or poorly segmented Siemens S7 Series PLCs</td>
</tr>
<tr>
<td>Resource Development</td>
<td>Develop Capabilities: Exploits</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T1587/004/" target="_blank">T1587.004</a></td>
<td>Developing exploits for known Siemens S7 Series PLC vulnerabilities</td>
</tr>
<tr>
<td>Resource Development</td>
<td>Obtain Capabilities: Artificial Intelligence</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T1588/007/" target="_blank">T1588.007</a></td>
<td>Rapidly iterating exploit code&nbsp;through AI-assisted development</td>
</tr>
<tr>
<td>Execution</td>
<td>Native API</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T0834/" target="_blank">T0834</a></td>
<td>Deploying AI-generated Python scripts&nbsp;incorporating the <code>snap7.dll</code> library</td>
</tr>
<tr>
<td>Execution</td>
<td>Modify Controller Tasking</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T0821/" target="_blank">T0821</a></td>
<td>Conducting write operations&nbsp;on data blocks, potentially for pre-positioning for effects operations</td>
</tr>
<tr>
<td>Evasion</td>
<td>Masquerading</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T0849/" target="_blank">T0849</a></td>
<td>Masquerading as legitimate monitoring tools&nbsp;to evade detection</td>
</tr>
<tr>
<td>Lateral Movement</td>
<td>Insecure Credentials</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T1694/" target="_blank">T1694</a></td>
<td>Accessing exposed devices that have unconfigured (default) or minimally configured authentication</td>
</tr>
<tr>
<td>Collection</td>
<td>Data from Local System</td>
<td><a href="https://attack.mitre.org/versions/v19/techniques/T0893/" target="_blank">T0893</a></td>
<td>Conducting read operations&nbsp;on data blocks, potentially for reconnaissance</td>
</tr>
</tbody>
</table>
<h2><a class="ck-anchor" id="AppB"><strong>Appendix B</strong></a><strong>: MITRE D3FEND countermeasures</strong></h2>
<p>See <a href="#Table2"><strong>Table 2</strong></a> for a mapping of several of the cybersecurity countermeasures mentioned in this advisory.</p>
<table class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><a class="ck-anchor" id="Table2"></a><em><strong>Table 2: MITRE D3FEND Countermeasures</strong></em></caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">
<p class="text-align-center"><strong>Countermeasure Title</strong></p>
</th>
<th role="columnheader">
<p class="text-align-center"><strong>ID</strong></p>
</th>
<th role="columnheader">
<p class="text-align-center"><strong>Description</strong></p>
</th>
</tr>
</thead>
<tbody>
<tr>
<td>Hardware Component Inventory</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:HardwareComponentInventory/" target="_blank">D3-HCI</a></td>
<td>Conduct an immediate inventory of all Siemens S7 Series PLCs</td>
</tr>
<tr>
<td>Software Update</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:SoftwareUpdate/" target="_blank">D3-SU</a></td>
<td>Apply critical security patches as soon as possible</td>
</tr>
<tr>
<td>Network Isolation</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:NetworkIsolation/" target="_blank">D3-NI</a></td>
<td>Verify network segmentation and ensure PLCs are <strong>not</strong> accessible from the Internet</td>
</tr>
<tr>
<td>Network Access Mediation</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:NetworkAccessMediation/" target="_blank">D3-NAM</a></td>
<td>Restrict TIA Portal/STEP 7 access to authorized engineering workstations only via MAC/IP allowlisting on PLCs</td>
</tr>
<tr>
<td>Credential Hardening</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:CredentialHardening/" target="_blank">D3-CH</a></td>
<td>
<ul type="disc">
<li>Enable PLC password protection on all S7 controllers</li>
<li>Enable multi-factor authentication for all remote access to OT networks</li>
</ul>
</td>
</tr>
<tr>
<td>Platform Monitoring</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:PlatformMonitoring/" target="_blank">D3-PM</a></td>
<td>
<ul type="disc">
<li>Deploy ICS-aware intrusion detection</li>
<li>Alert on unauthorized PUT/GET operations</li>
<li>Monitor for unexpected behavior deviations</li>
<li>Monitor for <code>snap7.dll library</code> imports</li>
<li>Hunt for indicators of compromise</li>
</ul>
</td>
</tr>
<tr>
<td>Network Traffic Analysis</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:NetworkTrafficAnalysis/" target="_blank">D3-NTA</a></td>
<td>
<ul type="disc">
<li>Alert on unexpected S7comm traffic on TCP port <code>102</code>&nbsp;</li>
<li>Watch for sequential IP scanning patterns</li>
</ul>
</td>
</tr>
<tr>
<td>Application Configuration Hardening</td>
<td><a href="https://d3fend.mitre.org/technique/d3f:ApplicationConfigurationHardening/" target="_blank">D3-ACH</a></td>
<td>
<ul type="disc">
<li>Disable unused web servers and protocols</li>
<li>Remove SNMP community strings</li>
<li>Watch for ladder logic changes</li>
</ul>
</td>
</tr>
</tbody>
</table>
<h2><strong>Notes</strong></h2>
<p><a class="ck-anchor" id="Note1"><sup>1</sup></a> MITRE and ATT&amp;CK are registered trademarks of The MITRE Corporation. MITRE D3FEND is a trademark of the MITRE Corporation.</p>

<p class="synd-source">Originally published by <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a>. Read the original at <a href="https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a">CISA / US Department of Homeland Security</a>.</p>
