---
title: "Hybrid image-sequence model for detecting narcoleptic sleep-stage irregularities using EEG visualization maps"
date: 2026-11-19T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Computational Neuroscience"
topic: nbic
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/fncom.2026.1981543"
site: "https://www.frontiersin.org/journals/computational-neuroscience/"
teaser: "IntroductionNarcolepsy is a chronic neurological disorder characterized by dysregulated sleep–wake transitions, including abnormal rapid eye movement (REM) intrusions, sleep fragmentation, and irregular sleep-stage progression, which significantly impair daily functioning and quality of life. …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/hybrid-image-sequence-model-for-detecting-narcoleptic-sleep-4decc5b7/Mona-Lisa-face-hybrid-image.jpg"
image_credit: "AI generator: Illusion Diffusion, base image: Leonardo da Vinci"
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AMona_Lisa_face_hybrid_image.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/computational-neuroscience/">Frontiers Media</a> &middot; November 19, 2026 &middot; via Frontiers in Computational Neuroscience</p>

<p>IntroductionNarcolepsy is a chronic neurological disorder characterized by dysregulated sleep–wake transitions, including abnormal rapid eye movement (REM) intrusions, sleep fragmentation, and irregular sleep-stage progression, which significantly impair daily functioning and quality of life. Accurate detection of narcoleptic sleep-stage irregularities remains clinically challenging due to the high temporal variability of electroencephalographic (EEG) signals and the subjective limitations of manual polysomnographic scoring.</p>

<p>Existing automated methods rely primarily on raw EEG signal processing using sequential or spectral models and fail to exploit the rich spatial and temporal structure embedded in EEG visualization representations such as time-frequency spectrograms and topographic maps. To address this gap, this paper proposes a Hybrid Image–Sequence Model (HISM) that integrates convolutional neural network (CNN)-based spatial feature extraction from EEG visualization maps with bidirectional long short-term memory (BiLSTM)-based temporal sequence modeling to detect narcoleptic sleep-stage irregularities across multi-stage EEG recordings.MethodsEEG signals are transformed into structured visual representations, including Short-Time Fourier Transform (STFT) spectrograms and Continuous Wavelet Transform (CWT) maps, enabling the model to simultaneously capture intra-epoch spatial patterns and inter-epoch temporal transitions characteristic of narcoleptic progression.</p>

<p>The hybrid CNN–BiLSTM architecture extracts complementary spatial and sequential features, improving detection sensitivity for REM-onset anomalies and wake-intrusion events. The Sleep-EDF Expanded and SLEEPTIGHT polysomnographic datasets have been used for experimental evaluation.ResultsThe proposed HISM framework achieved a SOREMP sensitivity of 0.887, a REM intrusion detection performance of 0.908, an AUC-ROC of 0.951, and an overall detection accuracy for narcoleptic irregularity of 92.9%, with a false alarm rate of 0.057.DiscussionThese results provide a comprehensive evaluation of sleep-stage irregularity detection and illustrate HISM&#x27;s potential for automated analysis of EEG-based sleep patterns in a patient with narcolepsy.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/computational-neuroscience/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/fncom.2026.1981543">Frontiers Media</a>.</p>
