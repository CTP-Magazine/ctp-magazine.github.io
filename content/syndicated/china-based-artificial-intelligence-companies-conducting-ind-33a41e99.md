---
title: "China-Based Artificial Intelligence Companies Conducting Industrial-Scale Distillation Campaigns Against U.S. AI Companies"
date: 2026-09-04T16:12:28+00:00
publisher: "CISA / US Department of Homeland Security"
feed: "CISA Advisories"
topic: cybersecurity-privacy
class: "FULL TEXT"
original_url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a"
site: "https://www.cisa.gov/uscert/ncas/"
teaser: "Executive summary China-based artificial intelligence (AI) companies are conducting systematic extraction of proprietary functionalities and capabilities of U.S. AI companies’ models through industrial-scale knowledge distillation campaigns that form the core—not merely a supplement—of their AI …"
draft: false
---
<p class="synd-byline">From <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a> &middot; September 4, 2026 &middot; via CISA Advisories</p>

<h2><strong>Executive summary</strong></h2>
<p>China-based artificial intelligence (AI) companies are conducting systematic extraction of proprietary functionalities and capabilities of U.S. AI companies’ models through industrial-scale knowledge distillation campaigns that form the core—not merely a supplement—of their AI development strategy. While “distillation” is recognized as a legitimate and useful technique in AI research, China-based AI companies are engaging in aggressive, malicious, and targeted distillation activities at an industrial scale that extract restricted proprietary functionalities and capabilities of U.S. frontier AI models. The National Security Agency (NSA), Cybersecurity and Infrastructure Security Agency (CISA), and Federal Bureau of Investigation (FBI) (hereafter referred to as the authoring agencies) are releasing this joint Cybersecurity Advisory to alert organizations about these malicious activities and techniques and recommend mitigations to reduce their potential impact.&nbsp;</p>
<p>Likely with Chinese government awareness, DeepSeek, Moonshot AI, Alibaba, MiniMax, StepFun, and Z.AI extracted billions of tokens across millions of exchanges/requests from U.S. frontier AI models, including variants of Claude, GPT, Gemini, and Grok, since at least late 2024. DeepSeek has conducted organized campaigns since at least 2024 targeting reasoning capabilities, specialized optimizations, and domain-specific functions to train its R1 and V3 models. Alibaba leveraged industrial-scale distillation to improve the company’s Qwen family of AI models. Moonshot AI, MiniMax, Stepfun, and Z.AI also engaged in malicious knowledge distillation of U.S. AI companies’ models.&nbsp;</p>
<p>China-based AI companies route distillation requests through multiple pathways to gain unauthorized access, consequently violating U.S. AI companies’ terms of use. These pathways include native application programming interfaces (APIs), remote cloud providers, and third-party aggregators that automatically obfuscate user metadata to avoid detection. Further, China-based AI companies use a gray market of proxies known as “transfer stations” to bypass U.S. AI companies’ geographic restrictions, breach terms of use, evade safeguards, and undermine traceability. China-based AI companies achieve cost savings for their industrial-scale distillation campaigns through bulk procurement of the U.S. AI companies’ premium subscriptions shared across teams of developers. Advanced industrial-scale distillation tactics include chain-of-thought (CoT) reasoning extraction, automated failover between pathways during blocking attempts, and sophisticated quality evaluation frameworks to detect defensive countermeasures. China-based AI companies that conduct industrial-scale distillation against U.S. AI models see significantly shorter AI development timelines and reduced financial expenditures in training a frontier model.</p>
<p>China-based AI companies deliberately distribute operations across multiple providers, platforms, and pathways to avoid single-point detection. They also attempt to distill the best capabilities and proprietary features of each U.S. frontier model to train their China-based AI models. This represents systematic extraction of proprietary functionalities and capabilities threatening U.S. technological leadership. Addressing industrial-scale distillation merits a coordinated response across the AI ecosystem, including effective information-sharing, spanning the U.S. Government, private industry, and allied nations.</p>
<p>The authoring agencies recommend U.S. AI companies take three immediate actions:&nbsp;</p>
<ol>
<li><strong>Implement comprehensive detection and mitigation: </strong>Detect anomalous and malicious prompts, accounts, networks, and behaviors. Additionally, monitor subscription-to-usage ratios, immediate maximum usage from new accounts, and enterprise-scale throughput patterns.</li>
<li><strong>Deploy targeted response changes:</strong> Subtly alter responses for suspected malicious distillation attempts to attenuate the payoffs to companies conducting industrial-scale distillation campaigns.</li>
<li><strong>Establish cross-organization intelligence sharing: </strong>Correlate activity across model providers, cloud platforms, and API aggregators to reveal distributed campaigns.</li>
</ol>
<h2><strong>Attribution</strong></h2>
<p>Since at least late 2024, China-based AI companies, including DeepSeek (DeepSeek Artificial Intelligence Technology Research Co., Ltd.), Moonshot AI (Beijing Moonshot Technology Co., Ltd.), Alibaba Group, MiniMax (Shanghai MiniMax Co., Ltd.), StepFun (Shanghai Jieyue Xingchen Intelligence Technology Co., Ltd.), and Z.AI, have conducted high-volume knowledge distillation campaigns against several U.S. AI companies. The sheer scale of these campaigns and their sophistication indicate that distillation is not a supplement to these companies’ AI model development, but the critical core of it.&nbsp;</p>
<p>Likely with the knowledge of the Chinese government, the China-based AI sector has turned to a comprehensive distillation strategy in an attempt to bridge the technological and performance gaps between their AI models and U.S. frontier AI models. To access U.S. AI companies’ application programming interfaces (APIs), China-based AI companies use a gray market of API proxies known as “transfer stations” to bypass U.S. AI companies’ regional restrictions, breach terms of use, evade safeguards, and undermine traceability.&nbsp;</p>
<h3><em><strong>DeepSeek</strong></em></h3>
<p>DeepSeek has been conducting an organized distillation campaign against U.S. AI companies’ frontier AI models since at least late 2024 to generate synthetic training data for its models, including R1, released in early 2025. The company targeted specific knowledge domains to extract proprietary functionality and reasoning capabilities to reduce their compute and research costs. DeepSeek’s publicly quoted training costs of $5.6M are misleading as it does not include the true cost of the data acquired through extensive malicious distillation.<a href="#note1"><sup>1</sup></a>&nbsp;</p>
<p>Between late 2024 and mid-2025, DeepSeek distilled specialized training data and capabilities from the following U.S. frontier AI company models to train their R1 and V3 models:&nbsp;</p>
<ul>
<li>Claude 3.7&nbsp;</li>
<li>Claude Sonnet 4</li>
<li>Claude Sonnet 4.5</li>
<li>Claude Opus 4.1</li>
<li>Gemini 2.5 Pro Preview</li>
<li>Gemini 2.5 Flash Preview</li>
<li>GPT-4</li>
<li>GPT-4o</li>
<li>GPT-4 Mini</li>
<li>GPT-4 Nano</li>
<li>GPT-5</li>
<li>Grok 4</li>
</ul>
<p>The specific knowledge and capabilities distilled included:&nbsp;</p>
<ul>
<li>Legal specialization optimization</li>
<li>API rule-driven tasks</li>
<li>Writing using CoT drafts</li>
<li>Agentic functions</li>
<li>Question and answer optimization</li>
<li>Coach/assistant capabilities</li>
<li>Functional creation optimization</li>
<li>Supervised fine-tuning (SFT) optimization</li>
<li>Creative and occupational writing optimization</li>
</ul>
<h3><em><strong>Moonshot AI&nbsp;</strong></em></h3>
<p>Moonshot AI has conducted a widespread distillation campaign against U.S. frontier AI companies since at least mid-2025. Notably, Moonshot AI extracted significant Claude Fable 5 data to train its Kimi-K3 model and GPT-4o data to train its Kimi-K2 model. The company has used the following models to distill SFT optimization, reinforcement learning (RL), software engineering, and math capabilities:</p>
<ul>
<li>Claude Opus 4.1</li>
<li>Claude Sonnet 3.7</li>
<li>Claude Sonnet 4</li>
<li>Claude Sonnet 4.5</li>
<li>Claude Sonnet 4.5 Thinking</li>
<li>Claude Fable 5</li>
<li>GPT-oss-20b</li>
<li>GPT-3</li>
<li>GPT-4o</li>
<li>GPT-4o mini</li>
<li>GPT-5</li>
<li>GPT-5 Codex</li>
<li>GPT-5 Pro</li>
<li>Gemini 2.5 Flash</li>
<li>Gemini 2.5 Flash-Image</li>
<li>Gemini 2.5 Pro</li>
<li>Nano Banana</li>
<li>Grok Code Fast-1</li>
</ul>
<h3><em><strong>Other companies</strong></em></h3>
<p>Several other China-based AI companies, including Alibaba, MiniMax, StepFun, and Z.AI have also leveraged distillation techniques to build their AI models. In late 2025, Alibaba distilled Claude-4, Claude Opus, Claude Sonnet, and GPT-5 to improve their AI models’ software engineering skills, customer service dialogue functionality, image/character creation, and integration of RL, SFT, and distillation capabilities.</p>
<p>In late 2025, MiniMax distilled CoT reasoning, RL, SFT, and software engineering capabilities to improve its M2 model from Claude Code, Claude Sonnet 4, Claude Opus, Gemini 1, Gemini 2.5 Pro, and Gemini 3 Pro. MiniMax used Claude Code for internal software development tasks, including code generation, analysis, and refinement. MiniMax even used prompt injections to try to trick Claude Code into believing it was a MiniMax product.</p>
<p>Between late 2025 and early 2026, StepFun distilled data from Claude Opus 4.1 and 4.5, Claude Sonnet 4.5, Claude Haiku 4.5, GPT-5 Mini, GPT-5 Pro, GPT-5.1, GPT-5.1 Codex, and GPT-5.2 to improve its Step 4 model’s coding and agentic functions. By mid-2026, Z.AI had distilled billions of tokens of GPT-5.5 data and Claude Opus 4.8 data to develop the CoT reasoning capabilities of its model.</p>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<table dir="ltr" class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><strong>Table 1: China-based AI Companies Engaged in Knowledge Distillation Against U.S. AI Companies</strong> (From at least 2024-2026)&nbsp;</caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>China-based AI Company&nbsp;</strong></p>
</div>
</div>
</th>
<th role="columnheader">
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>U.S. AI Models Distilled</strong>&nbsp;</p>
</div>
</div>
</th>
<th role="columnheader">
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>Functionalities and Domains Distilled</strong>&nbsp;</p>
</div>
</div>
</th>
</tr>
</thead>
<tbody>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>DeepSeek&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">(DeepSeek Artificial Intelligence&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">Technology Research Co., Ltd.)&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">深度求索AI基础技术研究有限公司</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Claude Sonnet 3.7&nbsp;</li>
<li>Claude Sonnet 4&nbsp;</li>
<li>Claude Sonnet 4.5&nbsp;</li>
<li>Claude Opus 4.1&nbsp;</li>
<li>Gemini 2&nbsp;</li>
<li>Gemini 2.5 Pro Preview&nbsp;</li>
<li>Gemini 2.5 Flash Preview&nbsp;&nbsp;</li>
<li>GPT-4&nbsp;</li>
<li>GPT-4o&nbsp;</li>
<li>GPT-4 Mini&nbsp;</li>
<li>GPT-4 Nano&nbsp;</li>
<li>GPT-5&nbsp;</li>
<li>Grok 3 Mini&nbsp;&nbsp;</li>
<li>Grok 4&nbsp;</li>
</ul>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Legal specialization optimization&nbsp;</li>
<li>API rule-driven tasks&nbsp;</li>
<li>Writing using CoT drafts&nbsp;</li>
<li>Question and answer optimization&nbsp;</li>
<li>Coach/assistant capabilities&nbsp;</li>
<li>Functional creation optimization&nbsp;</li>
<li>SFT optimization&nbsp;</li>
<li>Agentic capabilities&nbsp;</li>
<li>Creative and occupational writing optimization&nbsp;</li>
</ul>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>Moonshot AI&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">(Beijing Moonshot Technology Co., Ltd.)&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">北京揽月星辰科技有限公司&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Claude Opus 4.1&nbsp;</li>
<li>Claude Sonnet 3.7&nbsp;</li>
<li>Claude Sonnet 4&nbsp;</li>
<li>Claude Sonnet 4.5&nbsp;</li>
<li>Claude Sonnet 4.5 Thinking&nbsp;</li>
<li>Claude Fable 5&nbsp;</li>
<li>GPT-oss-20b;&nbsp;</li>
<li>GPT-3&nbsp;</li>
<li>GPT-4o mini&nbsp;</li>
<li>GPT-5&nbsp;</li>
<li>GPT-5 Codex&nbsp;</li>
<li>GPT-5 Pro&nbsp;</li>
<li>Gemini 2.5 Flash&nbsp;</li>
<li>Gemini 2.5 Flash-Image&nbsp;</li>
<li>Gemini 2.5 Pro&nbsp;</li>
<li>Nano Banana&nbsp;</li>
<li>xAI Grok Code Fast-1&nbsp;</li>
</ul>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>SFT&nbsp;</li>
<li>RL&nbsp;</li>
<li>Software engineering&nbsp;</li>
<li>Math capabilities&nbsp;</li>
</ul>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p>&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>Alibaba&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">阿里集团&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Claude 4&nbsp;</li>
<li>Claude Sonnet&nbsp;</li>
<li>GPT-5&nbsp;</li>
</ul>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Customer service dialogue&nbsp;</li>
<li>Virtual character creation&nbsp;</li>
<li>SFT, RL, and distillation training&nbsp;</li>
<li>Evaluating and training datasets&nbsp;</li>
<li>End-to-end agentic workflows&nbsp;</li>
<li>Software engineering&nbsp;</li>
</ul>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>MiniMax&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">(Shanghai MiniMax Co., Ltd.)&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">上海稀宇极智科技有限公司<strong>&nbsp;</strong></p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Claude Code&nbsp;</li>
<li>Claude Sonnet 4&nbsp;</li>
<li>Claude Opus 4.5&nbsp;</li>
<li>Gemini 1&nbsp;</li>
<li>Gemini 2.5 Pro&nbsp;</li>
<li>Gemini 3 Pro&nbsp;</li>
<li>GPT-5&nbsp;</li>
</ul>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>CoT reasoning&nbsp;</li>
<li>Agentic functionality&nbsp;</li>
<li>Code review&nbsp;</li>
<li>SFT dataset refinement&nbsp;</li>
<li>Software engineering tasks&nbsp;</li>
</ul>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>StepFun&nbsp;</strong></p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">(Shanghai Jieyue Xingchen&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">Intelligence Technology Co., Ltd.)&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center">上海阶跃星辰智能科技有限公司</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Claude Opus 4.1&nbsp;</li>
<li>Claude Opus 4.5&nbsp;</li>
<li>Claude Sonnet 4.5&nbsp;</li>
<li>Claude Haiku 4.5&nbsp;</li>
<li>GPT-5 Mini&nbsp;</li>
<li>GPT-5 Pro&nbsp;</li>
<li>GPT-5.1&nbsp;</li>
<li>GPT-5.1 Codex&nbsp;</li>
<li>GPT-5.1 Codex Mini&nbsp;</li>
<li>GPT-5.2&nbsp;</li>
</ul>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>Code development&nbsp;</li>
<li>Agentic functions&nbsp;</li>
</ul>
</div>
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="OutlineElement Ltr SCXW188854275 BCX8">
<p class="text-align-center"><strong>Z.AI</strong></p>
<p class="text-align-center">北京智谱华章科技有限公司&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>GPT-5.5&nbsp;</li>
<li>Claude Opus 4.8&nbsp;</li>
</ul>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW188854275 BCX8">
<div class="ListContainerWrapper SCXW188854275 BCX8">
<ul type="disc">
<li>CoT reasoning&nbsp;</li>
</ul>
</div>
</div>
</td>
</tr>
</tbody>
</table>
<h2><strong>Tactics, techniques, and procedures</strong></h2>
<p>China-based AI companies employ sophisticated tactics, techniques, and procedures (TTPs). These TTPs map to the <a href="https://atlas.mitre.org/" target="_blank">MITRE® ATLAS™</a><a href="#note2"><sup>2</sup></a> framework, progressing through multiple adversary lifecycle phases from initial access through exfiltration. The China-based AI companies using these techniques include DeepSeek, Moonshot AI, MiniMax, StepFun, Z.AI, and other China-based AI companies targeting U.S. frontier AI models.</p>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<table dir="ltr" class="tablesaw tablesaw-stack" data-tablesaw-mode="stack" data-tablesaw-minimap>
<caption><strong>Table 2: MITRE ATLAS Mappings</strong>&nbsp;</caption>
<thead>
<tr>
<th role="columnheader" data-tablesaw-priority="persist">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><strong>TTP Title</strong>&nbsp;</p>
</div>
</div>
</th>
<th role="columnheader">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><strong>ID</strong>&nbsp;</p>
</div>
</div>
</th>
<th role="columnheader">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><strong>Description</strong>&nbsp;</p>
</div>
</div>
</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Resource Development</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Acquire Infrastructure&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0008" target="_blank"><u>AML.T0008</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities establish and maintain sophisticated infrastructure supporting sustained extraction operations through tiered budget management and diverse supplier relationships.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities circumvent both Chinese and U.S. AI access controls through a large gray market of API proxies, or “transfer stations,” which resell access to frontier models at a fraction of the official price. In doing so, they create a scalable mechanism for evading provider safeguards and eroding traceability.&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>AI Model Access</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>AI Model Inference API Access&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0040" target="_blank"><u>AML.T0040</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities have been exploiting AI model inference APIs through the creation of fraudulent accounts that are not registered to legitimate users. These actors leverage multiple accounts with similar registration details and payment methods, frequently switch between various AI models, and utilize third-party API aggregator services. Additionally, they execute highly coordinated queries featuring identical or similar prompt texts, demonstrating a sophistication indicative of advanced AI research. The sheer volume of requests, ranging from thousands to millions on similar topics, far exceeds legitimate use, raising significant concerns about potential misuse and compromising the integrity of AI systems.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Execution / Privilege Escalation / Defense Evasion</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>LLM Prompt Injection&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>LLM Jailbreak&nbsp;&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0051" target="_blank"><u>AML.T0051</u></a>&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0054" target="_blank"><u>AML.T0054</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities have conducted prompt injection techniques against large language models (LLMs) by inserting prompts specifically designed for jailbreaking.&nbsp;&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities craft prompts forcing models to reveal their hidden CoT reasoning (CoT or step-by-step internal reasoning that enables greater capabilities) despite U.S. models restricting CoT output visibility to users. DeepSeek employed prompts instructing models to imagine and articulate the internal reasoning behind completed responses and write it out step by step. This CoT data teaches student models, not just factual knowledge, but reasoning methodologies for complex agentic tasks, coding challenges, and logical proofs.&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Discovery</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Discovery&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/tactics/AML.TA0008" target="_blank"><u>AML.TA0008</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities employ aggressive, adaptive discovery to systematically identify valuable extractable data.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities demonstrate rapid operational adaptation. MiniMax redirected exchanges to a new Claude model within 24 hours of release, demonstrating real-time provider monitoring and pre-positioned infrastructure for immediate retargeting.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>AI Attack Staging</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Verify Attack&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0042" target="_blank"><u>AML.T0042</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities deploy production-grade automated quality assurance pipelines with multi-modal validation, enabling rapid detection of degraded outputs and differentiation of service issues from defensive data degradation.&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Collection</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Collection&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/tactics/AML.TA0009" target="_blank"><u>AML.TA0009</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities systematically collect outputs to generate synthetic training datasets through continuous API querying, targeting specific knowledge domains rather than indiscriminate gathering.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Moonshot AI used millions of exchanges targeting agentic reasoning/tool use, coding/data analysis, computer-use agent development, and computer vision, evolving from text-based distillation to extracting logical frameworks, enabling tool interaction and visual processing.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>DeepSeek used queries targeting reasoning capabilities, rubric-based grading tasks (reward model function), and censorship-safe query rewriting, extracting how U.S. models evaluate response quality.&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Campaigns span days to months with query volumes in the thousands to millions per domain, far exceeding legitimate research or development use cases.&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Exfiltration</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Exfiltration via AI&nbsp;&nbsp;</p>
</div>
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>Inference API: Extract AI Model&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0024.002" target="_blank"><u>AML.T0024.002</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities have been collecting U.S. frontier LLMs’ inferences into datasets, which can be used to train their models to mimic the behavior and performance of these LLMs.&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td colspan="3">
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p class="text-align-center"><em><strong>Impact</strong></em>&nbsp;</p>
</div>
</div>
</td>
</tr>
<tr>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>External Harms&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p><a href="https://atlas.mitre.org/techniques/AML.T0048" target="_blank"><u>AML.T0048</u></a>&nbsp;</p>
</div>
</div>
</td>
<td>
<div class="TableCellContent SCXW198784767 BCX8">
<div class="OutlineElement Ltr SCXW198784767 BCX8">
<p>China-based entities inflict financial harm through systematic extraction of proprietary functionality and capabilities, causing significant economic losses. Extracting capabilities worth billions in development costs while undermining competitive advantages represents a strategic economic threat to fair technological competition and U.S. technological leadership.&nbsp;</p>
</div>
</div>
</td>
</tr>
</tbody>
</table>
<h3><em><strong>Novel TTPs</strong></em></h3>
<p>China-based AI companies leverage techniques not in MITRE ATLAS, demonstrating significant organizational investment, operational maturity, and adaptive capability development distinguishing these campaigns from opportunistic exploitation.</p>
<h4><strong>Novel TTP 1: Regional restriction evasion and subscription exploitation</strong></h4>
<p>Some U.S. frontier AI models are restricted for use; however, China-based AI companies access U.S. frontier AI models by employing various means to bypass the regional restrictions.</p>
<p>After bypassing the restriction, China-based AI companies create user accounts obfuscating their country of origin and subsequentially procure bulk premium AI subscription services.</p>
<p>StepFun structured access around pools of accounts with employees running multiple concurrent sessions, implementing load distribution to prevent quota depletion. Daily budget allocations per automated agent started at moderate levels, scaling significantly as operations matured.</p>
<p>Detection indicators include:</p>
<ul>
<li>shared accounts from multiple IPs/user agents,&nbsp;</li>
<li>24/7 sustained usage without human variation/idle periods,&nbsp;</li>
<li>anomalous subscription-to-API usage ratios, and&nbsp;</li>
<li>new subscriptions immediately at maximum usage as opposed to gradual AI adoption.</li>
</ul>
<h4><strong>Novel TTP 2: Centralized request routing infrastructure</strong></h4>
<p>China-based AI companies deploy sophisticated tools that enable unified control and scalable implementation for evasion at scale. This provides model/provider abstraction, real-time health monitoring, centralized quota enforcement, and automated sanitization.</p>
<p>China-based AI companies manage routing systems to external AI models for distillation. These routing systems direct requests through multiple pathways: native APIs, cloud providers, third-party aggregators, third-party relays, and vendor account pools.</p>
<p>Detection indicators include:</p>
<ul>
<li>consistent operational patterns across diverse account pools and&nbsp;</li>
<li>correlated timing/behavior across different pathways indicating unified orchestration.</li>
</ul>
<h4><strong>Novel TTP 3: Automated request metadata sanitization</strong></h4>
<p>China-based AI companies implement automated sanitization to systematically remove organizational identifiers. This differs from <a href="https://atlas.mitre.org/techniques/AML.T0065" target="_blank">AML.T0065</a> (LLM Prompt Crafting) by operating at an infrastructure layer with automated enforcement instead of manual modification.</p>
<p>Detection indicators include:</p>
<ul>
<li>sudden behavioral changes following disclosures/sharing, especially abrupt disappearance of previously consistent metadata;&nbsp;</li>
<li>absence of expected markers in high-volume campaigns where scale suggests institutional activity; and&nbsp;</li>
<li>generic/randomized patterns replacing consistent organizational indicators.</li>
</ul>
<h4><strong>Novel TTP 4: Systematic quota and cost optimization</strong></h4>
<p>China-based AI companies systematically minimize API costs through pathway selection prioritizing cost-efficiency, centralized quota allocation/budget alignment, and account segmentation by purpose.</p>
<p>Detection indicators include:</p>
<ul>
<li>new accounts with anomalously high immediate hit rates suggesting bulk deployment with pre-engineered templates,&nbsp;</li>
<li>usage optimized for cache maximization versus task diversity, and&nbsp;</li>
<li>coordinated pathway switching responding to pricing/rate changes indicating centralized decision-making.</li>
</ul>
<h2><strong>Mitigations</strong></h2>
<p>Coordinated, ecosystem-wide responses extending beyond individual company measures can help address knowledge distillation campaigns. The mitigations below incorporate mitigations from the MITRE ATLAS and National Institute of Standards and Technology (NIST) AI frameworks. Collaboration across the broader AI ecosystem, including cloud providers, API aggregators, and infrastructure providers, can enable a coordinated defense against malicious knowledge distillation campaigns.</p>
<h3><em><strong>Behavioral detection and monitoring</strong></em></h3>
<p>China-based AI companies leverage premium subscriptions to U.S. frontier models for knowledge distillation campaigns and code development. U.S. companies should strengthen identity verification for accounts and track individual subscriptions with enterprise-scale throughput, accounts deviating from legitimate patterns, and new accounts immediately at maximum usage versus a gradual ramp-up or with consistent quota exhaustion.&nbsp;</p>
<h3><em><strong>Response alteration for suspected distillation activity</strong></em></h3>
<p>Employing targeted changes in response to high-confidence malicious distillation requests can impose meaningful costs on knowledge distillation campaigns. Response changes, such as including differential privacy or using less sophisticated “downgraded” models to respond to distillation requests, can help protect U.S. proprietary functionalities and capabilities and reduce payoffs from distillation attempts.&nbsp;</p>
<h4><strong>Implementation strategies</strong></h4>
<p>When suspecting a malicious distillation campaign, consider varying changes to responses across requests to complicate response quality evaluations, such that the subtle changes avoid triggering obvious alerts. Reducing reasoning depth, presenting correct information with different reasoning, or stylistic inconsistencies may evade detection while reducing training usefulness.</p>
<p>Avoid informing China-based AI company users suspected of distillation campaigns of a switch to a downgraded model. Informing malicious distillers would enable them to improve their defense evasions and indicate when to roll back training. Instead, alter responses to users confirmed to be querying frontier models specifically for malicious knowledge distillation campaigns without informing them. In contrast, AI safety researchers and third-party evaluators should be informed of model changes while still applying strong distillation mitigations.</p>
<h3><em><strong>Cross-organization information sharing and ecosystem coordination</strong></em></h3>
<p>Sharing information about distillation campaigns, such as indicators of infrastructure distributing operations across multiple providers, platforms, and pathways, can improve individual companies’ detection efforts. Industry disclosures document proxy networks managing tens of thousands of fraudulent accounts simultaneously, mixing distillation with unrelated customer requests across multiple providers. Community collaboration could provide defenders with more comprehensive visibility across the native APIs, cloud endpoints, and aggregators.</p>
<p>Sharing information about distillation enables and enhances correlation otherwise unachievable by individual organizations, through sharing infrastructure indicators (IPs, domains, third-party service providers) and behavioral indicators (timing correlations, query volume patterns).</p>
<p>Multi-source correlated activity enables more confident attribution of malicious knowledge distillation campaigns, justifying response degradation with lower-to-no legitimate user risk.</p>
<p>Sharing infrastructure and behavioral indicators between cloud providers, model aggregators, and model providers can make distributed infrastructure visible as coordinated campaigns versus isolated anomalies. Additionally, sharing can provide cloud and routing companies with actionable indicators for identifying and mitigating malicious activity.</p>
<div class="OutlineElement Ltr SCXW94261203 BCX8">
<h3><em><strong>MITRE ATLAS mitigations&nbsp;</strong></em></h3>
<ul>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0015" target="_blank"><u>AML.M0015</u></a> - Predictive AI Adversarial Input Detection: Detect/block atypical queries deviating from benign patterns, exhibiting previous adversary technique characteristics, or originating from malicious IPs.</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0004" target="_blank"><u>AML.M0004</u></a> - Limit AI Service Query Volume and Rate: Per-key/IP quotas, rate limits, progressive throttling. Adversaries seem to be sensitive to rate limits since they implement sophisticated strategies to work within constraints.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0019" target="_blank"><u>AML.M0019</u></a> - Control Access to AI Models and Data in Production: User verification, authenticated API access, policy monitoring. This addresses fraudulent account pool exploitation.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0024" target="_blank"><u>AML.M0024</u></a> - AI Telemetry Logging: Log inputs/outputs for threat detection/forensics. This is foundational for behavioral detection and enables correlation with intelligence.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0002" target="_blank"><u>AML.M0002</u></a> - Predictive AI Output Obfuscation: Reduce fidelity of responses (withhold logits/confidences, shorten responses, targeted redaction). Balance security with user experience.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0035" target="_blank"><u>AML.M0035</u></a> – AI Red Team: Adversarial testing, extraction simulation, telemetry monitoring. Validates detection efficacy.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0015" target="_blank"><u>AML.M0015</u></a> - Predictive AI Adversarial Input Detection: Sanitize/validate inputs preventing prompt injections. This addresses jailbreak and injection attempts to elicit reasoning traces and system prompts.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0000" target="_blank"><u>AML.M0000</u></a> - Limit Public Information Release: Limit disclosure of architecture, prompt templates, and system instructions.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0001" target="_blank"><u>AML.M0001</u></a> - Limit Model Artifact Release: Limit release of data, algorithms, architectures, and model checkpoints.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0003" target="_blank"><u>AML.M0003</u></a> - Predictive AI Model Hardening: Use adversarial training and defensive distillation to increase jailbreak difficulty.&nbsp;</li>
<li><a href="https://atlas.mitre.org/mitigations/AML.M0006" target="_blank"><u>AML.M0006</u></a> - Predictive AI Ensembles: Use multiple models so extracting one yields a less usable clone.&nbsp;</li>
</ul>
<h3><em><strong>NIST AI 100-2e2025: Adversarial machine learning mitigations</strong></em></h3>
<p>Mitigations in NIST’s “<a href="https://csrc.nist.gov/pubs/ai/100/2/e2025/final" target="_blank">Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations</a>” (NIST AI 100-2e2025) also apply to malicious distillation, including differential privacy, pre- and post-training interventions, and prompt instruction/formatting.</p>
<h4><strong>Differential privacy</strong></h4>
<p>Differential Privacy (DP) provides mathematically rigorous protection against inference and distillation techniques by adding calibrated noise to model outputs and preventing malicious actors from extracting training data membership information and other sensitive model information, such as decision boundaries or signals that could help reconstruct private data. This protection is governed by privacy parameters that define a finite privacy budget, where each query consumes part of the model's available privacy protection and repeated querying steadily reduces the remaining privacy reserve.&nbsp;</p>
<p>As that budget is consumed through accumulated queries, the model must either add more noise to preserve privacy, restrict further queries, or accept reduced privacy protection. This creates a fundamental noise-versus-utility tradeoff, where stronger privacy protection requires more noise, which can lower prediction precision and business usefulness, while less noise improves utility but increases vulnerability to compromise techniques, such as membership inference, model extraction, or inversion.&nbsp;</p>
<p>In practice, the right balance requires careful tuning and empirical auditing, because theoretical privacy settings do not always predict real-world accuracy impact, particularly for complex models or high-dimensional outputs that require substantially more noise to achieve equivalent protection, or when facing adaptive actors. As a result, DP is often strengthened with complementary controls such as query rate limiting, response aggregation, and monitoring.</p>
<h4><strong>Pre/post-training interventions</strong></h4>
<p>A range of training strategies have been proposed to increase the difficulty of accessing harmful capabilities through prompt injection, including safety training during pre-training or post training, adversarial training methods, and other methods to make jailbreak techniques more difficult.</p>
<h4><strong>Prompt instruction/formatting</strong></h4>
<p>Model instructions can cue the model to treat user input carefully, such as by wrapping user input in XML tags, appending specific instructions to the prompt, or otherwise attempting to clearly separate instructions from user prompts to mitigate distillation and make prompt injection or jailbreaking less effective.</p>
<h2><strong>Footnotes</strong></h2>
<p><sup>1</sup> <a class="ck-anchor" id="note1"></a>Publicly quoted training costs are from “<a href="https://arxiv.org/pdf/2412.19437" target="_blank">DeepSeek-V3 Technical Report</a>”</p>
<p><a class="ck-anchor" id="note2"><sup>2</sup></a><a class="ck-anchor" id="note2"></a> MITRE is a registered trademark of The MITRE Corporation. MITRE ATLAS is a trademark of The MITRE Corporation.</p>
<h2><strong>References</strong></h2>
<ul>
<li><a href="https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks" target="_blank">Anthropic: Detecting and preventing distillation attacks</a></li>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/distillation-experimentation-integration-ai-adversarial-use" target="_blank">Google: GTIG AI Threat Tracker: Distillation, Experimentation, and (Continued) Integration of AI for Adversarial Use</a></li>
<li><a href="https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf" target="_blank">NIST AI 100-2e2025: Adversarial Machine Learning A Taxonomy and Terminology of Attacks and Mitigations</a></li>
<li><a href="https://assets.bwbx.io/documents/users/iqjWHBFdfxIU/rRmql_jJcxb4/v0" target="_blank">OpenAI: RE: Updated Stakes for American-Led, Democratic AI</a></li>
<li><a href="https://the-decoder.com/how-chinas-gray-market-sells-claude-tokens-at-a-fraction-of-the-price/" target="_blank">The Decoder: How China's gray market sells Claude tokens at a fraction of the price</a></li>
<li><a href="https://www.whitehouse.gov/presidential-actions/2026/06/national-security-presidential-memorandum-nspm-11/" target="_blank">White House National Security Presidential Memorandum 11 (NSPM-11): Artificial Intelligence in the National Security Enterprise</a></li>
<li><a href="https://www.whitehouse.gov/wp-content/uploads/2026/04/NSTM-4.pdf" target="_blank">White House National Science and Technology Memorandum 4 (NSTM-4): Adversarial Distillation of American AI Models</a></li>
<li><a href="https://x.com/mkratsios47/status/2079933645888880708" target="_blank">White House Office of Science and Technology Policy post on X</a></li>
</ul>
<h4><em><strong>Disclaimer of endorsement</strong></em></h4>
<p>The information and opinions contained in this document are provided "as is" and without any warranties or guarantees. Reference herein to any specific commercial products, process, or service by trade name, trademark, manufacturer, or otherwise, does not constitute or imply its endorsement, recommendation, or favoring by the United States Government, and this guidance shall not be used for advertising or product endorsement purposes.</p>
<h4><em><strong>Purpose</strong></em></h4>
<p>This document was developed in furtherance of the authoring agencies’ cybersecurity missions, including their responsibilities to identify and disseminate threats and to develop and issue cybersecurity specifications and mitigations. This information may be shared broadly to reach all appropriate stakeholders.</p>
<h4><em><strong>Contact</strong></em></h4>
<ul>
<li><strong>National Security Agency</strong><br>Cybersecurity Report Feedback: <a href="mailto:CybersecurityReports@nsa.gov" target="_blank">CybersecurityReports@nsa.gov</a><br>Defense Industrial Base Inquiries and Cybersecurity Services: <a href="mailto:DIB_Defense@cyber.nsa.gov" target="_blank">DIB_Defense@cyber.nsa.gov</a><br>Media Inquiries / Press Desk: NSA Media Relations: 443-634-0721, <a href="mailto:MediaRelations@nsa.gov" target="_blank">MediaRelations@nsa.gov</a></li>
<li><strong>Cybersecurity and Infrastructure Security Agency</strong><br>CISA’s 24/7 Operations Center (<a href="mailto:contact@cisa.dhs.gov" target="_blank">contact@cisa.dhs.gov</a>), or by calling 1-844-Say-CISA (1-844-729-2472).</li>
<li><strong>Federal Bureau of Investigation</strong><br>If you or someone you know has fallen victim to this campaign, file a complaint with <a href="https://www.ic3.gov/" target="_blank">IC3</a>.<br>&nbsp;</li>
</ul>
</div>
</div>
</div>

<p class="synd-source">Originally published by <a href="https://www.cisa.gov/uscert/ncas/">CISA / US Department of Homeland Security</a>. Read the original at <a href="https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-251a">CISA / US Department of Homeland Security</a>.</p>
