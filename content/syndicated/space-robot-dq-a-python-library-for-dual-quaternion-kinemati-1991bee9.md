---
title: "space-robot-dq: a Python library for dual quaternion kinematics, dynamics, and control of free-floating space robot manipulators"
date: 2026-11-11T00:00:00+00:00
publisher: "Frontiers Media"
feed: "Frontiers in Space Technologies"
topic: space
class: "FULL TEXT"
original_url: "https://www.frontiersin.org/articles/10.3389/frspt.2026.1955127"
site: "https://www.frontiersin.org/journals/space-technologies/"
teaser: "This article presents space-robot-dq, an open-source Python library for the kinematics, dynamics, and resolved-rate control of free-floating space robot manipulators using dual quaternion algebra. Unlike ground-based robots, space manipulators operate on platforms with no fixed base. When the arm …"
draft: false
image: "https://ctp-magazine.github.io/ctp-magazine-images/images/space-robot-dq-a-python-library-for-dual-quaternion-kinemati-1991bee9/Comets-Kick-up-Dust-in-Helix-Nebula-PIA09178-.jpg"
image_credit: "NASA/JPL-Caltech/Univ. of Ariz."
image_license: "Public domain"
image_source_url: "https://commons.wikimedia.org/wiki/File%3AComets_Kick_up_Dust_in_Helix_Nebula_%28PIA09178%29.jpg"
image_source_label: "Wikimedia Commons"

---
<p class="synd-byline">From <a href="https://www.frontiersin.org/journals/space-technologies/">Frontiers Media</a> &middot; November 11, 2026 &middot; via Frontiers in Space Technologies</p>

<p>This article presents space-robot-dq, an open-source Python library for the kinematics, dynamics, and resolved-rate control of free-floating space robot manipulators using dual quaternion algebra. Unlike ground-based robots, space manipulators operate on platforms with no fixed base. When the arm moves, the spacecraft reacts to conserve momentum, changing the mapping between joint motion and end-effector motion.</p>

<p>The library implements Product of Exponentials forward kinematics in dual quaternion arithmetic, numerical and analytical Jacobians, optimization-based inverse kinematics, the Umetani–Yoshida generalized Jacobian for momentum-coupled systems, and closed-loop resolved-rate controllers for a momentum-conserving free-floating plant with base pose propagation. It supports arbitrary N-DOF serial chains of revolute joints through a declarative configuration interface.</p>

<p>The implementation is verified by 153 unit tests across four robot architectures and a 19-check benchmark suite. Independent validation covers forward-kinematics agreement below 10–11 m against two reference implementations that share no code with the library and first-order-convergent stationarity of the system&#x27;s center of mass, while construction-level consistency checks confirm momentum residuals at the 10–15 level.</p>

<p>Two control studies quantify the practical consequences of the free-floating coupling. In Cartesian tracking of a 0.27 m maneuver, a controller using the fixed-base Jacobian accumulates 26.372 mm root mean square (RMS) error even with feedback, whereas the generalized-Jacobian controller tracks at 0.2512 mm RMS (a 105-fold difference that measures the cost of the model mismatch alone, because both controllers run on the same plant).</p>

<p>In a capture-approach scenario, the end-effector maintains a full 6-DOF grasp pose against a client tumbling at 5° per second, holding 0.008429 mm and 0.000581° RMS with the generalized Jacobian versus 4.267 mm and 0.22° with the fixed-base model (506-fold and 379-fold differences attributable to the neglected coupling), while the spacecraft base drifts 2.4°, an attitude cost the library quantifies for mission design. All figures and numbers in this article are reproduced by a single, deterministic script included in the repository.</p>

<p class="synd-source">Originally published by <a href="https://www.frontiersin.org/journals/space-technologies/">Frontiers Media</a>. Read the original at <a href="https://www.frontiersin.org/articles/10.3389/frspt.2026.1955127">Frontiers Media</a>.</p>
